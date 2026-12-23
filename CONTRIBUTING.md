# Contributing

This is a small Streamlit app that scrapes HTML tables and offers each table
with a usable header as a CSV download. Bug reports and small, focused pull
requests are welcome.

## Getting set up

1. Fork the repository and clone your fork.
2. Install the dependencies:

   ```bash
   pip install -r requirements.txt -r requirements-dev.txt
   ```

3. Run the tests:

   ```bash
   python -m pytest -q
   ```

4. Run the app:

   ```bash
   streamlit run app.py
   ```

## What a pull request should contain

- One change, described in the pull request body: what it changes and why.
- A test in `tests/` for any change to the parsing in `table_parser.py`.
- The tests passing locally. CI runs the same command on Python 3.10.
- No new dependency unless the change needs it; say why in the pull request.

## Review

This is a personal project, so review happens when time allows. There is no
guaranteed turnaround. If a pull request has had no answer for a few weeks,
a polite comment on it is fine.

## Scope

The parser handles tables that are present in the page's HTML. Pages that
build their tables with JavaScript after load are out of scope.
