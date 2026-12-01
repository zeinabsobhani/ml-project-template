# ml-project-template

Starter repo for the upskilling-plan projects. It bakes in the rules every project follows:
`pytest` with at least one integration test, `ruff` + `mypy` on every commit via `pre-commit`,
a one-page design doc in `docs/` before building, and CI that runs the same checks on every PR.

## Start a new project from this template

1. On GitHub: **Use this template → Create a new repository** (public), then clone it.
2. Rename the package and regenerate the lockfile:

   ```bash
   uv run python scripts/rename_project.py my-new-project
   uv lock && uv sync
   ```

3. Install the git hooks and run the full check once:

   ```bash
   make setup
   make check
   ```

4. Copy `docs/design-doc-template.md` to `docs/design.md` and fill the first four sections
   before writing any real code.

## Day-to-day

| Command | What it does |
|---------|--------------|
| `uv add <pkg>` | add a runtime dependency (`uv add --dev <pkg>` for tooling) |
| `uv run <cmd>` | run anything inside the project environment |
| `make fmt` | auto-fix lint findings and format |
| `make check` | lint + types + all tests (what CI runs) |
| `make test-unit` | the fast tests only |
| `uv run pre-commit autoupdate` | bump the pinned hook versions |

Data, model weights and MLflow artifacts are git-ignored on purpose; they live in S3 or the
model registry, and the README of each project says where.

## Layout

```
src/<package>/     code (src layout: tests import the installed package, not the folder)
tests/             unit tests + `@pytest.mark.integration` tests
docs/              design doc, decisions log, write-up drafts
scripts/           one-off helpers that are not part of the package
.github/           CI workflow and the PR self-review checklist
```

## Requirements

[uv](https://docs.astral.sh/uv/) and `make`. uv installs the right Python (see `.python-version`)
on first `uv sync`.
