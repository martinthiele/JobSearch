#!/usr/bin/env python3
"""Copy blank templates to a new folder outside the public repository. No network."""
import argparse
import shutil
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--destination', required=True, type=Path)
    args = parser.parse_args()
    repo = Path(__file__).resolve().parents[1]
    destination = args.destination.expanduser().resolve()
    if destination == repo or repo in destination.parents:
        parser.error('Choose a private destination outside the public repository.')
    if destination.exists():
        parser.error('Destination already exists. Choose a new folder; existing files are preserved.')
    destination.mkdir(parents=True, mode=0o700)
    folders = ['profile', 'leads', 'companies', 'applications', 'interviews', 'networking', 'tracker', 'records']
    for name in folders:
        (destination / name).mkdir(mode=0o700)
    locations = {
        'career-brief.md': 'profile', 'verified-experience-ledger.csv': 'profile',
        'accomplishment-story.md': 'profile', 'application-tracker.csv': 'tracker',
        'networking-tracker.csv': 'networking', 'application-answers.md': 'applications',
        'interview-sheet.md': 'interviews', 'weekly-review.md': 'tracker',
        'artifact-index.csv': 'tracker',
        'resume-discovery-log.md': 'profile',
        'leadership-questionnaire.md': 'profile',
        'ic-questionnaire.md': 'profile',
        'recommendation-evidence.md': 'profile',
    }
    for name, subfolder in locations.items():
        target = destination / subfolder / name
        shutil.copyfile(repo / 'templates' / name, target)
        target.chmod(0o600)
    notice = destination / 'PRIVATE_WORKSPACE.txt'
    notice.write_text('Keep this workspace out of public Git repositories. Local file modes do not control cloud sharing. Review any sync service and its permissions separately.\n', encoding='utf-8')
    notice.chmod(0o600)
    print(f'Created {destination} with {len(locations)} blank templates. No accounts connected and no files uploaded.')


if __name__ == '__main__':
    main()
