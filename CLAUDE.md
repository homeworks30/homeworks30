# CLAUDE.md

This file provides guidance for AI assistants working with this repository. Always read it at the start of a session.

## Repository Overview

- **Repository**: homeworks30
- **Remote**: http://local_proxy@127.0.0.1:20570/git/homeworks30/homeworks30
- **Default branch**: `master`
- **Status**: Newly initialized — no source code, build configuration, or dependencies added yet.
- **Last updated**: 2026-02-20

## Current Structure

```
homeworks30/
├── .git/        # Git metadata
└── CLAUDE.md    # This file — project guidance for AI assistants
```

No source directories, configuration files, or dependency manifests exist yet.

## Git Workflow

### Branch Naming

Feature branches used by Claude Code follow the pattern:

```
claude/<task-slug>-<session-id>
```

Example: `claude/claude-md-mlupk7x3phpj49l1-d8Atq`

### Common Git Operations

```bash
# Check current branch and status
git status

# Create and switch to a new feature branch
git checkout -b claude/<task-slug>-<session-id>

# Stage and commit changes
git add <file>
git commit -m "descriptive commit message"

# Push branch to remote
git push -u origin <branch-name>
```

### Commit Message Conventions

_None formally established. Prefer short imperative sentences (e.g., "Add authentication module", "Fix null pointer in parser"). Update this section when a convention is adopted._

## Development Workflow

No build system, test framework, or CI/CD pipeline has been configured yet.

### Common Commands

_None defined. Add commands here as tooling is introduced:_

```bash
# Build
# <command here>

# Test
# <command here>

# Lint
# <command here>

# Format
# <command here>
```

### Adding New Tooling

When introducing a build system, test runner, linter, or formatter:
1. Add the relevant install/run commands to **Common Commands** above.
2. Document version requirements or constraints.
3. Update the **Dependencies** section.

## Code Conventions

_No conventions established yet. When a language and style are chosen, document:_

- Language version (e.g., Python 3.12, Node.js 22, Go 1.22)
- Formatter and configuration (e.g., `black`, `prettier`, `gofmt`)
- Linter and rules (e.g., `ruff`, `eslint`, `staticcheck`)
- Import ordering and grouping rules
- Naming conventions for variables, functions, files, and modules
- Maximum line length

## Testing

_No test framework configured. When tests are added, document:_

- Test runner (e.g., `pytest`, `jest`, `go test`)
- How to run the full test suite
- How to run a single test or test file
- Coverage requirements or thresholds
- Where test fixtures and mocks live

## Dependencies

_No dependency manager configured. When one is chosen, document:_

- Manager used (e.g., `pip + requirements.txt`, `npm`, `go mod`, `cargo`)
- How to install all dependencies: `<command>`
- How to add a new dependency: `<command>`
- Lock file policy (committed or gitignored)

## Key Directories

_No source directories exist yet. Map out the layout here as the project grows. Example:_

```
src/          # Application source code
tests/        # Test files
docs/         # Documentation
scripts/      # Build and utility scripts
```

## Notes for AI Assistants

- **Read this file first** at the start of every session to understand the current project state.
- **Keep this file current** — update sections whenever tooling, conventions, or structure changes.
- **Prefer editing existing files** over creating new ones unless a new file is clearly required.
- **Do not add speculative content** — only document what actually exists in the repository.
- **Branch discipline** — develop on the designated `claude/...` branch; never push to `master` directly.
- **Minimal footprint** — avoid creating files (docs, READMEs, helpers) that were not explicitly requested.
