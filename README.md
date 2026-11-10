# Python Project Checklist (2026)

> Steps to check when starting a Python project.

Use this as a menu, adapted to what you are building:

- **Baseline:** version control, a declared Python version, dependencies, a useful
  README, tests, formatting, and CI for shared projects.
- **Recommended:** type checking, pre-commit hooks, standard development commands,
  dependency updates, and contribution instructions.
- **Situational:** publishing and release automation for packages; structured
  logging and deployment checks for services; PR automation for busier repositories.

A script does not need every service or publishing tool listed here. Sections
below identify optional additions; choose them when they solve a concrete need.

A refresh of [codingjerk/python-project-checklist](https://github.com/codingjerk/python-project-checklist),
whose category structure still holds up but whose tool picks predate the uv era
(last commit January 2024).

- [ ] Use [version control](#version-control)
- [ ] Setup [project layout & Python version](#project-layout--python-version)
- [ ] Setup [dependency management](#dependency-management)
- [ ] Standardize [development commands & tools](#development-commands--tools)
- [ ] Add [documentation](#documentation)
- [ ] Add [license](#license)
- [ ] Add [tests](#tests)
- [ ] Add [linting & formatting](#linting--formatting)
- [ ] Add [type checking](#type-checking)
- [ ] Setup [pre-commit hooks](#pre-commit-hooks)
- [ ] Check [logging](#logging)
- [ ] Setup [continuous integration](#continuous-integration)
- [ ] Setup [release & publishing](#release--publishing)
- [ ] Harden [supply chain & security](#supply-chain--security)
- [ ] Make [contribution](#contribution) easier
- [ ] Add [agent-readable docs](#agent-readable-docs)

---

## Version Control

- [ ] Use **git**
- [ ] Add `.gitignore` ([gitignore.io](https://gitignore.io/), or `uv init` writes one)
- [ ] Use [conventional commits](https://www.conventionalcommits.org/en/v1.0.0/)
  - [ ] Consider **commitizen** ([cz](https://commitizen-tools.github.io/commitizen/)) to enforce them
- [ ] Add `CODEOWNERS` if more than one person reviews
- [ ] Protect the default branch (require PR + passing CI)

## Project Layout & Python Version

- [ ] Use the **`src/` layout** — prevents accidentally importing the working
      directory instead of the installed package
- [ ] Pin a `.python-version` file (uv reads it automatically)
- [ ] Target **Python 3.12+** — 3.10 reaches end-of-life in October 2026
- [ ] Declare `requires-python` in `pyproject.toml`
- [ ] Decide your support window up front (typically the last 3-4 releases) and
      test the whole range in CI

```
my-project/
├── src/my_project/
│   ├── __init__.py
│   └── py.typed          # only if this is a library shipping type hints
├── tests/
├── pyproject.toml
├── uv.lock
└── .python-version
```

## Dependency Management

- [ ] Use **uv** — installs Python itself, manages the venv, resolves, locks, and runs
  - `uv init`, `uv add <pkg>`, `uv sync`, `uv run <cmd>`
- [ ] Commit `uv.lock` for applications; for libraries, commit it too but keep
      `pyproject.toml` constraints loose
- [ ] Use **PEP 735 `[dependency-groups]`** for dev dependencies — standardized
      and tool-agnostic, unlike Poetry's proprietary groups
- [ ] Declare metadata via **PEP 621** `[project]` table
- [ ] Pick a build backend: **hatchling** (good default) or `uv_build`

*Poetry and PDM still work fine. uv is the current default because it collapses
pyenv + pip + pip-tools + virtualenv + pipx into one fast binary.*

## Development Commands & Tools

**Recommended:** give contributors one documented interface to routine tasks.

- [ ] Provide `setup`, `check`, `test`, and, for packages, `build` and
      `release-check` commands using Make, just, or a Python task runner
- [ ] Have CI call the same commands contributors run locally
- [ ] Make `check` read-only: report formatting problems without rewriting files
  - Keep hooks that can apply fixes in a separate `hooks` command; CI should fail
    when they change files so contributors commit the fixes
- [ ] Explain prerequisites and show the available commands with `make help`
- [ ] Commit the dependency lockfile and use `uv sync --locked` in CI so checks
      fail when dependency declarations and the lockfile disagree
- [ ] **Optional:** use [mise](https://mise.jdx.dev/) to pin tools outside the
      Python environment, such as actionlint, shellcheck, and Markdown tooling
  - Keep Python dependencies in `pyproject.toml` / `uv.lock`; document which tool
    manages each executable rather than maintaining competing version pins
  - Prefer explicit versions over `latest`; review tool updates through PRs

The [example Makefile](examples/Makefile) provides a common interface. Make needs
to be installed separately; on Windows, use WSL or translate these commands to
a task runner supported by your team.

## Documentation

- [ ] Add `README.md`
  - [ ] Intro — what it is, in two sentences
  - [ ] Installation / deploy section
  - [ ] Usage section with a runnable example
  - [ ] Terminal demo made with **vhs** (charmbracelet) — `termtosvg` is unmaintained
- [ ] Use **OpenAPI** for HTTP API documentation
- [ ] Build a docs site with **mkdocs** + **mkdocs-material** + **mkdocstrings**
- [ ] Write docstrings in a consistent style (Google or NumPy); enforce with
      ruff's `D` rules
- [ ] Add badges — but keep it to the few that carry signal:
  - [ ] CI pipeline status
  - [ ] Code coverage
  - [ ] PyPI version + supported Python versions
  - [ ] License
  - More at [shields.io](https://shields.io/). Resist the badge wall.

## License

- [ ] Add a `LICENSE` file
- [ ] Set `license` and `license-files` in `pyproject.toml` (PEP 639 SPDX expressions)
- [ ] Pick deliberately: **MIT**/**Apache-2.0** for permissive (Apache-2.0 adds an
      explicit patent grant), **AGPL-3.0** if you want copyleft over network use.
      [choosealicense.com](https://choosealicense.com/)

## Tests

- [ ] Use **pytest**
- [ ] Add unit tests
  - [ ] Use **faker** or **mimesis** for fake data
  - [ ] Use **hypothesis** for property-based testing
- [ ] Add integration / e2e tests
  - [ ] Use **testcontainers** for real databases and services
  - [ ] Use **schemathesis** for API contract testing (derives cases from OpenAPI)
  - [ ] Use **playwright** for UI testing
- [ ] Add smoke tests that run against a real deploy
- [ ] Measure coverage with **pytest-cov**; set `fail_under` so it can't silently rot
  - A minimum coverage gate fails CI locally and remotely; a service such as
    Codecov adds PR annotations and change comparisons. The service is optional
    and does not replace the gate or meaningful assertions
- [ ] Add benchmarks with **pytest-benchmark**
  - [ ] Use **pytest-memray** to catch memory regressions
- [ ] Consider **pytest-randomly** to surface order-dependent tests

## Linting & Formatting

- [ ] Use **ruff** for both — `ruff check` replaces Flake8/isort/pyupgrade/bandit-lite,
      and `ruff format` is a drop-in replacement for Black
- [ ] Configure it in `pyproject.toml`, not a separate file
- [ ] Turn on more than the defaults: at minimum `E`, `F`, `I`, `UP`, `B`, `SIM`, `RUF`
- [ ] Use `.editorconfig` so editors agree before the formatter runs
- [ ] Use language-specific linters for the rest of the repo:
  - [ ] **cspell** — spelling
  - [ ] **shellcheck** — shell scripts
  - [ ] **sqlfluff** — SQL
  - [ ] **yamllint** — YAML
  - [ ] **hadolint** — Dockerfiles
  - [ ] **actionlint** — GitHub Actions workflows
  - [ ] **dotenv-linter** — `.env` files
- [ ] **Optional:** check Markdown with **markdownlint-cli2**, and format prose
      and configuration with **Prettier** where useful
- [ ] Put applicable repository checks behind the same `check` command and run
      them in CI; adding a config file alone does not enforce a rule

## Type Checking

- [ ] Run a type checker in CI, not just in your editor
- [ ] **mypy** or **pyright** are the safe, mature picks
- [ ] **ty** (Astral) and **pyrefly** (Meta) are dramatically faster but still
      stabilizing — fine to trial alongside, not yet a sole gate
- [ ] Enable `strict` mode on new projects; on existing ones ratchet module by module
- [ ] Ship `py.typed` if you publish a library with inline annotations (PEP 561)

## Pre-commit Hooks

- [ ] Use **pre-commit** — catches what CI would catch, seconds instead of minutes
- [ ] Hook up `ruff check --fix` and `ruff format`
- [ ] Add the stock hygiene hooks: `trailing-whitespace`, `end-of-file-fixer`,
      `check-merge-conflict`, `check-added-large-files`
- [ ] Add `uv lock --check` so the lockfile can't drift from `pyproject.toml`
- [ ] Run `pre-commit autoupdate` periodically, or let Renovate do it
- [ ] Run the same hooks in CI (`pre-commit run --all-files`) so local skips don't slip through

## Logging

- [ ] Use stdlib **`logging`** for libraries — never configure handlers in library code,
      just `logging.getLogger(__name__)` and let the application decide
- [ ] Use **structlog** for services — structured JSON output is what log
      aggregators actually need
- [ ] **loguru** is a fine ergonomic choice for scripts and small apps
- [ ] Log at `INFO` by default; make the level configurable by environment variable
- [ ] Never log secrets, tokens, or PII — add a redaction processor
- [ ] Emit correlation/request IDs so lines can be stitched into traces

## Continuous Integration

- [ ] Use **GitHub Actions**
- [ ] Stages: lint → typecheck → test → build → publish
- [ ] Use `astral-sh/setup-uv` with caching enabled
- [ ] Run a **matrix** across every Python version you claim to support
- [ ] Run on at least Linux; add macOS/Windows if you claim to support them
- [ ] Set `permissions:` to least-privilege at the top of every workflow
- [ ] Pin third-party actions to a **commit SHA**, not a moving tag
- [ ] Add a `concurrency:` group to cancel superseded runs
- [ ] Add status badges to `README.md`

## Release & Publishing

- [ ] Use **PyPI Trusted Publishing (OIDC)** — no long-lived API token stored in
      GitHub secrets. This is the current recommended path and the single biggest
      change to Python releasing in recent years.
- [ ] Publish with `pypa/gh-action-pypi-publish`
- [ ] Enable **attestations** (PEP 740) so artifacts are verifiably tied to the
      workflow that built them
- [ ] Test the flow against **TestPyPI** first
- [ ] Follow **semantic versioning**; automate bumps with commitizen or
      release-please
  - Choose one release decision mechanism: conventional commits, or PR labels
    such as `major`, `minor`, `patch`, and `dont-release`
  - For labels, validate exactly one release label and document what each means;
    labels should drive automation rather than serve as a second version ledger
- [ ] Keep a `CHANGELOG.md` ([Keep a Changelog](https://keepachangelog.com/))
- [ ] Build reproducibly — set `SOURCE_DATE_EPOCH` if you need bit-identical artifacts
- [ ] Rehearse releases without publishing: build a wheel and sdist with
      `uv build --no-sources`, validate metadata with `twine check --strict`,
      inspect their contents, and install each into a clean environment
  - Test imports outside the checkout; for a CLI, also test its installed entry
    point with a harmless command such as `--help`
  - Use [`make release-check`](examples/Makefile) and the accompanying
    [check script](examples/scripts/check_dist.py) as a starting point
- [ ] Require successful checks for the exact commit being released, then publish
      the artifacts that were validated; protect release creation and configure
      the publishing environment to match your review policy
- [ ] **Optional for downloadable binaries:** publish checksums and signatures,
      and document how users verify them

The [publishing example](examples/.github/workflows/publish.yml) runs checks on
the release commit before building and validating the uploaded distributions.
Its PyPI environment and Trusted Publisher still require one-time setup.

## Supply Chain & Security

- [ ] Add `SECURITY.md` describing how to report a vulnerability
- [ ] Enable **Dependabot** or **Renovate** for dependency updates
  - Cover both Python dependencies and GitHub Actions; for uv projects use
    Dependabot's `uv` ecosystem so it updates `uv.lock`
  - Start with weekly updates, a bounded number of open PRs, and grouped
    non-breaking updates; keep major upgrades separate for deliberate review
  - Keep CI and release checks enabled on update PRs; grouping is not a reason
    to bypass tests or automatically merge breaking changes
  - See the [example Dependabot configuration](examples/.github/dependabot.yml)
    and [uv integration guide](https://docs.astral.sh/uv/guides/integration/dependabot/)
- [ ] Run **pip-audit** (or `uv pip audit`) in CI against known CVEs
- [ ] Enable GitHub **secret scanning** and **push protection**
- [ ] Run **gitleaks** or **trufflehog** as a pre-commit hook
- [ ] Enable **CodeQL** scanning for the repo
- [ ] Generate an **SBOM** (CycloneDX) if you ship to customers who ask for one
- [ ] Review transitive dependency count before adding anything — the cheapest
      supply-chain control is fewer dependencies

## Contribution

- [ ] Add `CONTRIBUTING.md` — how to set up, run tests, and submit a PR
- [ ] Add a "Contributing" section to `README.md` that links to it
- [ ] Add `CODE_OF_CONDUCT.md` ([Contributor Covenant](https://www.contributor-covenant.org/))
- [ ] Add issue and PR templates under `.github/`
- [ ] **Optional for growing projects:** automatically label PRs by changed paths
      (`documentation`, `ci`, `python`) with **actions/labeler**
  - Create the labels first and keep path rules aligned with the project layout
  - See [label rules](examples/optional/labeler.yml) and the
    [workflow](examples/optional/pr-labels.yml); install these only if useful
- [ ] Make setup a single command: `uv sync && pre-commit install`

## Agent-Readable Docs

- [ ] Add **`AGENTS.md`** (or `CLAUDE.md`) — build/test commands, conventions, and
      the non-obvious constraints a coding agent can't infer from the source
- [ ] Keep it short and factual; it is read on every session, so cost is real
- [ ] Document the commands that actually matter: how to run tests, how to run
      one test, how to lint, how to start the app
- [ ] Record decisions an agent would otherwise re-litigate (why this library,
      why this pattern is banned)

---

## Starter Files

The [`examples/`](./examples) directory has working starting points:

| File | Purpose |
|---|---|
| [`pyproject.toml`](./examples/pyproject.toml) | PEP 621 metadata, dependency groups, ruff/mypy/pytest config |
| [`.pre-commit-config.yaml`](./examples/.pre-commit-config.yaml) | ruff, hygiene hooks, lockfile check, secret scanning |
| [`.editorconfig`](./examples/.editorconfig) | Editor defaults |
| [`.github/workflows/ci.yml`](./examples/.github/workflows/ci.yml) | Lint, typecheck, matrix test |
| [`.github/workflows/publish.yml`](./examples/.github/workflows/publish.yml) | Trusted Publishing release to PyPI |
| [`Makefile`](./examples/Makefile) | Shared setup, checks, tests, build, and release rehearsal |
| [`scripts/check_dist.py`](./examples/scripts/check_dist.py) | Build, inspect, validate, and smoke-test wheel and sdist |
| [`.github/dependabot.yml`](./examples/.github/dependabot.yml) | Weekly uv and GitHub Actions updates |
| [`.github/pull_request_template.md`](./examples/.github/pull_request_template.md) | Concise change and validation prompts |
| [`optional/`](./examples/optional/) | Opt-in PR path labeling |

These are templates for a target project, not this documentation repository's
own CI. Replace package names and metadata, provide source code, tests, README,
and LICENSE, and commit `uv.lock` before enabling the workflows. The Makefile
and workflows assume the files live at the target repository root. The release
script's default import is `my_project`; customize it for your package. Review
the supported Python matrix and action/tool pins as part of adoption.

## Quick Start

```bash
uv init --lib my-project && cd my-project
uv add --dev pytest pytest-cov ruff mypy pre-commit
pre-commit install
uv run pytest
```

## Further Reading

- [pydevtools — Set up a complete Python project](https://pydevtools.com/handbook/tutorial/set-up-a-complete-python-project/)
- [pydevtools — Modern Python project setup for AI assistants](https://pydevtools.com/handbook/explanation/modern-python-project-setup-guide-for-ai-assistants/)
- [Python Packaging User Guide](https://packaging.python.org/)
- [PyPI Trusted Publishers](https://docs.pypi.org/trusted-publishers/)
- [uv documentation](https://docs.astral.sh/uv/)
- [Ruff documentation](https://docs.astral.sh/ruff/)
