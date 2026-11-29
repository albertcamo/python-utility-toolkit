import argparse
from pathlib import Path
import shutil

CATEGORIES = {'.jpg': 'images', '.jpeg': 'images', '.png': 'images', '.pdf': 'documents', '.txt': 'documents', '.zip': 'archives', '.mp3': 'audio'}


def plan_moves(root: Path):
    if not root.is_dir():
        raise ValueError('Provide an existing directory')
    for source in sorted(root.iterdir()):
        if source.is_symlink() or not source.is_file() or source.name.startswith('.'):
            continue
        category = CATEGORIES.get(source.suffix.lower())
        if category:
            target_dir = root / category
            if target_dir.is_symlink() or (target_dir.exists() and not target_dir.is_dir()):
                continue
            target = target_dir / source.name
            if not target.exists() and not target.is_symlink():
                yield source, target


def organize(root: Path, apply: bool = False):
    for source, target in plan_moves(root):
        print(f'{source.name} -> {target.relative_to(root)}')
        if apply:
            target.parent.mkdir(exist_ok=True)
            if target.parent.is_symlink():
                continue
            with source.open('rb') as src, target.open('xb') as dst:
                shutil.copyfileobj(src, dst)
            shutil.copystat(source, target)
            source.unlink()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Preview or organize files by extension')
    parser.add_argument('directory', type=Path)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    try:
        organize(args.directory, args.apply)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
