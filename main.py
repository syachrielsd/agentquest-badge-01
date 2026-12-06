#!/usr/bin/env python3
"""AgentQuest badge entry — copy-only entrypoint.

The badge image is rendered at build time and committed as entry.png.
This program only copies that committed artifact to the grader's output
directory. Standard library only: no rendering, no fonts, no network.
"""
import os
import shutil
import stat
import sys

ENTRY_NAME = "entry.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, ENTRY_NAME)

    if not os.path.isfile(src):
        sys.stderr.write("error: committed %s not found next to main.py\n"
                         % ENTRY_NAME)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, ENTRY_NAME)

    if os.path.abspath(src) == os.path.abspath(dst):
        # Already in place (e.g. output dir == repo dir); nothing to copy.
        return 0

    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)

    # Self-check: the output must be an exact copy of the committed image.
    if os.path.getsize(dst) != os.path.getsize(src):
        sys.stderr.write("error: copied %s size mismatch\n" % ENTRY_NAME)
        return 1
    with open(src, "rb") as f_src, open(dst, "rb") as f_dst:
        if f_src.read() != f_dst.read():
            sys.stderr.write("error: copied %s content mismatch\n"
                             % ENTRY_NAME)
            return 1
    if stat.S_IMODE(os.stat(dst).st_mode) != 0o644:
        sys.stderr.write("error: copied %s mode is not 0644\n" % ENTRY_NAME)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
