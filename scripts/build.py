"""Собрать dist/app.pyz так, чтобы результат зависел только от кода."""
import sys
from pathlib import Path
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).parents[1]


def build(source, target):
    with ZipFile(target, "w") as archive:
        for file in sorted(source.rglob("*.py")):
            info = ZipInfo(file.relative_to(source).as_posix(), (1980, 1, 1, 0, 0, 0))
            info.external_attr = 0o644 << 16
            info.create_system = 3
            archive.writestr(info, file.read_bytes())


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dist/app.pyz"
    target.parent.mkdir(exist_ok=True)
    build(ROOT / "app", target)
