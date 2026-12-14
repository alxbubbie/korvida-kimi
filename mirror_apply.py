#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
mirror_apply.py — раскладывает зеркало принятого с мака по файлам репозитория.

Вход: JSON из GET /kimi/mirror (skills[], prompts[]).
Выход: skills/<имя>/SKILL.md и prompts/<имя>.md в рабочей папке.

Диалоги в зеркале отсутствуют: если в JSON встретилась запись kind == "dialogue",
она пропускается и ничего не пишется.
"""
import json
import pathlib
import sys


def main():
    if len(sys.argv) < 2:
        print("usage: mirror_apply.py mirror.json")
        return 2
    data = json.load(open(sys.argv[1], encoding="utf-8"))
    root = pathlib.Path(".")
    written = []
    for group in ("skills", "prompts"):
        for item in data.get(group, []):
            if item.get("kind") == "dialogue":
                continue
            repo_path = item.get("repo_path")
            body = item.get("content") or ""
            if not repo_path or not body.strip():
                continue
            path = root / repo_path
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(body.rstrip() + "\n", encoding="utf-8")
            written.append(repo_path)
    print("обновлено файлов: %d" % len(written))
    for w in written:
        print(" -", w)
    return 0


if __name__ == "__main__":
    sys.exit(main())
