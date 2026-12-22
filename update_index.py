"""Regenerate the data block of index.html. Nothing has to be configured by hand.

IGs           all HL7Austria repositories with a sushi-config.yaml, except archived ones
              and those with the GitHub topic "not-in-registry"
Metadata      sushi-config.yaml of the repository
Publisher     beginning of the repository name
Publications  package-registry.json and package-list.json, both maintained by go-publish
Snapshots     <directory>/snapshot.json (ballots and older releases), see read_snapshots
Drafts        build.fhir.org

If a remote source cannot be reached, the data of the previous run is kept. Only a
404 counts as "does not exist".
"""
import html
import json
import os
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote

import yaml

GITHUB_ORG = 'HL7Austria'
RAW = f'https://raw.githubusercontent.com/{GITHUB_ORG}'
BUILD = 'https://build.fhir.org/ig'
MAIN_BRANCH = 'main'
OPT_OUT_TOPIC = 'not-in-registry'
OFFICIAL_PREFIX = 'HL7-AT'
# Only for nicer names. An unknown publisher is shown with the beginning of the repo name.
PUBLISHERS = {
    'HL7-AT': ('HL7 Austria', 'HL7AT'),
    'TC-FHIR': ('TC FHIR® AG (HL7 Austria)', 'TC FHIR'),
    'ELGA': ('ELGA GmbH', 'ELGA'),
    'BRZ': ('Bundesrechenzentrum (BRZ)', 'BRZ'),
    'JoanneumResearch': ('Joanneum Research', 'Joanneum'),
    'LinkedCare': ('Linked Care Consortium', 'Linked Care'),
    'NABOTO': ('Naboto', 'Naboto'),
}
BLOCK = re.compile(r'<!--\s*@@begin-include\s*-->(.*?)<!--\s*@@end-include\s*-->', re.S)
FHIR_NAMES = {'3.0': 'STU3', '4.0': 'R4', '4.3': 'R4B', '5.0': 'R5', '6.0': 'R6'}

warnings = []


class Unavailable(Exception):
    """The source could not be read, so nothing is known about its content."""


class InvalidConfig(Unavailable):
    """The repository has a sushi-config.yaml, but it cannot be parsed."""


def warn(message):
    warnings.append(message)
    print(f'WARNING: {message}')


def fetch(url, method='GET', headers=None):
    """Return the body, or None on 404. Raise Unavailable on any other problem."""
    request = urllib.request.Request(
        url, method=method, headers={'User-Agent': 'ig-registry-update', **(headers or {})})
    for attempt in range(2):
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                return response.read()
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return None
            problem = f'HTTP {error.code}'
        except (OSError, ValueError) as error:
            problem = str(error) or type(error).__name__
    raise Unavailable(f'{url}: {problem}')


def clean(text):
    return re.sub(r'\s+', ' ', html.unescape(str(text or ''))).strip()


def fhir_name(version):
    version = str(version or '').strip()
    return FHIR_NAMES.get('.'.join(version.split('.')[:2]), version)


def read_repos():
    headers = {}
    if os.environ.get('GITHUB_TOKEN'):
        headers['Authorization'] = f'Bearer {os.environ["GITHUB_TOKEN"]}'
    names, page = [], 1
    while True:
        body = fetch(f'https://api.github.com/orgs/{GITHUB_ORG}/repos?per_page=100&page={page}', headers=headers)
        try:
            repos = json.loads(body or b'')
            names += [repo['name'] for repo in repos
                      if not repo['archived'] and OPT_OUT_TOPIC not in repo.get('topics', [])]
        except (ValueError, KeyError, TypeError) as error:
            raise Unavailable(f'GitHub: invalid list of repositories: {error!r}') from error
        if len(repos) < 100:
            break
        page += 1
    if not names:
        raise Unavailable('GitHub: empty list of repositories')
    return sorted(names)


def publisher_of(repo):
    return next((prefix for prefix in PUBLISHERS if repo.startswith(prefix)), repo.split('-')[0])


def read_sushi_config(repo):
    """Return the needed fields, or None if the repository has no sushi-config.yaml."""
    body = fetch(f'{RAW}/{repo}/HEAD/sushi-config.yaml')
    if body is None:
        return None
    try:
        # SUSHI accepts tabs after a key, PyYAML does not
        root = yaml.compose(body.decode('utf-8-sig').replace('\t', ' '), yaml.SafeLoader)
    except (yaml.YAMLError, UnicodeDecodeError) as error:
        raise InvalidConfig(f'{repo}: sushi-config.yaml is invalid: {clean(error)}') from error
    if not isinstance(root, yaml.MappingNode):
        raise InvalidConfig(f'{repo}: sushi-config.yaml is invalid')
    # Only the needed fields are evaluated. Other parts may contain keys PyYAML cannot load.
    config = {}
    for key, value in root.value:
        if isinstance(value, yaml.SequenceNode) and value.value:
            value = value.value[0]
        if isinstance(value, yaml.ScalarNode) and value.tag != 'tag:yaml.org,2002:null':
            config[key.value] = value.value
    return {
        'title': clean(config.get('title')),
        'desc': clean(config.get('description')),
        'version': clean(config.get('version')),
        'fhir': fhir_name(config.get('fhirVersion')),
    }


def main_build_exists(repo):
    return fetch(f'{BUILD}/{GITHUB_ORG}/{repo}/index.html', method='HEAD') is not None


def read_builds():
    """Return {repo: {branch: {v, date}}} for all builds of the organisation."""
    body = fetch(f'{BUILD}/qas.json')
    if body is None:
        raise Unavailable('build.fhir.org: qas.json not found')
    try:
        entries = json.loads(body)
    except ValueError as error:
        raise Unavailable(f'build.fhir.org: qas.json is invalid: {error}') from error
    builds = {}
    for entry in entries:
        match = re.fullmatch(rf'{GITHUB_ORG}/([^/]+)/branches/(.+)/qa\.json', entry.get('repo') or '')
        if match:
            builds.setdefault(match[1], {})[match[2]] = {
                'v': clean(entry.get('ig-ver')),
                # no time, so that repeated builds on one day do not cause commits
                'date': (entry.get('dateISO8601') or '')[:10],
            }
    return builds


def read_publications():
    """Return {repo: directory}. The ci-build URL tells which repository a package is from."""
    publications = {}
    for package in json.loads(Path('package-registry.json').read_text(encoding='utf-8'))['packages']:
        match = re.search(rf'/{GITHUB_ORG}/([^/]+)', package.get('ci-build', ''))
        if match:
            publications[match[1]] = package['path'].rsplit('/', 1)[0]
        else:
            warn(f'package-registry.json: no HL7Austria repository for {package.get("package-id")}')
    return publications


def read_publication(directory):
    """Return (versions, category) of a directory written by go-publish."""
    package_list = json.loads(Path(directory, 'package-list.json').read_text(encoding='utf-8'))
    package_id = package_list['package-id']
    versions = []
    for item in package_list['list']:
        if item['status'] == 'ci-build':
            continue
        # "path" is a canonical URL, its last segment is the local directory
        folder = item['path'].rstrip('/').rsplit('/', 1)[-1]
        is_release = item['status'] in ('release', 'trial-use', 'update', 'normative', 'trial-use+normative')
        version = {
            'v': item['version'],
            'kind': 'released' if is_release else 'ballot',
            'label': item.get('sequence', ''),
            'date': item.get('date', ''),
            'dir': f'{directory}/{folder}',
            'url': f'{quote(directory)}/{quote(folder)}/index.html',
        }
        if is_release:
            version['reg'] = f'https://registry.fhir.org/package/{package_id}%7C{item["version"]}'
        if item.get('current') and is_release:
            version['rec'] = True
            version['url'] = f'{quote(directory)}/index.html'
        versions.append(version)
    return versions, package_list.get('category', '')


def read_snapshots():
    """Return {repo: [version]} for all directories with a snapshot.json.

    repo    source repository (required)
    kind    "ballot" or "release" (required)
    label   e.g. "STU3"
    date    YYYY-MM-DD, default: build date from package.manifest.json
    ballot  {"start": YYYY-MM-DD, "end": YYYY-MM-DD, "comments_url": URL}
    """
    snapshots = {}
    for path in sorted(Path('.').glob('*/snapshot.json')):
        directory = path.parent.name
        try:
            snapshot = json.loads(path.read_text(encoding='utf-8'))
            manifest = json.loads((path.parent / 'package.manifest.json').read_text(encoding='utf-8'))
            if snapshot['kind'] not in ('ballot', 'release'):
                raise ValueError(f'unknown kind {snapshot["kind"]!r}')
            built = manifest['date']
            version = {
                'v': manifest['version'],
                'kind': snapshot['kind'],
                'label': snapshot.get('label', ''),
                'date': snapshot.get('date') or f'{built[:4]}-{built[4:6]}-{built[6:8]}',
                'dir': directory,
                'url': f'{quote(directory)}/index.html',
            }
            if snapshot.get('ballot'):
                version['ballot'] = snapshot['ballot']
            snapshots.setdefault(snapshot['repo'], []).append(version)
        except (OSError, ValueError, KeyError) as error:
            warn(f'cannot read snapshot {directory}: {error!r}')
    return snapshots


def build_entry(repo, previous, config, has_build, builds, publication, snapshots):
    """config, has_build and builds are Unavailable instances if the source failed."""
    if isinstance(config, Unavailable):
        warn(f'{config}. Keeping the previous metadata.')
        config = {key: previous.get(key, '') for key in ('title', 'desc', 'version', 'fhir')}
    else:
        for field, name in (('title', 'title'), ('desc', 'description')):
            if not config[field]:
                warn(f'{repo}: no {name} in sushi-config.yaml')

    versions, category = [], ''
    if publication:
        try:
            versions, category = read_publication(publication)
        except (OSError, ValueError, KeyError) as error:
            warn(f'{repo}: cannot read publication {publication}: {error!r}')
    # a release that was also published formally is listed only once
    published = {version['v'] for version in versions if version['kind'] == 'released'}
    versions += [snapshot for snapshot in snapshots
                 if not (snapshot['kind'] == 'release' and snapshot['v'] in published)]
    versions.sort(key=lambda version: version['date'], reverse=True)

    previous_ci = previous.get('ci')
    if isinstance(has_build, Unavailable):
        warn(f'{has_build}. Keeping the previous build status.')
        has_build = previous_ci is not None
    if isinstance(builds, Unavailable):
        main_build = previous_ci or {}
        drafts = previous.get('drafts', [])
    else:
        repo_builds = builds.get(repo, {})
        main_build = repo_builds.get(MAIN_BRANCH, {})
        drafts = [
            {**build, 'branch': branch, 'url': f'{BUILD}/{GITHUB_ORG}/{repo}/branches/{quote(branch)}/index.html'}
            for branch, build in repo_builds.items()
            # ballots that are kept here are already listed
            if branch != MAIN_BRANCH and not any(s['dir'].endswith(f'-{branch}') for s in snapshots)
        ]
        drafts.sort(key=lambda draft: (draft['date'], draft['branch']), reverse=True)
    ci = None
    if has_build:
        ci = {'v': main_build.get('v') or config['version'], 'date': main_build.get('date', ''),
              'url': f'{BUILD}/{GITHUB_ORG}/{repo}/index.html'}

    return {
        'repo': repo,
        'title': config['title'] or repo,
        'desc': config['desc'],
        'org': publisher_of(repo),
        'official': repo.startswith(OFFICIAL_PREFIX),
        'fhir': config['fhir'],
        'version': config['version'],
        'category': clean(category),
        'publication': publication or '',
        'versions': versions,
        'ci': ci,
        'drafts': drafts,
    }


def attempt(function, *args):
    try:
        return function(*args)
    except Unavailable as error:
        return error


def select_repos(repos, configs, previous):
    """Return [(repo, config)] for all repositories that contain an IG."""
    selected = []
    for repo, config in zip(repos, configs):
        if config is None:
            if repo in previous:
                warn(f'{repo}: sushi-config.yaml no longer exists, the IG is not listed any more')
        elif isinstance(config, Unavailable) and not isinstance(config, InvalidConfig) and repo not in previous:
            # most repositories without an IG end up here during an outage
            warn(f'{config}. The repository is skipped.')
        else:
            selected.append((repo, config))
    return selected


def read_previous(page):
    match = re.search(r'<script[^>]*>(.*?)</script>', BLOCK.search(page)[1], re.S)
    data = json.loads(match[1]) if match and match[1].strip() else {}
    return {entry['repo']: entry for entry in data.get('igs', [])}


def render(orgs, entries):
    # one IG per line keeps the commits readable
    lines = ',\n'.join(json.dumps(entry, ensure_ascii=False) for entry in entries)
    data = f'{{"orgs": {json.dumps(orgs, ensure_ascii=False)},\n"igs": [\n{lines}\n]}}'
    # "<" must not appear, or a value could close the script element
    data = data.replace('<', '\\u003c')
    return ('<!-- @@begin-include -->\n<script id="ig-data" type="application/json">\n'
            f'{data}\n</script>\n<!-- @@end-include -->')


def main():
    page = Path('index.html').read_text(encoding='utf-8')
    if not BLOCK.search(page):
        sys.exit('index.html: include markers not found')
    previous = read_previous(page)

    repos = attempt(read_repos)
    if isinstance(repos, Unavailable):
        warn(f'{repos}. Keeping the previous list of IGs.')
        repos = list(previous)
    publications, snapshots = read_publications(), read_snapshots()

    with ThreadPoolExecutor(8) as pool:
        builds = pool.submit(attempt, read_builds)
        igs = select_repos(repos, pool.map(lambda repo: attempt(read_sushi_config, repo), repos), previous)
        has_build = list(pool.map(lambda ig: attempt(main_build_exists, ig[0]), igs))
        builds = builds.result()
    if isinstance(builds, Unavailable):
        warn(f'{builds}. Keeping the previous branches and build dates.')

    entries = [build_entry(repo, previous.get(repo, {}), config, exists, builds,
                           publications.get(repo), snapshots.get(repo, []))
               for (repo, config), exists in zip(igs, has_build)]
    listed = {repo for repo, _ in igs}
    for repo in sorted((set(publications) | set(snapshots)) - listed):
        warn(f'{repo}: has publications or snapshots here, but the repository is not listed')
    for entry in previous.values():
        for version in entry['versions']:
            directory = version['dir']
            if '/' not in directory and Path(directory, 'package.manifest.json').exists() \
                    and not Path(directory, 'snapshot.json').exists():
                warn(f'{directory}: snapshot.json is missing, so it is not shown any more')

    orgs = {}
    for entry in entries:
        name, short = PUBLISHERS.get(entry['org'], (entry['org'], entry['org']))
        orgs[entry['org']] = {'name': name, 'short': short}
    block = render(orgs, entries)
    updated = BLOCK.sub(lambda _: block, page)
    if updated != page:
        Path('index.html').write_text(updated, encoding='utf-8', newline='\n')
    print(f'{len(entries)} IGs, {"updated" if updated != page else "no changes"}')

    if os.environ.get('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8') as summary:
            summary.write(f'### {len(entries)} IGs, {len(warnings)} warnings\n\n')
            summary.writelines(f'- {message}\n' for message in warnings)


if __name__ == '__main__':
    main()
