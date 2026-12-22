"""Delete the builds of working branches in the repository root.

Working versions are on build.fhir.org. Formal publications (package-registry.json) and
directories with a snapshot.json are never touched. Without --apply nothing is deleted.

    python prune_previews.py [--prefix r4-ELGA-IV-Diabetes] [--apply]
"""
import argparse
import json
import shutil
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--prefix', default='', help='only directories whose name starts like this')
    parser.add_argument('--apply', action='store_true', help='delete the directories')
    args = parser.parse_args()

    packages = json.loads(Path('package-registry.json').read_text(encoding='utf-8'))['packages']
    publications = {package['path'].split('/')[0] for package in packages}
    count = 0
    for directory in sorted(path for path in Path('.').iterdir() if path.is_dir()):
        is_build = (directory / 'package.manifest.json').exists() or (directory / '_index.yml').exists()
        if (not is_build or directory.name in publications or (directory / 'snapshot.json').exists()
                or not directory.name.startswith(args.prefix)):
            continue
        count += 1
        print(f'{"deleting" if args.apply else "would delete"}: {directory.name}')
        if args.apply:
            shutil.rmtree(directory)
    print(f'{count} directories' + ('' if args.apply else ', nothing deleted (use --apply)'))


if __name__ == '__main__':
    main()
