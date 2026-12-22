"""Delete preview directories (<preview_prefix>-<branch>) that are no longer needed.

Working versions are on build.fhir.org. Publications and snapshots listed in
ig-list.yml are never touched. Without --apply nothing is deleted.

    python prune_previews.py [--repo ELGA-IV-Diabetes-R4] [--apply]
"""
import argparse
import shutil
from pathlib import Path

import yaml


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--repo', help='only this IG repository')
    parser.add_argument('--apply', action='store_true', help='delete the directories')
    args = parser.parse_args()

    igs = yaml.safe_load(Path('ig-list.yml').read_text(encoding='utf-8'))['igs']
    if args.repo and args.repo not in [ig['repo'] for ig in igs]:
        parser.error(f'{args.repo} is not in ig-list.yml')
    keep = {Path(ig['publication']).parts[0] for ig in igs if ig.get('publication')}
    keep |= {snapshot['dir'] for ig in igs for snapshot in ig.get('snapshots', [])}
    # longest prefix first, so that a longer name is not claimed by a shorter prefix
    prefixes = sorted(((ig['preview_prefix'], ig['repo']) for ig in igs if ig.get('preview_prefix')),
                      key=lambda item: len(item[0]), reverse=True)

    count = 0
    for directory in sorted(path for path in Path('.').iterdir() if path.is_dir()):
        repo = next((repo for prefix, repo in prefixes if directory.name.startswith(f'{prefix}-')), None)
        if repo is None or directory.name in keep or (args.repo and repo != args.repo):
            continue
        count += 1
        print(f'{"deleting" if args.apply else "would delete"}: {directory.name}  ({repo})')
        if args.apply:
            shutil.rmtree(directory)
    print(f'{count} directories' + ('' if args.apply else ', nothing deleted (use --apply)'))


if __name__ == '__main__':
    main()
