# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.2.0] - 2026-12-06

### Added
- Secrets management layer (`src/masterbot/secrets/`) with safe loading and `.env.example`
- Memory subsystem (`src/masterbot/memory/`) with in-memory and file-backed stores
- Core package scaffolding (`src/masterbot/core/`)
- Expanded configuration in `config/agent.yaml` for memory and secrets
- Documentation updates for secrets handling and memory usage
- `.env.example` (never commit real secrets)

## [0.1.0] - 2026-12-06

### Added
- Initial scaffold for MasterBot External Coder
- Project layout: `src/masterbot/`, `config/`, `scripts/`, `docs/`, `tests/`
- Core documentation: README.md, AGENTS.md, LICENSE
- Configuration stub: `config/agent.yaml`
- Build/run stubs: `pyproject.toml`, `scripts/run.sh`
- Versioning infrastructure (`VERSION`, `CHANGELOG.md`)
