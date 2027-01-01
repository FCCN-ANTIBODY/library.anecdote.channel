# Working in this repository

**It is a stub, except `XRAY.md`, which is built.** Read `README.md`, then
`notes/library.anecdote.channel/study/BOTTLES.md` and `OPEN.md` beside it, then the design it came from:
`civic-node/docs/proto-issues/library-the-knowledge-kind.md`.

**If you arrived from outside the constellation, read [`ADOPTING.md`](ADOPTING.md) first instead.**
It is the entry point for somebody who does not yet know our words, and it exists here because
enumeration is what a library is for.

## The rules most likely to be broken here

1. **A category is not an engine.** Do not add machinery because a category name suggested it.
2. **No library card.** Anything that makes lending depend on this software being up, reachable, or
   asked first is wrong. The bottle spec does the work; this repo enumerates and admits.
3. **No front desk.** Nothing here adjudicates whether a change to a bottle is allowed.
4. **`README.md` is the index, and it has front matter.** Do not add an `index.md`, do not
   introduce a redirect, and do not strip the fence -- `permalink: /` is what makes the README
   build to `index.html`. See `EXHIBIT.md`.
5. **Do not resolve `OPEN.md` §1 locally.** Whether `library` subsumes `bottles` touches D4 and D11
   and belongs in anecdote.channel's `decisions.md` (its notes). **Still true, and the answer has arrived
   anyway** — the operator wants `bottles.anecdote.channel` back as its own repository, so they do
   not collapse. That is recorded in §1 as a decision *arriving*, not one taken here, and the
   decision record is still owed. Do not upgrade the note into a ruling.
6. **`adoption/engines.yml` is a catalogue, never an authority.** Every row carries `declared:`.
   A `transcribed` row is a debt, and it is **deleted** the day the engine ships its own `peers:`
   block — never kept as a fallback. See `PEERS.md`, "the second surface".
7. **`BOTTLES.md` is a consumer's requirements, not a spec.** If it starts describing how a bottle
   is encoded rather than what this library needs, it has drifted into somebody else's repository.
   The wire format is meant to be implementable twice, which it cannot be while it lives here.

## Conventions

Branch from an up-to-date `origin/main`, never commit to `main`, open a PR. Keep a `.pr` file at the
repo root holding what the PR would say — and **empty it in the same act that opens the PR**, because
it is a slot and not an archive.

## Notes, at `notes/`

Design notes, research, plans and experiments go in `notes/`, not in this repo. It is the private
[DiscoveryWritten/notes](https://github.com/DiscoveryWritten/notes) on its `library.anecdote.channel` branch; follow its
`CONVENTIONS.md`. Fill it with `git submodule update --init --checkout notes`, then switch to a branch before
you write. `update = none` keeps CI, and anyone who mounts this repo, from trying to fetch it.

A comment or a data file here that names `OPEN.md` or `BOTTLES.md` means the file of that name in `notes/library.anecdote.channel/study/`.

Comments in code and config are one line. Anything longer goes in `notes/library.anecdote.channel/comments/`, one note per source file at
the same path, which is where the long comments that used to be here went.
