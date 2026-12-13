# Python Project Checklist (2026)

> Steps to check when starting a Python project — explained for people who are
> doing this for the first time.

## How to Use This Checklist

You do **not** need everything here. A 50-line personal script needs almost none
of it; a library that thousands of people install needs most of it. Treat the
list as a menu:

- **Baseline (do these for almost any project):** version control, a declared
  Python version, dependency management, a useful README, tests, formatting, and
  continuous integration (CI) if anyone else will work on the code.
- **Recommended (worth it once the project is more than a toy):** type checking,
  pre-commit hooks, standard development commands, automatic dependency updates,
  and contribution instructions.
- **Situational (only when you need them):** publishing to PyPI and release
  automation for packages others will install; structured logging and deployment
  checks for web services; pull-request automation for busy repositories.

Each section below starts with a short **"What is this?"** explanation, then the
checklist items, then links to learn more. If a word is unfamiliar, check the
[glossary](#glossary) at the bottom.

This is a refresh of
[codingjerk/python-project-checklist](https://github.com/codingjerk/python-project-checklist),
whose category structure still holds up but whose tool picks predate the uv era
(last commit January 2024).

### Never set up a Python project before? Start here

If you want the shortest path to a solid project, do these in order and skip the
rest until you need it:

1. Install [git](https://git-scm.com/downloads) and [uv](https://docs.astral.sh/uv/getting-started/installation/).
2. Follow the [Quick Start](#quick-start) at the bottom of this page.
3. Read [Version Control](#version-control), [Dependency Management](#dependency-management),
   [Tests](#tests), and [Linting & Formatting](#linting--formatting).
4. Push to GitHub and add [Continuous Integration](#continuous-integration).

### New to GitHub? The usual workflow

GitHub hosts git repositories online. You work on a copy on your computer, then
send changes back through a **pull request (PR)**, which others can review
before it's merged. Here's the loop you'll repeat, using this repo as the example.
(First time? [Install git](https://git-scm.com/downloads), then
[set your name and email](https://docs.github.com/en/get-started/git-basics/setting-your-username-in-git)
and [connect to GitHub with SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)
or the [GitHub CLI](https://cli.github.com/) — run `gh auth login`.)

```bash
# 1. Clone: download the repository to your computer (once)
#    No write access? Click "Fork" on GitHub first and clone your fork instead.
git clone https://github.com/piranhap/python-project-checklist.git
cd python-project-checklist

# 2. Update: get the latest changes before starting anything new
git switch main
git pull

# 3. Branch: make a separate line of work, so main stays clean
git switch -c docs/clarify-logging-section

# 4. Edit files, then review what you changed
git status          # which files changed
git diff            # the exact lines that changed

# 5. Commit: save a snapshot with a clear message
git add README.md
git commit -m "docs: clarify the logging section"

# 6. Push: upload your branch to GitHub
git push -u origin docs/clarify-logging-section

# 7. Open a pull request (or click the "Compare & pull request" button on GitHub)
gh pr create --fill
```

Then:

- **Review:** others comment on the PR and CI runs the checks. To fix
  something, edit, `git commit`, and `git push` again — the PR updates
  automatically.
- **Merge:** once approved and green, click **Merge** on GitHub.
- **Clean up:** `git switch main && git pull`, then delete the old branch with
  `git branch -d docs/clarify-logging-section`. Start the next change at step 2.

Learn more: [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)
(this exact workflow, explained), [Contributing to a project with forks](https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-a-project),
and the interactive [Learn Git Branching](https://learngitbranching.js.org/) game.

Want to contribute to *this* checklist? [CONTRIBUTING.md](CONTRIBUTING.md) has
the fork-based version of this workflow, step by step.

> **Just want to *use* the checklist for your own project?** You don't need to
> clone this repo at all — follow the [Quick Start](#quick-start) to create a new
> project, then copy the files you want from [`examples/`](./examples) (see
> [Starter Files](#starter-files)).

### The full checklist

- [ ] Use [version control](#version-control)
- [ ] Set up [project layout & Python version](#project-layout--python-version)
- [ ] Set up [dependency management](#dependency-management)
- [ ] Standardize [development commands & tools](#development-commands--tools)
- [ ] Add [documentation](#documentation)
- [ ] Add a [license](#license)
- [ ] Add [tests](#tests)
- [ ] Add [linting & formatting](#linting--formatting)
- [ ] Add [type checking](#type-checking)
- [ ] Set up [pre-commit hooks](#pre-commit-hooks)
- [ ] Check [logging](#logging)
- [ ] Set up [continuous integration](#continuous-integration)
- [ ] Set up [release & publishing](#release--publishing)
- [ ] Harden [supply chain & security](#supply-chain--security)
- [ ] Make [contribution](#contribution) easier
- [ ] Add [agent-readable docs](#agent-readable-docs)

---

## Version Control

**What is this?** Version control records every change you make to your code, so
you can see what changed, when, and why — and undo mistakes. **git** is the
version control tool almost everyone uses; **GitHub** (or GitLab, Codeberg, …) is
a website that hosts your git repository so others can see it and collaborate.

- [ ] **Use git.** Run `git init` in your project folder (or let `uv init` do it
      for you), then commit early and often.
  - New to git? Read the free [Pro Git book, chapters 1–2](https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control)
    or GitHub's [Git guide for beginners](https://docs.github.com/en/get-started/getting-started-with-git).
- [ ] **Add a `.gitignore` file.** It tells git which files *not* to track —
      things like virtual environments (`.venv/`), caches (`__pycache__/`), and
      secrets (`.env`). Committing these by accident bloats your repo or leaks
      passwords.
  - `uv init` writes a basic one for you.
  - For a more complete list, copy GitHub's
    [Python.gitignore template](https://github.com/github/gitignore/blob/main/Python.gitignore)
    or generate one at [gitignore.io](https://www.toptal.com/developers/gitignore).
- [ ] **Write clear commit messages.** A popular convention is
      [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/),
      where messages start with a type such as `feat:`, `fix:`, or `docs:`
      (for example `fix: handle empty input file`). This makes history easy to
      scan and lets tools generate changelogs automatically.
  - [ ] Optionally use [commitizen](https://commitizen-tools.github.io/commitizen/)
        to prompt for and check that format.
- [ ] **Add a `CODEOWNERS` file** if more than one person reviews code. It
      automatically requests a review from the right people when certain files
      change. See [About code owners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners).
- [ ] **Protect the default branch** (usually `main`) so nobody can push
      directly to it; changes must go through a pull request whose checks pass.
      See [About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
      or the newer [rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets).

## Project Layout & Python Version

**What is this?** "Layout" is how you arrange folders and files. A consistent
layout means tools (and other people) know where to find your code and tests.
You also need to decide which Python versions your project works with.

- [ ] **Use the `src/` layout** — put your package inside a `src/` folder (see
      the tree below). Without it, Python may import the code sitting in your
      working folder instead of the version you actually installed, so tests can
      pass on your machine while the installed package is broken.
      [Read the src vs. flat layout explanation](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/).
  - `uv init --lib my-project` creates this layout for you.
- [ ] **Add a `.python-version` file** containing a version like `3.13`. uv reads
      it automatically and will even download that Python for you. Create it with
      `uv python pin 3.13`. See [uv: Python versions](https://docs.astral.sh/uv/concepts/python-versions/).
- [ ] **Target Python 3.12 or newer** for new projects. Each Python version gets
      about five years of support; 3.10 reaches end-of-life in October 2026.
      Check current dates on the [Python release status page](https://devguide.python.org/versions/).
- [ ] **Declare `requires-python` in `pyproject.toml`** (for example
      `requires-python = ">=3.12"`). This stops installers from putting your
      package on a Python version it does not support.
      See [Writing your pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/).
- [ ] **Decide your support window up front** — typically the last 3–4 Python
      releases — and test every one of them in CI (see
      [Continuous Integration](#continuous-integration)).

```
my-project/
├── src/my_project/       # your actual code lives here
│   ├── __init__.py       # marks the folder as a Python package
│   └── py.typed          # only if this is a library shipping type hints
├── tests/                # your tests live here
├── pyproject.toml        # project name, dependencies, and tool settings
├── uv.lock               # exact versions of every dependency (generated)
└── .python-version       # which Python to use while developing
```

## Dependency Management

**What is this?** *Dependencies* are other people's packages your code uses
(like `requests` or `pandas`). Dependency management means: installing them,
keeping each project's packages separate from every other project (a
*virtual environment*), and recording exact versions so the project works the
same on every machine.

- [ ] **Use [uv](https://docs.astral.sh/uv/).** It is one fast tool that
      installs Python itself, creates the virtual environment, installs packages,
      and records exact versions. The commands you will use daily:
  - `uv init` — start a new project
  - `uv add requests` — add a dependency (updates `pyproject.toml` and `uv.lock`)
  - `uv add --dev pytest` — add a tool you only need while developing
  - `uv sync` — install everything the project needs (e.g. after cloning)
  - `uv run python main.py` / `uv run pytest` — run a command inside the project's environment
  - Walkthrough: [uv: Working on projects](https://docs.astral.sh/uv/guides/projects/).
    Unsure what a virtual environment is? Read
    [the official Python tutorial on venvs](https://docs.python.org/3/tutorial/venv.html).
- [ ] **Commit `uv.lock`.** The lockfile records the exact version of every
      package (including the dependencies of your dependencies) so everyone gets
      the same install.
  - For **applications**, this is what makes deploys reproducible.
  - For **libraries**, commit it too, but keep the version ranges in
    `pyproject.toml` loose (e.g. `requests>=2.31`, not `requests==2.32.3`) so
    your users can install your library alongside their other packages.
  - See [uv: The lockfile](https://docs.astral.sh/uv/concepts/projects/layout/#the-lockfile).
- [ ] **Put dev-only tools in `[dependency-groups]`** (defined by
      [PEP 735](https://peps.python.org/pep-0735/)). Testing and linting tools
      shouldn't be installed for people who just use your package. This is the
      standard, tool-agnostic way to declare them — unlike Poetry's own
      format. `uv add --dev` writes here automatically.
      See [uv: Dependency groups](https://docs.astral.sh/uv/concepts/projects/dependencies/#dependency-groups).
- [ ] **Describe your project in the `[project]` table** of `pyproject.toml`
      (name, version, description, dependencies). This format is standardized by
      [PEP 621](https://peps.python.org/pep-0621/) and understood by every
      modern tool.
- [ ] **Pick a build backend** — the tool that turns your source into an
      installable package. [hatchling](https://hatch.pypa.io/latest/) is a good
      default; [`uv_build`](https://docs.astral.sh/uv/concepts/build-backend/)
      is a faster, simpler alternative for pure-Python projects. You only need
      to choose once; it goes in the `[build-system]` table.

*Poetry and PDM still work fine. uv is the current default because it replaces
several older tools (pyenv, pip, pip-tools, virtualenv, pipx) with one fast
program.*

## Development Commands & Tools

**What is this?** Every project has routine tasks: install, run checks, run
tests, build. If each contributor runs them differently, things break in
confusing ways. Give everyone (including CI) one short, documented command for
each task.

**Recommended** once more than one person works on the project.

- [ ] **Provide standard commands** — `setup`, `check`, `test`, and, for
      packages, `build` and `release-check` — using a task runner such as
      [Make](https://makefiletutorial.com/), [just](https://just.systems/man/en/),
      or a Python one like [poethepoet](https://poethepoet.natn.io/).
      Then `make test` means the same thing for everyone.
- [ ] **Have CI call the same commands** contributors run locally. If CI runs
      `make check` and you run `make check`, "it passed on my machine" becomes
      meaningful.
- [ ] **Make `check` read-only:** it should *report* formatting problems, not
      silently rewrite files (e.g. `ruff format --check` instead of `ruff format`).
  - Keep commands that auto-fix files in a separate command (the example uses
    `hooks`). In CI, those fixes should cause a failure so contributors commit
    the fixed files themselves.
- [ ] **Explain prerequisites** (e.g. "install uv and make") in the README and
      make `make help` list the available commands.
- [ ] **Use `uv sync --locked` in CI.** The `--locked` flag makes uv fail if
      `pyproject.toml` and `uv.lock` disagree, instead of quietly updating the
      lockfile — so you notice when someone forgot to commit it.
- [ ] **Optional:** use [mise](https://mise.jdx.dev/) to pin versions of tools
      that aren't Python packages, such as actionlint, shellcheck, or Markdown
      linters.
  - Keep Python dependencies in `pyproject.toml` / `uv.lock`. Each tool should
    have exactly one place that pins its version — document which.
  - Prefer explicit versions over `latest`, and review tool updates through
    pull requests.

The [example Makefile](examples/Makefile) provides this common interface. Make
comes preinstalled on macOS (with Xcode Command Line Tools) and most Linux
distributions; on Windows, use [WSL](https://learn.microsoft.com/en-us/windows/wsl/install)
or translate the commands to a task runner your team uses.

## Documentation

**What is this?** Documentation tells people what your project does, how to
install it, and how to use it. The README is the front page of your repository —
for many people it is the *only* thing they will read.

- [ ] **Add a `README.md`** with these parts
      ([Make a README](https://www.makeareadme.com/) has a good template):
  - [ ] **Intro** — what it is and who it's for, in two sentences
  - [ ] **Installation / deploy** — the exact commands to get it running
  - [ ] **Usage** — a small example someone can copy, paste, and run
  - [ ] **Optional:** a terminal recording made with
        [vhs](https://github.com/charmbracelet/vhs), which turns a small script
        into a GIF. (The older `termtosvg` is unmaintained.)
- [ ] **For web APIs, publish an [OpenAPI](https://learn.openapis.org/) description.**
      It's a machine-readable description of your endpoints that tools can turn
      into interactive docs and client code. Frameworks like
      [FastAPI](https://fastapi.tiangolo.com/features/) generate it for you.
- [ ] **Build a docs site** when the README gets too long, using
      [MkDocs](https://www.mkdocs.org/) with the
      [Material theme](https://squidfunk.github.io/mkdocs-material/getting-started/)
      and [mkdocstrings](https://mkdocstrings.github.io/) (which builds API
      reference pages from your docstrings). Host it free on
      [GitHub Pages](https://squidfunk.github.io/mkdocs-material/publishing-your-site/)
      or [Read the Docs](https://docs.readthedocs.io/en/stable/tutorial/).
- [ ] **Write docstrings in one consistent style** — the triple-quoted
      explanation at the top of a function. Pick
      [Google style](https://google.github.io/styleguide/pyguide.html#38-comments-and-docstrings)
      (simpler) or [NumPy style](https://numpydoc.readthedocs.io/en/latest/format.html)
      (common in science). Ruff's
      [`D` (pydocstyle) rules](https://docs.astral.sh/ruff/rules/#pydocstyle-d)
      can check them.
- [ ] **Add a few badges** — the small status images at the top of a README.
      Keep to the ones that actually tell readers something:
  - [ ] CI status ([GitHub's guide](https://docs.github.com/en/actions/monitoring-and-troubleshooting-workflows/monitoring-workflows/adding-a-workflow-status-badge))
  - [ ] Code coverage
  - [ ] PyPI version + supported Python versions
  - [ ] License
  - Make more at [shields.io](https://shields.io/). Resist the badge wall.

## License

**What is this?** Without a license, nobody is legally allowed to use, copy, or
modify your code — even if it's public on GitHub. A license file tells people
what they may do with it.

- [ ] **Add a `LICENSE` file** at the repository root. GitHub can
      [add one for you](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/adding-a-license-to-a-repository).
- [ ] **Declare it in `pyproject.toml`** with `license = "MIT"` (an
      [SPDX identifier](https://spdx.org/licenses/)) and
      `license-files = ["LICENSE"]`. This format comes from
      [PEP 639](https://peps.python.org/pep-0639/); see the
      [packaging guide's license section](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license).
- [ ] **Pick deliberately.** Not sure? [choosealicense.com](https://choosealicense.com/)
      explains the options in plain English. Common choices:
  - **MIT** — short and permissive: do anything, just keep the copyright notice.
  - **Apache-2.0** — permissive like MIT, plus an explicit patent grant;
    popular with companies.
  - **AGPL-3.0** — "copyleft": anyone who modifies it and offers it over a
    network must share their changes too.

## Tests

**What is this?** Tests are small programs that run your code and check it
behaves correctly. They let you change code confidently: if you break
something, a test fails and tells you before your users do.

- [ ] **Use [pytest](https://docs.pytest.org/en/stable/getting-started.html)**,
      the standard Python test framework. A test is just a function whose name
      starts with `test_` and uses `assert`:

  ```python
  # tests/test_math.py
  from my_project import add

  def test_add():
      assert add(2, 3) == 5
  ```

  Run them with `uv run pytest`. The
  [Real Python pytest tutorial](https://realpython.com/pytest-python-testing/)
  is a friendly introduction.
- [ ] **Add unit tests** — tests for one small piece (a function or class) at a time.
  - [ ] Generate realistic fake data (names, emails, addresses) with
        [Faker](https://faker.readthedocs.io/) or [Mimesis](https://mimesis.name/).
  - [ ] Try [Hypothesis](https://hypothesis.readthedocs.io/) for
        *property-based testing*: instead of writing example inputs yourself,
        you describe what's always true, and it generates hundreds of inputs —
        including edge cases you'd never think of.
- [ ] **Add integration / end-to-end tests** — tests that check pieces working
      together.
  - [ ] Use [testcontainers](https://testcontainers-python.readthedocs.io/) to
        start a real database (Postgres, Redis, …) in Docker just for the test.
  - [ ] Use [Schemathesis](https://schemathesis.readthedocs.io/) to test an HTTP
        API automatically from its OpenAPI description.
  - [ ] Use [Playwright](https://playwright.dev/python/) to test a website by
        driving a real browser.
- [ ] **Add smoke tests** for deployed services — a few quick checks run against
      the real deployment (e.g. "does the home page load?") right after release.
- [ ] **Measure coverage** with [pytest-cov](https://pytest-cov.readthedocs.io/).
      Coverage shows which lines your tests run at all. Set `fail_under` (e.g.
      `fail_under = 80`) so the test run fails if coverage drops — otherwise it
      slowly decays without anyone noticing.
  - A coverage service such as [Codecov](https://about.codecov.io/) adds nice
    comments on pull requests, but it is optional. It doesn't replace the
    `fail_under` gate, and high coverage doesn't replace good assertions.
- [ ] **Optional:** measure speed with
      [pytest-benchmark](https://pytest-benchmark.readthedocs.io/)
  - [ ] and memory with [pytest-memray](https://pytest-memray.readthedocs.io/)
        to catch memory regressions.
- [ ] **Optional:** add [pytest-randomly](https://github.com/pytest-dev/pytest-randomly),
      which runs tests in random order to expose tests that only pass because
      another test ran first.

## Linting & Formatting

**What is this?** A **formatter** rewrites your code into one consistent style
(spacing, quotes, line breaks), so nobody argues about style in code review. A
**linter** reads your code and warns about likely bugs and bad patterns — an
unused import, a variable that might be undefined, a confusing comparison.

- [ ] **Use [Ruff](https://docs.astral.sh/ruff/) for both.** It's extremely fast
      and replaces many older tools at once.
  - `uv run ruff check .` — the [linter](https://docs.astral.sh/ruff/linter/);
    replaces Flake8, isort, pyupgrade, and parts of Bandit. Add `--fix` to
    auto-fix what it can.
  - `uv run ruff format .` — the [formatter](https://docs.astral.sh/ruff/formatter/);
    a drop-in replacement for Black.
  - Install the [editor extension](https://docs.astral.sh/ruff/editors/) so you
    see problems as you type.
- [ ] **Configure it in `pyproject.toml`** under `[tool.ruff]`, so all your
      settings live in one file. See [Configuring Ruff](https://docs.astral.sh/ruff/configuration/).
- [ ] **Turn on more than the default rules.** The defaults are deliberately
      minimal. A good starting set is `E`, `F`, `I`, `UP`, `B`, `SIM`, and `RUF`
      (style errors, real bugs, import sorting, modern syntax, common pitfalls,
      simplifications, and Ruff's own checks). Look any code up in the
      [rules reference](https://docs.astral.sh/ruff/rules/).
- [ ] **Add an [`.editorconfig`](https://editorconfig.org/)** file so every
      editor uses the same basics (indentation, line endings, final newline)
      before the formatter even runs.
- [ ] **Lint the non-Python files too**, if your repo has them:
  - [ ] [cspell](https://cspell.org/) — spelling in code and docs
  - [ ] [ShellCheck](https://www.shellcheck.net/) — shell scripts
  - [ ] [SQLFluff](https://docs.sqlfluff.com/) — SQL
  - [ ] [yamllint](https://yamllint.readthedocs.io/) — YAML
  - [ ] [Hadolint](https://github.com/hadolint/hadolint) — Dockerfiles
  - [ ] [actionlint](https://github.com/rhysd/actionlint) — GitHub Actions workflows
  - [ ] [dotenv-linter](https://dotenv-linter.github.io/) — `.env` files
- [ ] **Optional:** check Markdown with
      [markdownlint-cli2](https://github.com/DavidAnson/markdownlint-cli2), and
      format prose and config files with [Prettier](https://prettier.io/).
- [ ] **Actually run them.** Put every linter you adopt behind the same `check`
      command and run it in CI. Adding a config file alone enforces nothing.

## Type Checking

**What is this?** Python lets you add *type hints* — notes like
`def greet(name: str) -> str:` saying what kind of value goes in and comes out.
Python itself ignores them at runtime, but a **type checker** reads them and
catches mistakes (like passing `None` where a string is required) before you run
the code. New to type hints? Start with the
[mypy cheat sheet](https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html)
or [Real Python's guide](https://realpython.com/python-type-checking/).

- [ ] **Run a type checker in CI**, not just in your editor, so mistakes can't be
      merged.
- [ ] **Pick a mature checker:** [mypy](https://mypy.readthedocs.io/en/stable/getting_started.html)
      (the original) or [Pyright](https://microsoft.github.io/pyright/) (powers
      VS Code's Pylance). Both are safe choices.
- [ ] **Optionally trial the new fast ones:** [ty](https://docs.astral.sh/ty/)
      (from the makers of Ruff and uv) and [Pyrefly](https://pyrefly.org/)
      (from Meta) are dramatically faster but still stabilizing — fine to run
      alongside, not yet as your only check.
- [ ] **Use `strict` mode on new projects** — it's easy when you start that way.
      On an existing project, turn it on one module at a time; see mypy's
      [guide for existing codebases](https://mypy.readthedocs.io/en/stable/existing_code.html).
- [ ] **Ship a `py.typed` file** if you publish a library with type hints. It's
      an empty marker file that tells other people's type checkers to use your
      hints ([PEP 561](https://peps.python.org/pep-0561/);
      [typing docs](https://typing.python.org/en/latest/spec/distributing.html)).

## Pre-commit Hooks

**What is this?** A *git hook* is a script git runs automatically at certain
moments. A **pre-commit hook** runs right before each commit — so formatting and
lint problems are caught in seconds on your machine instead of minutes later in
CI. The [pre-commit](https://pre-commit.com/) tool makes these hooks easy to
share with your whole team through one config file.

- [ ] **Use [pre-commit](https://pre-commit.com/#quick-start).** Add a
      `.pre-commit-config.yaml`, then run `uv run pre-commit install` once per
      clone. From then on, hooks run on every `git commit`.
- [ ] **Hook up Ruff** — `ruff check --fix` and `ruff format` — via
      [ruff-pre-commit](https://github.com/astral-sh/ruff-pre-commit).
- [ ] **Add the stock hygiene hooks** from
      [pre-commit-hooks](https://github.com/pre-commit/pre-commit-hooks):
  - `trailing-whitespace` — removes stray spaces at line ends
  - `end-of-file-fixer` — makes every file end with a newline
  - `check-merge-conflict` — blocks commits containing `<<<<<<<` markers
  - `check-added-large-files` — stops you committing a huge file by accident
- [ ] **Add `uv lock --check`** so you can't commit a `pyproject.toml` change
      without updating `uv.lock` to match (see
      [uv's pre-commit integration](https://docs.astral.sh/uv/guides/integration/pre-commit/)).
- [ ] **Keep hooks up to date** with `uv run pre-commit autoupdate`, or let
      Renovate / [pre-commit.ci](https://pre-commit.ci/) do it.
- [ ] **Run the same hooks in CI** (`pre-commit run --all-files`). Anyone can
      skip local hooks with `git commit --no-verify`, so CI is the real safety net.

## Logging

**What is this?** Logging means having your program write messages about what
it's doing ("connected to database", "request failed: timeout") so you can
understand problems after the fact. It's like `print()`, but with severity
levels, timestamps, and control over where messages go. The official
[Logging HOWTO](https://docs.python.org/3/howto/logging.html) is a good start.

- [ ] **In libraries, use the standard [`logging`](https://docs.python.org/3/library/logging.html)
      module only.** Create a logger with `logger = logging.getLogger(__name__)`
      and never configure handlers or levels — that's the application's choice,
      not yours. See [Configuring logging for a library](https://docs.python.org/3/howto/logging.html#configuring-logging-for-a-library).
- [ ] **In web services, use [structlog](https://www.structlog.org/)** to write
      *structured* logs (JSON with named fields). Log search tools like Datadog,
      Grafana Loki, or CloudWatch can filter these easily; plain text lines are
      much harder to search.
- [ ] **For scripts and small apps, [Loguru](https://loguru.readthedocs.io/)**
      is a fine, easy-to-use choice.
- [ ] **Log at `INFO` by default** and let people change the level with an
      environment variable (e.g. `LOG_LEVEL=DEBUG`) so you can get more detail
      without changing code.
- [ ] **Never log secrets, tokens, or personal data (PII).** Logs are often
      stored for a long time and seen by many people. Add a step that removes
      sensitive fields before they are written.
- [ ] **Include a request or correlation ID** in every log line of a service, so
      you can find all the lines belonging to one request.

## Continuous Integration

**What is this?** Continuous Integration (CI) is a service that automatically
runs your checks (lint, type check, tests) on every push and pull request, on a
fresh machine. It catches problems you forgot to check locally and proves the
code works somewhere other than your laptop.

- [ ] **Use [GitHub Actions](https://docs.github.com/en/actions/get-started/quickstart)**
      if your code is on GitHub — it's free for public repositories. You
      describe the steps in a YAML file under `.github/workflows/`. GitHub's
      [Building and testing Python](https://docs.github.com/en/actions/use-cases-and-examples/building-and-testing/building-and-testing-python)
      guide walks through a full example; this repo's
      [ci.yml](examples/.github/workflows/ci.yml) is ready to copy.
- [ ] **Order the stages:** lint → type check → test → build → publish. Cheap,
      fast checks go first so you get feedback quickly.
- [ ] **Install uv with [`astral-sh/setup-uv`](https://github.com/astral-sh/setup-uv)**
      and turn on its caching so runs stay fast. See
      [uv in GitHub Actions](https://docs.astral.sh/uv/guides/integration/github/).
- [ ] **Use a [matrix](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/run-job-variations)**
      to run tests on every Python version you claim to support. If you say
      "3.12+", test 3.12, 3.13, and 3.14.
- [ ] **Run on Linux at least**; add macOS and Windows only if you claim to
      support them.
- [ ] **Limit permissions.** Add a `permissions:` block (e.g.
      `contents: read`) at the top of every workflow, so a compromised step
      can't do much damage. See
      [Controlling GITHUB_TOKEN permissions](https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/controlling-permissions-for-github_token).
- [ ] **Pin third-party actions to a full commit SHA** (e.g.
      `uses: actions/checkout@<40-char-sha>`) instead of a tag like `@v4`. Tags
      can be moved to point at malicious code; a SHA can't. GitHub's
      [security hardening guide](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions#using-third-party-actions)
      explains why. Dependabot can keep SHAs up to date for you.
- [ ] **Add a [`concurrency:`](https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/control-the-concurrency-of-workflows-and-jobs)
      group** so pushing again cancels the now-outdated run instead of wasting
      minutes on it.
- [ ] **Add a status badge** to `README.md` (see [Documentation](#documentation)).

## Release & Publishing

**What is this?** Publishing means uploading your package to
[PyPI](https://pypi.org/) (the Python Package Index) so anyone can
`pip install` or `uv add` it. Only needed if you're making something others
will install. The [Packaging Python Projects tutorial](https://packaging.python.org/en/latest/tutorials/packaging-projects/)
covers the basics end to end.

- [ ] **Use [PyPI Trusted Publishing](https://docs.pypi.org/trusted-publishers/).**
      Instead of storing a long-lived PyPI password/token in GitHub (which can
      leak), you tell PyPI "trust releases that come from *this* GitHub
      workflow." GitHub proves its identity with a short-lived token (via OIDC)
      on each run. This is the recommended way and the biggest improvement to
      Python releasing in recent years.
      [Step-by-step guide](https://packaging.python.org/en/latest/guides/publishing-package-distribution-releases-using-github-actions-ci-cd-workflows/).
- [ ] **Publish with [`pypa/gh-action-pypi-publish`](https://github.com/pypa/gh-action-pypi-publish)**,
      the official GitHub Action for uploading to PyPI.
- [ ] **Keep [attestations](https://docs.pypi.org/attestations/) enabled**
      ([PEP 740](https://peps.python.org/pep-0740/)). They are signed proof that
      a file on PyPI was built by your workflow, so users can verify it wasn't
      tampered with. The action above creates them automatically with Trusted
      Publishing.
- [ ] **Practice on [TestPyPI](https://test.pypi.org/) first** — a separate
      sandbox copy of PyPI where mistakes don't matter.
      See [Using TestPyPI](https://packaging.python.org/en/latest/guides/using-testpypi/).
- [ ] **Use [semantic versioning](https://semver.org/)** — `MAJOR.MINOR.PATCH`:
      bump PATCH for bug fixes, MINOR for new features, MAJOR for breaking
      changes. Automate the bump with
      [commitizen](https://commitizen-tools.github.io/commitizen/) or
      [release-please](https://github.com/googleapis/release-please).
  - Choose **one** way to decide what kind of release a change is: either
    conventional commit messages (`feat:` → minor, `fix:` → patch), or PR labels
    such as `major`, `minor`, `patch`, and `dont-release`.
  - If you use labels, require exactly one per PR and document what each means.
    Labels should drive the automation, not become a second place to track versions.
- [ ] **Keep a `CHANGELOG.md`** — a human-readable list of what changed in each
      version. Follow [Keep a Changelog](https://keepachangelog.com/).
- [ ] **Build reproducibly** if you need identical files from identical source:
      set [`SOURCE_DATE_EPOCH`](https://reproducible-builds.org/docs/source-date-epoch/)
      so timestamps don't differ between builds.
- [ ] **Rehearse releases without publishing.** Before a real release:
  - Build the package files (a *wheel* and an *sdist*) with
    `uv build --no-sources` ([uv: Building and publishing](https://docs.astral.sh/uv/guides/package/)).
  - Validate the metadata with [`twine check --strict`](https://twine.readthedocs.io/en/stable/#twine-check).
  - Look inside the files to make sure nothing is missing or extra.
  - Install each into a clean environment and import it from *outside* your
    project folder; for a command-line tool, also run a harmless command like
    `--help`.
  - [`make release-check`](examples/Makefile) and the
    [check script](examples/scripts/check_dist.py) do all of this for you.
- [ ] **Only publish what you tested.** Require checks to pass on the exact commit
      being released, and upload the very files that were validated. Restrict who
      can create releases, and set up a
      [GitHub deployment environment](https://docs.github.com/en/actions/managing-workflow-runs-and-deployments/managing-deployments/managing-environments-for-deployment)
      (optionally requiring approval) for the publishing step.
- [ ] **Optional for downloadable binaries:** publish checksums and signatures
      and explain how users can verify them.

The [publishing example](examples/.github/workflows/publish.yml) runs checks on
the release commit before building and validating the uploaded files. You still
need to do a one-time setup: create the `pypi` environment in GitHub and
[add a Trusted Publisher on PyPI](https://docs.pypi.org/trusted-publishers/adding-a-publisher/)
(or a [pending publisher](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/)
for a brand-new project).

## Supply Chain & Security

**What is this?** Your project depends on other people's code, which depends on
yet more code — the *supply chain*. If any of it has a known vulnerability or
gets compromised, so do you. These steps help you notice problems quickly and
keep secrets out of your repository.

- [ ] **Add a `SECURITY.md`** explaining how to report a vulnerability privately
      (not in a public issue). See
      [Adding a security policy](https://docs.github.com/en/code-security/getting-started/adding-a-security-policy-to-your-repository).
- [ ] **Automate dependency updates** with
      [Dependabot](https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/about-dependabot-version-updates)
      (built into GitHub) or [Renovate](https://docs.renovatebot.com/). They
      open pull requests when new versions are released.
  - Cover both Python dependencies and GitHub Actions. For uv projects, use
    Dependabot's `uv` ecosystem so it updates `uv.lock`
    ([uv's Dependabot guide](https://docs.astral.sh/uv/guides/integration/dependabot/)).
  - Start with weekly updates, a limit on open PRs, and grouped minor/patch
    updates; keep major upgrades as separate PRs so you review them carefully.
  - Keep CI running on update PRs. Grouping is not a reason to skip tests or to
    auto-merge breaking changes.
  - Copy the [example Dependabot configuration](examples/.github/dependabot.yml).
- [ ] **Scan for known vulnerabilities (CVEs)** in CI with
      [pip-audit](https://github.com/pypa/pip-audit) (the example Makefile's
      `audit` target) or uv's built-in `uv audit`.
- [ ] **Turn on GitHub [secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning)
      and [push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection).**
      They detect passwords and API keys in your code — push protection blocks
      the push before the secret ever reaches GitHub.
- [ ] **Scan for secrets before committing** with
      [gitleaks](https://github.com/gitleaks/gitleaks) or
      [TruffleHog](https://github.com/trufflesecurity/trufflehog) as a pre-commit
      hook. Remember: once a secret is pushed, assume it's leaked and rotate it.
- [ ] **Enable [CodeQL code scanning](https://docs.github.com/en/code-security/code-scanning/enabling-code-scanning/configuring-default-setup-for-code-scanning)**
      — GitHub's free static analysis that finds security bugs like SQL injection.
      The "default setup" is a few clicks in repository settings.
- [ ] **Generate an SBOM** (Software Bill of Materials — a list of everything
      your software contains) in [CycloneDX](https://cyclonedx.org/) format with
      [cyclonedx-py](https://github.com/CycloneDX/cyclonedx-python), if customers
      ask for one.
- [ ] **Think before adding a dependency.** Check how many other packages it
      pulls in and whether it's maintained. The cheapest security measure is
      fewer dependencies.

## Contribution

**What is this?** If you want others to help with your project, make it easy for
them: explain how to set it up, what you expect, and how to submit changes.
GitHub's [guide to healthy contributions](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions)
covers all of these files.

- [ ] **Add `CONTRIBUTING.md`** — how to set up the project, run the tests, and
      submit a pull request. See
      [Setting guidelines for contributors](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/setting-guidelines-for-repository-contributors).
- [ ] **Add a "Contributing" section** to `README.md` that links to it.
- [ ] **Add `CODE_OF_CONDUCT.md`** describing expected behavior. Most projects
      adopt the [Contributor Covenant](https://www.contributor-covenant.org/).
- [ ] **Add issue and PR templates** under `.github/` so reports arrive with the
      information you need. See
      [About issue and PR templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/about-issue-and-pull-request-templates)
      and the [example PR template](examples/.github/pull_request_template.md).
- [ ] **Optional for growing projects:** label PRs automatically by which files
      changed (`documentation`, `ci`, `python`) with
      [actions/labeler](https://github.com/actions/labeler).
  - Create the labels in GitHub first, and keep the path rules in sync with
    your folder layout.
  - See the [label rules](examples/optional/labeler.yml) and the
    [workflow](examples/optional/pr-labels.yml); only install these if useful.
- [ ] **Make setup one command**, for example
      `uv sync && uv run pre-commit install` (or `make setup`).

## Agent-Readable Docs

**What is this?** AI coding assistants (Claude Code, Copilot, Codex, Cursor, …)
read a special file at the start of each session to learn how your project
works. A good one saves the agent from guessing — and saves you from correcting
the same mistakes repeatedly.

- [ ] **Add an [`AGENTS.md`](https://agents.md/)** (the cross-tool standard) or
      a [`CLAUDE.md`](https://code.claude.com/docs/en/memory) for Claude Code.
      Include build/test commands, conventions, and the non-obvious rules an
      agent can't figure out from the code alone.
- [ ] **Keep it short and factual.** It's read in full every session, so every
      line costs time and tokens.
- [ ] **List the commands that matter:** how to run all tests, how to run one
      test, how to lint, and how to start the app.
- [ ] **Record past decisions** an agent might otherwise undo — e.g. "we use
      httpx, not requests, because …" or "don't use pattern X because …".

---

## Starter Files

The [`examples/`](./examples) directory has working starting points you can copy
into your own project:

| File | Purpose |
|---|---|
| [`pyproject.toml`](./examples/pyproject.toml) | Project metadata, dependency groups, and Ruff/mypy/pytest settings |
| [`.pre-commit-config.yaml`](./examples/.pre-commit-config.yaml) | Ruff, hygiene hooks, lockfile check, secret scanning |
| [`.editorconfig`](./examples/.editorconfig) | Editor defaults (indentation, line endings) |
| [`.github/workflows/ci.yml`](./examples/.github/workflows/ci.yml) | CI: lint, type check, and tests across Python versions |
| [`.github/workflows/publish.yml`](./examples/.github/workflows/publish.yml) | Release to PyPI with Trusted Publishing |
| [`Makefile`](./examples/Makefile) | Shared setup, checks, tests, build, and release rehearsal commands |
| [`scripts/check_dist.py`](./examples/scripts/check_dist.py) | Build, inspect, validate, and smoke-test the wheel and sdist |
| [`.github/dependabot.yml`](./examples/.github/dependabot.yml) | Weekly uv and GitHub Actions updates |
| [`.github/pull_request_template.md`](./examples/.github/pull_request_template.md) | Short prompts for describing and validating a change |
| [`optional/`](./examples/optional/) | Opt-in automatic PR labeling by changed paths |

**Before using them:** these are templates for *your* project, not this
repository's own CI.

1. Copy the files to the root of your repository (keep the folder structure).
2. Replace `my-project` / `my_project`, the author, and the URLs with your own.
3. Make sure you have source code, tests, a `README.md`, and a `LICENSE`.
4. Run `uv lock` and commit `uv.lock` before turning on the workflows.
5. The release script imports `my_project` by default — change it to your
   package name (`make release-check PACKAGE_IMPORT=your_package`).
6. Review the Python version matrix and the pinned action/tool versions.

## Quick Start

Assuming you have [uv installed](https://docs.astral.sh/uv/getting-started/installation/):

```bash
# 1. Create a new library project with the src/ layout (also runs git init)
uv init --lib my-project && cd my-project

# 2. Add development tools (they go in [dependency-groups] in pyproject.toml)
uv add --dev pytest pytest-cov ruff mypy pre-commit

# 3. Turn on git hooks (after adding a .pre-commit-config.yaml — see examples/)
uv run pre-commit install

# 4. Run the tests, linter, formatter, and type checker
uv run pytest
uv run ruff check .
uv run ruff format .
uv run mypy src
```

Then make your first commit: `git add . && git commit -m "chore: initial project setup"`.

## Glossary

- **CI (Continuous Integration)** — a service that automatically runs checks on
  every change you push.
- **Dependency** — a package your code needs in order to run.
- **Lockfile (`uv.lock`)** — a generated file recording the exact version of
  every dependency, so installs are identical everywhere.
- **Linter** — a tool that warns about likely bugs and bad patterns.
- **Formatter** — a tool that rewrites code into one consistent style.
- **PEP** — *Python Enhancement Proposal*, the official documents that define
  Python standards (e.g. PEP 621 defines the `[project]` table). Browse them at
  [peps.python.org](https://peps.python.org/).
- **PyPI** — the [Python Package Index](https://pypi.org/), where `pip` and `uv`
  download packages from.
- **`pyproject.toml`** — the standard configuration file for a Python project:
  its name, dependencies, and tool settings.
- **Pull request (PR)** — a proposed change on GitHub that others can review
  before it's merged. See [About pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests).
- **Virtual environment (venv)** — an isolated folder of installed packages for
  one project, so projects don't interfere with each other.
- **Wheel / sdist** — the two file formats a Python package is distributed in:
  a *wheel* (`.whl`) is ready to install; an *sdist* (`.tar.gz`) is the source
  code from which a wheel can be built.

## Further Reading

- [Python Packaging User Guide](https://packaging.python.org/) — the official
  reference for packaging; start with its
  [Packaging Python Projects tutorial](https://packaging.python.org/en/latest/tutorials/packaging-projects/)
- [uv documentation](https://docs.astral.sh/uv/) and
  [Ruff documentation](https://docs.astral.sh/ruff/)
- [pydevtools — Set up a complete Python project](https://pydevtools.com/handbook/tutorial/set-up-a-complete-python-project/)
- [pydevtools — Modern Python project setup for AI assistants](https://pydevtools.com/handbook/explanation/modern-python-project-setup-guide-for-ai-assistants/)
- [PyPI Trusted Publishers](https://docs.pypi.org/trusted-publishers/)
- [Real Python](https://realpython.com/) — beginner-friendly tutorials on most
  topics on this page
- [Hypermodern Python](https://cjolowicz.github.io/posts/hypermodern-python-01-setup/)
  — a longer walkthrough of a fully tooled project (some tool picks are dated,
  but the reasoning holds up)

## Contributing to This Checklist

Found a typo, a broken link, or advice that's out of date? Contributions are
very welcome, including from first-timers. [CONTRIBUTING.md](CONTRIBUTING.md)
explains step by step how to suggest a change, even straight from your browser
without installing anything.

## License

[MIT](LICENSE). Copy, adapt, and reuse the checklist and starter files freely
in your own projects.
