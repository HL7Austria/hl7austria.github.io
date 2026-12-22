"""Regenerate the data block of index.html from ig-list.yml.

Sources: sushi-config.yaml of each IG repository, package-list.json and
package.manifest.json in this repository, and build.fhir.org for working versions.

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
BLOCK = re.compile(r'<!--\s*@@begin-include\s*-->(.*?)<!--\s*@@end-include\s*-->', re.S)
FHIR_NAMES = {'3.0': 'STU3', '4.0': 'R4', '4.3': 'R4B', '5.0': 'R5', '6.0': 'R6'}

warnings = []


class Unavailable(Exception):
    """The source could not be read, so nothing is known about its content."""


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


def read_sushi_config(repo):
    body = fetch(f'{RAW}/{repo}/HEAD/sushi-config.yaml')
    if body is None:
        raise Unavailable(f'{repo}: sushi-config.yaml not found')
    try:
        # SUSHI accepts tabs after a key, PyYAML does not
        root = yaml.compose(body.decode('utf-8-sig').replace('\t', ' '), yaml.SafeLoader)
    except (yaml.YAMLError, UnicodeDecodeError) as error:
        raise Unavailable(f'{repo}: sushi-config.yaml is invalid: {clean(error)}') from error
    if not isinstance(root, yaml.MappingNode):
        raise Unavailable(f'{repo}: sushi-config.yaml is invalid')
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


def read_snapshot(snapshot):
    directory = snapshot['dir']
    manifest = json.loads(Path(directory, 'package.manifest.json').read_text(encoding='utf-8'))
    built = manifest['date']
    return {
        'v': manifest['version'],
        'kind': snapshot['kind'],
        'label': snapshot.get('label', ''),
        'date': str(snapshot.get('date') or f'{built[:4]}-{built[4:6]}-{built[6:8]}'),
        'dir': directory,
        'url': f'{quote(directory)}/index.html',
    }


def build_entry(ig, previous, config, has_build, builds):
    """config, has_build and builds are Unavailable instances if the source failed."""
    repo = ig['repo']
    if isinstance(config, Unavailable):
        warn(f'{config}. Keeping the previous metadata.')
        config = {key: previous.get(key, '') for key in ('title', 'desc', 'version', 'fhir')}
    else:
        for field, name in (('title', 'title'), ('desc', 'description')):
            if not config[field] and not ig.get(name):
                warn(f'{repo}: no {name} in sushi-config.yaml')

    versions, category = [], ''
    if ig.get('publication'):
        try:
            versions, category = read_publication(ig['publication'])
        except (OSError, ValueError, KeyError) as error:
            warn(f'{repo}: cannot read publication {ig["publication"]}: {error!r}')
    kept_dirs = {snapshot['dir'] for snapshot in ig.get('snapshots', [])}
    for snapshot in ig.get('snapshots', []):
        if snapshot.get('listed', True):
            try:
                versions.append(read_snapshot(snapshot))
            except (OSError, ValueError, KeyError) as error:
                warn(f'{repo}: cannot read snapshot {snapshot["dir"]}: {error!r}')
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
            if branch != MAIN_BRANCH and f'{ig.get("preview_prefix")}-{branch}' not in kept_dirs
        ]
        drafts.sort(key=lambda draft: (draft['date'], draft['branch']), reverse=True)
    ci = None
    if has_build:
        ci = {'v': main_build.get('v') or config['version'], 'date': main_build.get('date', ''),
              'url': f'{BUILD}/{GITHUB_ORG}/{repo}/index.html'}

    entry = {
        'repo': repo,
        'title': clean(ig.get('title')) or config['title'] or repo,
        'desc': clean(ig.get('description')) or config['desc'],
        'org': ig['org'],
        'official': bool(ig['official']),
        'fhir': config['fhir'],
        'version': config['version'],
        'category': clean(ig.get('category') or category),
        'prefix': ig.get('preview_prefix', ''),
        'publication': ig.get('publication', ''),
        'versions': versions,
        'ci': ci,
        'drafts': drafts,
    }
    if ig.get('superseded_by'):
        entry['supersededBy'] = ig['superseded_by']
    if ig.get('ballot'):
        entry['ballot'] = {key: str(value) for key, value in ig['ballot'].items()}
    return entry


def find_unlisted(known):
    """Warn about repositories with a sushi-config.yaml that nobody decided on yet."""
    headers = {}
    if os.environ.get('GITHUB_TOKEN'):
        headers['Authorization'] = f'Bearer {os.environ["GITHUB_TOKEN"]}'
    try:
        names, page = [], 1
        while True:
            body = fetch(f'https://api.github.com/orgs/{GITHUB_ORG}/repos?per_page=100&page={page}', headers=headers)
            repos = json.loads(body or b'[]')
            names += [repo['name'] for repo in repos if not repo['archived']]
            if len(repos) < 100:
                break
            page += 1
    except Unavailable as error:
        warn(f'Cannot check for unlisted repositories: {error}')
        return
    for name in sorted(set(names) - known):
        config = attempt(fetch, f'{RAW}/{name}/HEAD/sushi-config.yaml', 'HEAD')
        if config is not None and not isinstance(config, Unavailable):
            warn(f'{name}: has a sushi-config.yaml but is neither listed nor ignored in ig-list.yml')


def attempt(function, *args):
    try:
        return function(*args)
    except Unavailable as error:
        return error


def check_list(ig_list):
    repos = [ig['repo'] for ig in ig_list['igs']]
    problems = [f'{repo} is listed twice' for repo in set(repos) if repos.count(repo) > 1]
    for ig in ig_list['igs']:
        if ig.get('org') not in ig_list['orgs']:
            problems.append(f'{ig["repo"]}: unknown org {ig.get("org")!r}')
        if 'official' not in ig:
            problems.append(f'{ig["repo"]}: "official" is missing')
        if ig.get('superseded_by') and ig['superseded_by'] not in repos:
            problems.append(f'{ig["repo"]}: superseded_by {ig["superseded_by"]!r} is not listed')
        for snapshot in ig.get('snapshots', []):
            if snapshot.get('kind') not in ('ballot', 'release'):
                problems.append(f'{ig["repo"]}: {snapshot.get("dir")} needs kind ballot or release')
    if problems:
        sys.exit('ig-list.yml: ' + '; '.join(problems))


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
    ig_list = yaml.safe_load(Path('ig-list.yml').read_text(encoding='utf-8'))
    check_list(ig_list)
    igs = ig_list['igs']
    page = Path('index.html').read_text(encoding='utf-8')
    if not BLOCK.search(page):
        sys.exit('index.html: include markers not found')
    previous = read_previous(page)

    repos = [ig['repo'] for ig in igs]
    with ThreadPoolExecutor(8) as pool:
        builds = pool.submit(attempt, read_builds)
        configs = list(pool.map(lambda repo: attempt(read_sushi_config, repo), repos))
        has_build = list(pool.map(lambda repo: attempt(main_build_exists, repo), repos))
        builds = builds.result()
    if isinstance(builds, Unavailable):
        warn(f'{builds}. Keeping the previous branches and build dates.')

    entries = [build_entry(ig, previous.get(ig['repo'], {}), config, exists, builds)
               for ig, config, exists in zip(igs, configs, has_build)]
    find_unlisted(set(repos) | set(ig_list.get('ignore') or []))

    block = render(ig_list['orgs'], entries)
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
