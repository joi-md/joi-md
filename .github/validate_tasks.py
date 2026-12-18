"""Check deployment targets and list the only files the workflow may stage."""

import re
from pathlib import Path

import yaml


def main() -> None:
    tasks = Path("tasks.yaml")
    if tasks.is_symlink():
        raise SystemExit("tasks.yaml must not be a symlink")

    for i, task in enumerate(yaml.safe_load(tasks.read_text()), start=1):
        path, url = task["path"], task["url"]
        if not re.fullmatch(r"[0-9]{4}-[a-z0-9-]+(?:/[A-Za-z0-9_-]+)+", path):
            raise SystemExit(f"Invalid statement path in task {i}")
        if not re.fullmatch(r"https://atcoder\.jp/contests/[\w-]+/tasks/[\w-]+", url, re.ASCII):
            raise SystemExit(f"Invalid AtCoder URL in task {i}")

        html = Path(path + ".html")
        sources = list(html.parent.glob(html.stem + "*.md"))
        if not sources or any(p.resolve() != p.absolute() for p in [html, *sources]):
            raise SystemExit(f"Missing Markdown or symlink in task {i}")
        print(html)


if __name__ == "__main__":
    main()
