"""Check local Markdown links, fences and whitespace without network access."""
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


def check(root: Path) -> list[str]:
    root = root.resolve()
    errors = []
    for path in sorted(root.rglob('*.md')):
        if any(part.startswith('.') for part in path.relative_to(root).parts):
            continue
        content = path.read_text(encoding='utf-8')
        name = path.relative_to(root)
        fence = None
        if not content.endswith('\n'):
            errors.append(f'{name}: missing final newline')
        for number, line in enumerate(content.splitlines(), 1):
            location = f'{name}:{number}'
            if line.rstrip() != line:
                errors.append(f'{location}: trailing whitespace')
            marker = re.match(r'^\s{0,3}(`{3,}|~{3,})(.*)$', line)
            if marker:
                delimiter, suffix = marker.groups()
                if fence is None:
                    fence = delimiter
                elif (delimiter[0] == fence[0] and len(delimiter) >= len(fence)
                      and not suffix.strip()):
                    fence = None
                continue
            if fence:
                continue
            # This repository uses inline Markdown links. Strip code spans so
            # illustrative link syntax is not treated as a real dependency.
            prose = re.sub(r'`+[^`]*`+', '', line)
            for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)', prose):
                target = target.strip()
                if target.startswith('<') and target.endswith('>'):
                    target = target[1:-1]
                parsed = urlsplit(target)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                destination = (path.parent / unquote(parsed.path)).resolve()
                if not destination.is_relative_to(root):
                    errors.append(f'{location}: link escapes repository: {target}')
                elif not destination.exists():
                    errors.append(f'{location}: missing local target: {target}')
        if fence:
            errors.append(f'{name}: unclosed code fence')
    return errors


if __name__ == '__main__':
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    if not root.is_dir():
        sys.exit(f'Not a directory: {root}')
    errors = check(root)
    for error in errors:
        print(error)
    print(f'Documentation check: {len(errors)} error(s)')
    sys.exit(bool(errors))
