# auto_tables_scraper

A small Streamlit app that takes a URL, finds the HTML tables on the page, and
shows each one with a button to download it as a CSV. It is for anyone who
needs a table off a web page without opening the page source.

## Requirements

- Python 3.10 or newer
- A network connection, since the app fetches the page you give it

## Setup

```bash
pip install -r requirements.txt
streamlit run app.py
```

Streamlit prints a local address (by default http://localhost:8501). Open it,
paste a URL, and press **Scrape Tables**.

## Usage

1. Enter the page URL in the text box. The default is the Wikipedia article on
   tables.
2. Press **Scrape Tables**.
3. Each table on the page is listed in order, with a download link that saves
   it as a CSV file.

The first row of each table is used as the header. Empty header cells are
dropped, and rows whose cell count does not match the header are skipped,
because they cannot be lined up with the columns. Rows are padded to the widest
row in the table before that check, so a single row with an extra cell can make
the rest of that table come out empty; check the CSV before relying on it.

## Limits

- Only tables that are in the HTML of the page are found. Tables that a page
  builds with JavaScript after it loads do not appear.
- Pages that block automated requests return an error in the app instead of a
  table.
- The whole page is downloaded before parsing, so very large pages are slow.

## Tests

```bash
pip install -r requirements.txt -r requirements-dev.txt
python -m pytest -q
```

CI runs the same command on Python 3.10 for every push and pull request.

## Layout

- `app.py` - the Streamlit interface
- `table_parser.py` - page fetch, table parsing and the table-to-frame step
- `tests/` - tests for the parser and the fetch

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).
