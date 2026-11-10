# Copy to the target project root alongside pyproject.toml and scripts/.
UV ?= uv
PACKAGE_IMPORT ?= my_project

.PHONY: help setup check hooks lint typecheck test audit build release-check
.DEFAULT_GOAL := help

help: ## Show available commands
	@awk 'BEGIN {FS = ":.*## "} /^[a-z-]+:.*## / {printf "%-16s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

setup: ## Install locked dependencies and local hooks
	$(UV) sync --locked --all-groups
	$(UV) run --locked pre-commit install

check: lint typecheck ## Run read-only quality checks

hooks: ## Run hygiene and secret checks (hooks may apply fixes)
	$(UV) run --locked pre-commit run --all-files

lint: ## Check lint rules and formatting
	$(UV) run --locked ruff check .
	$(UV) run --locked ruff format --check .

typecheck: ## Run strict type checking
	$(UV) run --locked mypy

test: ## Run tests with the configured coverage floor
	$(UV) run --locked pytest --cov --cov-report=xml

audit: ## Audit dependencies installed in the project environment
	$(UV) run --locked pip-audit --disable-pip

build: ## Build wheel and sdist without local source overrides
	$(UV) build --no-sources

release-check: ## Validate fresh distributions and test clean installations
	$(UV) run --locked python scripts/check_dist.py --module $(PACKAGE_IMPORT)
