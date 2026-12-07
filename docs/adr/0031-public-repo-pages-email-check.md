# ADR 0031: public repository, Pages dashboard, commit address check, branch protection

Status: **accepted** (owner, 2026-12-01). Follows the repo-pincer audit of 2026-12-01.

## Context

The repository is public by design: it archives public health data, and the only thing
withheld is the model's output, until G4 (I11). The audit found that HANDOFF and the progress
log still described a private repository, and that 52 commits on main carry the owner's account
email in their author metadata: the first commit ("Create README") and the merge commits of the
pull requests merged on github.com (PRs #1 to #68), all made before the account's email privacy
setting was on. The full-history scan (`measles guard hygiene --history`) finds them, but it was
meant to run only at G5. (A first count of 44, with some reachable only through tags, came from
a shallow clone and was wrong.)

## Decision

1. **Existing commits stay as they are** and are recorded as a known exception (B13): their
   full SHAs are listed in `ingest/guards/metadata_exceptions.txt`, without any address.
   History is not rewritten. The owner turns on GitHub's
   "Keep my email addresses private" setting so that no new web merge carries the address (B19).
2. **New commits are checked.** CI scans author and committer addresses of every pushed range
   (`measles guard hygiene --commits BASE..HEAD`, the pull request's own head for pull requests),
   and `make check` runs the full-history scan over branches and tags; both skip only the listed
   exceptions. GitHub's `pull/N/merge` test merges are left out: GitHub makes them under the
   pull request author's identity and they never land in the repository. A merge made on github.com is checked by the CI run on
   the push to main, after the fact: the check reports it, it cannot prevent it.
3. **The public dashboard is published on GitHub Pages** by the weekly release workflow (job
   `pages`; since 2026-12-07 a separate workflow after every capture, ADR 0032), from the `--public` build only, so forecast and watchlist panels stay out until G4.
   The private-mode build stays a release artifact. Needs the Pages source set to GitHub
   Actions (B20).
4. **Branch protection for main is wanted.** The capture and release bots push data commits
   directly to main, and those pushes run their own guards instead of CI (E18). Requiring a pull
   request or passing checks on main would block them unless the GitHub Actions bot can be
   exempted. Whether a personal-account repository can exempt it could not be checked: GitHub's
   documentation was not reachable from this session. Until it is checked (B21), the safe part
   is a rule that blocks force pushes and deletion of main, which never affects the bots.

## Consequences

- HANDOFF D09, U23, the G5 row and ADR 0017 note the public repository (PR #69).
- A new personal address in commit metadata now fails CI. If one appears (for example a web
  merge before B19 is done), its SHA is added to the exceptions file in a reviewed PR, with the
  reason; the list only grows.
- The Pages job fails until B20 is done; the release itself and its tag do not depend on it.
