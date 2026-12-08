"""record -- an x-ray branch read straight from git: no checkout, no holding, no file opened. XRAY.md."""
import subprocess
from pathlib import PurePosixPath

from . import scopes


def git(repo, *args):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"git {' '.join(args)}: {r.stderr.strip()}")
    return r.stdout


def lines_at(repo, rev, path):
    return scopes.lines_of(git(repo, "show", f"{rev}:{path}"))


def things(repo, rev):
    """folder -> {reader: lines}, for every folder on REV holding a .scopes file, and the WORN lines each wears."""
    every = [PurePosixPath(p) for p in git(repo, "ls-tree", "-r", "--name-only", rev).splitlines()]
    files = [f for f in every if f.suffix == ".scopes"]
    worn_at = {str(f.parent): lines_at(repo, rev, str(f)) for f in files if f.name == scopes.WORN}
    out = {}
    for f in files:
        if f.name != scopes.WORN:
            out.setdefault(str(f.parent), {})[f.stem] = lines_at(repo, rev, str(f))
    worn = {}
    for d in out:
        chain = [str(p) for p in reversed(PurePosixPath(d).parents)] + [d]
        worn[d] = [ln for p in chain for ln in worn_at.get(p, [])]
    for f in every:
        if f.suffix != ".scopes" and str(f.parent) in out:
            out[str(f.parent)].setdefault(BYTES, []).append(f.name)
    return out, worn


BYTES = "(bytes)"


def held(readers):
    """Who has the bytes: each reader that wrote a `hash.` line, and (bytes) when a file sits in the thing itself.
    Empty means listed: something was said about it, and nobody here has read it."""
    return [r for r, lines in sorted(readers.items()) if r == BYTES or any(ln.startswith("hash.") for ln in lines)]


def find(repo, rev, asked):
    found, (all_, worn) = [], things(repo, rev)
    for d, readers in all_.items():
        r = scopes.find(asked, worn[d] + [ln for ls in readers.values() for ln in ls])
        if r:
            used, runs, opens = r
            found.append((not opens, runs, d, used))
    return [(d, used) for _, _, d, used in sorted(found)]


def pre_push(lan):
    """A pre-push hook: retain/ refs go to these hosts and to no other remote."""
    hosts = " ".join(lan)
    return f"""#!/bin/sh
# retain/ stays on this CPU and its LAN: only {hosts or 'no remote'} takes it. XRAY.md, retain.
for h in {hosts}; do case "$2" in *"$h"*) exit 0 ;; esac; done
while read l ls r rs; do
  case "$r" in refs/heads/retain/*) echo "xray: $r is retained; $1 is not on the LAN" >&2; exit 1 ;; esac
done
exit 0
"""
