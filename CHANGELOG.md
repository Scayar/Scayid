# Changelog

All notable changes to Scayid will be documented in this file.

## [2.0.0] - 2026-07-05

### Added
- Complete v2 architecture with layered package design
- Faker-based local identity generation (default, offline-capable)
- Coherence engine for profession-aware salary, industry, and interests
- Identity scoring: completeness, coherence, realism, threat level
- Seeded deterministic generation (`--seed`)
- Typer CLI with `generate`, `batch`, `doctor`, `version`, `about`, `banner`
- Batch generation (`scayid batch --count N`)
- Jinja2 HTML templates with hacker, minimal, and corporate themes
- Real Luhn-valid credit card generation
- Python API via `IdentityService` and `ExportConfig`
- Comprehensive test suite (unit + integration)
- GitHub Actions CI workflow
- `pyproject.toml` for modern packaging

### Changed
- Replaced monolithic `Person` class with Pydantic domain models
- Removed `os.chdir()` and `sys.exit()` side effects from export pipeline
- Web scraper moved to optional `--source web` provider
- Entry point: `python -m scayid` or `scayid` command

### Removed
- Legacy `scayid.py` root script
- Legacy `core/simple.py` scraping monolith
- Unused `colours.py` ANSI module (replaced by Rich)

### Fixed
- Credit card Luhn validation now mathematically correct
- Gender and nationality filtering with proper retry logic
- Broken `-s` social flag removed from CLI until properly implemented

## [0.0.1] - 2024

### Added
- Initial release with web scraping and HTML profiles
