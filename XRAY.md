# X-rays: what a library knows about bytes it may not hold

`status: draft`, 2026-12-08. Built: [`xray/scopes.py`](xray/scopes.py), [`xray/record.py`](xray/record.py),
[`bin/xray`](bin/xray).

An x-ray is metadata about a thing, kept in git, with no payload and no path. It is how a library
enumerates: a catalogue that can say what something is without opening it, and without having it.

Two working x-rays came before this one. FCPM's `fcpm library xray` records a holding's shape
(names, sizes, times) on `retain/<machine>`. flightplan's `fp xray` soaks lines out of audio onto a
branch per holding. Both use the same line format, copied between them. That format and the record's
shape now live here, so a third user does not make a third copy.

## The record

- **A branch can mix sources.** Things from different places sit side by side on one branch, and
  each says where it came from in its own lines (`url.`, `host.`, `found.by.`). A branch per source
  or per station still works, but it is not required. One commit per look. Never merged into `main`.
- **A thing is a folder.** Its name is a slug, never a local path.
- **A reader writes one file in it, `<reader>.scopes`, and touches nothing else.** Any process can be
  a reader. Lines are flat and dotted ([`scopes.py`](xray/scopes.py)): `kind.pdf`, `acres.89..56`.
- **`WORN.scopes` is worn by everything below its folder.** `city.fort-collins` at the top, once.
- **Where a holding sits is the machine's business.** A label binds to a folder in that machine's own
  config, never in git.
- **A reader may keep a table instead of lines** when a thing per entry would be absurd: FCPM's
  `<holding>/xray.tsv` is one. `bin/xray` reads `.scopes` only.

## Held, or listed

A library can x-ray what it holds. It can also list what it knows was released and does not hold:
a city agenda PDF, a dataset's catalogue entry, a song someone else published.

**A thing is held when something here has its bytes.** That shows in one of two ways: a reader wrote
a `hash.<algorithm>.<value>` line, which only reading the bytes can produce, or a file other than
`.scopes` sits in the thing's own folder. Otherwise the thing is **listed**: lines were written about it,
and nobody here has read it. Having a second reader does not make a thing held. A path, a route or a
classification is only more description.

`bin/xray list` says which, and **by whom**. The holder is the reader that wrote the hash, so a reader
named for the place that ran it (`bay1-intake`) shows where the bytes are. On a mixed branch, that is
how provenance travels: per reader and per line, not per branch.

This is what lets flightplan, or a civic node, plan against a thing before it owns it, and what makes
two libraries' records comparable. The custody claim ([README](README.md#holding-and-the-bytes-it-does-not-have))
is still the bottle's: an x-ray says a thing was seen, never that it is here now.

## `retain/`

**A branch whose name begins `retain/` stays on the CPU that wrote it and its LAN.** It is pushed
to the hosts in `git config library.lan` and to no other remote. `bin/xray hook` installs the
pre-push hook that refuses the rest. FCPM's `origin.local` is one such host.

Any other name may be published. `xray/<holding>` is the suggested name for one that is.

## Reading

```
bin/xray -C REPO list REV            # held or listed, and each thing's readers
bin/xray -C REPO find REV WORDS...   # things whose lines, together, say every word
bin/xray -C REPO show REV THING
bin/xray -C REPO hook
```

`REV` is any branch, including a fetched one (`origin/tap-tap`). Nothing is checked out and nothing
is opened, so a library can read another's x-rays without holding a byte of either's.

Writing is a reader's job. This engine ships no readers: audio's are flightplan's, documents' will be
whoever reads documents.

Tests: `python3 -m unittest xray.test_xray`.
