# Changelog

All notable changes to this project are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Tests for the HTML table parser and the page fetch, run by CI on pushes to
  `main` and on pull requests.
- Contributor guide, issue template, pull request template and this changelog.
- Weekly dependency update pull requests for pip and GitHub Actions.

### Changed

- Table parsing moved out of `app.py` into `table_parser.py` so it can be
  tested without Streamlit. The parsed output and the CSV download are
  unchanged.
- The page fetch now has a 30-second timeout instead of none.
