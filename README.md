# auto_tables_scraper

A small Streamlit app that takes a URL, finds the HTML tables on the page, and
shows each table that has a usable header row, with a link that downloads it as
a CSV. It is for anyone who needs a table off a web page without opening the
page source.

## Requirements

- Python 3.11, the version the app and its tests were run on, because streamlit 1.68 needs 3.11 or newer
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
3. Each table with a usable header is listed in order, with a download link
   that saves it as a CSV file. A table whose first row has no non-empty cell
   is listed without a download link.

The first row of each table is used as the header, and empty header cells are
dropped. Short rows are padded with empty cells rather than skipped; a row whose
cell count still does not match the header is skipped, because it cannot be
lined up with the columns. Because every row is padded to the widest row in the
table first, a single row with an extra cell can make the rest of that table
come out empty. That behaviour is deliberate and covered by a test, so check the
CSV before relying on it. A blank header cell empties a table the same way: the
column it names is dropped, so no row matches the header any more, and a blank
top-left cell is common on real pages.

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

CI runs the same command on Python 3.11 for pushes to `main` and for pull requests.

## Layout

- `app.py` - the Streamlit interface
- `table_parser.py` - page fetch, table parsing and the table-to-frame step
- `tests/` - tests for the parser and the fetch

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).
