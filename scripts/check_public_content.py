#!/usr/bin/env python3
"""Check public kit structure and obvious disclosure patterns; not a privacy guarantee."""
import csv
import re
from pathlib import Path
from urllib.parse import unquote


def main():
    root = Path(__file__).resolve().parents[1]
    issues = []
    files = [p for p in root.rglob('*') if p.is_file() and '.git' not in p.relative_to(root).parts and '__pycache__' not in p.parts]
    required = ['README.md', 'QUICKSTART.md', 'START_HERE_PROMPT.md', 'AGENTS.md', 'LICENSE']
    for name in required:
        if not (root / name).is_file():
            issues.append(f'Missing {name}')
    for path in files:
        relative = path.relative_to(root).as_posix()
        if path.suffix not in {'.md', '.csv', '.py', ''} and path.name != '.gitignore':
            issues.append(f'Unexpected file type: {relative}')
        text = path.read_text(encoding='utf-8')
        # The checker contains patterns, not actual candidate records.
        if path != Path(__file__).resolve():
            patterns = {
                'email address': r'\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b',
                'absolute personal path': r'/(?:Users|home)/[A-Za-z0-9_.-]+/',
                'private cloud file link': r'https://(?:drive|docs)\.google\.com/(?:file|drive/folders|document|spreadsheets)/',
                'personal LinkedIn URL': r'https://(?:www\.)?linkedin\.com/(?:in|messaging)/',
                'token-shaped string': r'\b(?:ghp_|github_pat_|sk-)[A-Za-z0-9_\-]{16,}',
            }
            for label, pattern in patterns.items():
                if re.search(pattern, text, re.I):
                    issues.append(f'{relative}: possible {label}')
        if path.suffix == '.md':
            for target in re.findall(r'\]\(([^)]+)\)', text):
                if target.startswith(('https://', 'http://', '#', 'mailto:')):
                    continue
                clean = unquote(target.split('#', 1)[0])
                if clean and not (path.parent / clean).exists():
                    issues.append(f'{relative}: missing relative link {target}')
        if path.suffix == '.csv':
            rows = list(csv.reader(text.splitlines()))
            if len(rows) != 1 or not rows[0] or len(set(rows[0])) != len(rows[0]):
                issues.append(f'{relative}: templates must contain one unique header row and no personal data')
    if issues:
        print('\n'.join(issues))
        raise SystemExit(1)
    print(f'Checked {len(files)} files: links, blank CSVs and obvious disclosure patterns passed. Human privacy review is still required.')


if __name__ == '__main__':
    main()
