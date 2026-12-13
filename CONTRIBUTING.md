# Contributing

Thanks for wanting to help! This guide assumes you have **never contributed to
a project on GitHub before**. If you have, skip to the
[style guide](#style-guide-for-checklist-entries).

This repository is mostly one Markdown file (`README.md`) plus some starter
config files in `examples/`. You don't need to know Python well, and you don't
need to install anything to fix a typo.

## Contents

- [What kinds of help are welcome?](#what-kinds-of-help-are-welcome)
- [Before you start: open an issue for big changes](#before-you-start-open-an-issue-for-big-changes)
- [Option A: small fixes in your browser (no git needed)](#option-a-small-fixes-in-your-browser-no-git-needed)
- [Option B: the full git workflow on your computer](#option-b-the-full-git-workflow-on-your-computer)
- [Style guide for checklist entries](#style-guide-for-checklist-entries)
- [Changing the files in `examples/`](#changing-the-files-in-examples)
- [Checking your change before you submit](#checking-your-change-before-you-submit)
- [Writing a good pull request](#writing-a-good-pull-request)
- [What happens after you open a pull request?](#what-happens-after-you-open-a-pull-request)
- [Words you'll see](#words-youll-see)

## What kinds of help are welcome?

All of these are useful, and the first few are great for a first contribution:

- **Typos and unclear sentences.** If something confused you, it probably
  confuses others too. That's worth fixing.
- **Broken or outdated links.** Docs sites move pages around all the time.
- **Outdated advice.** Python tooling changes fast. If a tool is deprecated, a
  command changed, or a version date passed, tell us.
- **Better explanations.** This checklist is meant to be readable by
  beginners. If you can explain something more simply, please do.
- **New checklist items or tools.** Very welcome, but please
  [open an issue first](#before-you-start-open-an-issue-for-big-changes) so we
  can agree it belongs here.

Not sure if your idea fits? Open an issue and ask. There are no silly questions.

## Before you start: open an issue for big changes

An **issue** is a discussion thread on GitHub: a bug report, a question, or a
suggestion. Open one from the **Issues** tab at the top of the repository page,
then **New issue**.

- **Small fixes** (typos, a broken link, a single sentence): skip the issue and
  go straight to a pull request.
- **Bigger changes** (a new section, replacing a recommended tool, reorganizing
  things): open an issue first and describe what you'd like to change and why.
  That way you don't spend an afternoon on something that won't be merged.

Guide: [Creating an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-an-issue).

## Option A: small fixes in your browser (no git needed)

For a typo or a broken link, you can do everything on the GitHub website:

1. Open the file you want to change on GitHub (for example `README.md`).
2. Click the **pencil icon** (✏️, "Edit this file") at the top right of the file.
3. GitHub will offer to **fork** the repository, which means making your own
   copy of it under your account. Accept. This is normal and safe: you can't
   break the original.
4. Make your change in the editor. Use the **Preview** tab to see how the
   Markdown will look.
5. Click **Commit changes…**, write a short description of what you changed
   (e.g. `docs: fix broken uv link`), and choose **Propose changes**.
6. On the next screen click **Create pull request**. Done! 🎉

Guide: [Editing files on GitHub](https://docs.github.com/en/repositories/working-with-files/managing-files/editing-files).

## Option B: the full git workflow on your computer

Use this for anything bigger than a quick fix, or when you want to check your
change locally.

### One-time setup

1. **Install git:** [git-scm.com/downloads](https://git-scm.com/downloads).
2. **Tell git who you are**, so your commits are labeled with your name:

   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "you@example.com"
   ```

   Tip: to keep your real email private, use the
   [GitHub-provided noreply address](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-email-preferences/setting-your-commit-email-address).
3. **Connect to GitHub.** The easiest way is the [GitHub CLI](https://cli.github.com/):
   install it, then run `gh auth login` and follow the prompts. (Alternatively,
   [set up an SSH key](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).)

### Fork and clone

You can't push directly to someone else's repository, so you work on your own
copy (a **fork**) and then ask for your changes to be pulled back in.

```bash
# Makes a fork under your account AND downloads it to your computer.
gh repo fork piranhap/python-project-checklist --clone
cd python-project-checklist
```

No GitHub CLI? Click **Fork** at the top right of the repository page, then
`git clone https://github.com/<your-username>/python-project-checklist.git`.

### Make your change

```bash
# 1. Make sure you're starting from the latest version
git switch main
git pull upstream main     # "upstream" = the original repo (gh sets this up)

# 2. Create a branch: a separate line of work for this one change.
#    Name it after what you're doing.
git switch -c docs/fix-logging-links

# 3. Edit files in your editor, then check what changed
git status                 # lists changed files
git diff                   # shows the exact lines you changed

# 4. Save a snapshot (a "commit") with a clear message
git add README.md
git commit -m "docs: fix broken links in logging section"

# 5. Upload your branch to your fork on GitHub
git push -u origin docs/fix-logging-links

# 6. Open a pull request back to the original repository
gh pr create --fill
```

Without `gh`, after pushing, open your fork on GitHub. You'll see a yellow
banner with a **Compare & pull request** button.

The README's [New to GitHub? section](README.md#new-to-github-the-usual-workflow)
walks through the same loop, and GitHub's
[Contributing to a project](https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-a-project)
guide covers forks in more detail.

### Need to make more changes later?

Just edit, `git commit`, and `git push` again on the same branch. The pull
request updates automatically; no need to open a new one.

### Commit messages

We use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/):
start the message with a type, a colon, and a short summary in the present
tense.

| Type | Use it for | Example |
|---|---|---|
| `docs:` | Changes to the README or other text | `docs: explain what a lockfile is` |
| `fix:` | Fixing something wrong in an example file | `fix: correct uv sync flag in Makefile` |
| `feat:` | Adding a new example file or capability | `feat: add example justfile` |
| `chore:` | Housekeeping (gitignore, tooling) | `chore: ignore .pytest_cache` |

Don't worry about getting this perfect. We can fix it when merging.

## Style guide for checklist entries

The goal of this checklist is that **someone setting up their first Python
project can follow it**. When adding or editing an entry:

- **Start each section with "What is this?"**: one short paragraph, in plain
  words, explaining the concept and why it matters. Assume the reader has never
  heard of it.
- **Explain *why*, not just *what*.** "Pin actions to a commit SHA" is a rule;
  "tags can be moved to point at malicious code; a SHA can't" is a reason
  people will remember.
- **Link every tool to its official documentation**, ideally to the "getting
  started" page rather than the home page. Prefer official docs over blog
  posts; add one beginner tutorial if it's genuinely good.
- **Show the command.** If an item involves running something, include the
  exact command in backticks (e.g. `uv add --dev pytest`).
- **Keep the format consistent:**
  - Checklist items use `- [ ]` and start with a **bold short action**:
    `- [ ] **Add a LICENSE file.** Without one, …`
  - Mark things that aren't for everyone with **Optional:**.
  - Wrap lines at around 80 characters so diffs are easy to review.
- **Be honest about trade-offs.** If an older tool still works fine, say so.
  If a newer tool is promising but immature, say that too.
- **Define jargon** the first time it appears, or add it to the
  [glossary](README.md#glossary).
- **Keep it short.** If an explanation needs more than a few sentences, link to
  a good external guide instead.

## Changing the files in `examples/`

The `examples/` folder holds starter files people copy into their own projects,
so mistakes there spread. Please:

- Keep placeholder names consistent: `my-project` (distribution name),
  `my_project` (import name), `you@example.com`.
- Add a short comment above anything non-obvious explaining what it does.
- Pin versions explicitly (no `latest`), and pin GitHub Actions to a full commit
  SHA with the version in a comment, like the existing workflows do.
- If you change a command in the `Makefile` or a workflow, update the matching
  explanation in `README.md` too.
- Mention in your pull request how you tested it, for example: "copied into a
  fresh `uv init --lib` project and ran `make check`."

## Checking your change before you submit

- **Preview the Markdown.** On GitHub use the **Preview** tab; in VS Code press
  `Ctrl+Shift+V` (`Cmd+Shift+V` on macOS). Check that lists, code blocks, and
  links render correctly.
- **Click the links you added** to make sure they work.
- **Optional:** check every link at once with
  [lychee](https://lychee.cli.rs/) (`lychee README.md CONTRIBUTING.md`), and
  check Markdown style with
  [markdownlint-cli2](https://github.com/DavidAnson/markdownlint-cli2).
- **Read your change once more as a beginner would.** Is there any word they
  wouldn't know?

## Writing a good pull request

A **pull request (PR)** is your proposal to merge your branch into the main
project. In the description, answer three questions:

1. **What** did you change?
2. **Why?** Link the issue if there is one, by writing `Closes #12` (replace 12
   with the issue number). GitHub will close the issue automatically when the PR
   is merged.
3. **How did you check it?** (e.g. "previewed on GitHub, clicked every new link")

Keep each PR focused on **one** change. Three small PRs are much easier to
review than one big one.

## What happens after you open a pull request?

1. A maintainer will read it, usually within a few days. If it's been a week,
   feel free to leave a polite comment on the PR.
2. They may **request changes** or ask questions. This is a normal part of
   reviewing and not a rejection! Reply in the comments, push new commits to
   the same branch, and the PR updates.
3. Once everyone's happy, the maintainer **merges** it. Your change is now
   part of the project, and you'll show up as a contributor. 🎉
4. Afterwards, tidy up locally:

   ```bash
   git switch main
   git pull upstream main
   git branch -d docs/fix-logging-links
   ```

Sometimes a PR isn't merged, for example if the idea doesn't fit the scope of
the checklist. That's never a judgement of you; opening an issue first makes
this much less likely.

## Words you'll see

- **Repository (repo):** a project folder tracked by git, including its full
  history.
- **Fork:** your own copy of someone else's repository on GitHub.
- **Clone:** downloading a repository to your computer.
- **Branch:** a separate line of work, so changes don't affect `main` until
  they're ready.
- **Commit:** a saved snapshot of your changes, with a message describing them.
- **Push:** uploading your commits to GitHub.
- **Pull request (PR):** a request to merge your branch into the original
  repository, where it can be discussed and reviewed.
- **Upstream:** the original repository you forked from.
- **Merge:** combining the changes from one branch into another.

## Ground rules

Be kind and patient. Everyone here was a beginner once. Critique ideas, not
people. Harassment or disrespectful behavior isn't tolerated.

## License

By contributing, you agree that your contributions will be licensed under the
[MIT License](LICENSE), the same license as the rest of this project.
