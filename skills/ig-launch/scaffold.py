#!/usr/bin/env python3
"""scaffold.py - create the account's folders in the current project. Overwrites nothing."""
import pathlib
import shutil

HERE = pathlib.Path(__file__).resolve().parent
BASE = pathlib.Path(".claude/instagram")

for folder in ("research/niche", "brand"):
    (BASE / folder).mkdir(parents=True, exist_ok=True)
target = BASE / "account.md"
if target.exists():
    print(f"kept    {target}")
else:
    shutil.copyfile(HERE / "templates" / "account.md", target)
    print(f"created {target}")
print(f"account folder: {pathlib.Path.cwd()}")
