"""Parse HTML tables into rows and pandas frames.

The parsing is kept separate from the Streamlit interface so it can be
tested without a browser or a live web page.
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd

DEFAULT_TIMEOUT = 30


def fetch_html(url, timeout=DEFAULT_TIMEOUT):
    """Download a page and return its bytes.

    Raises requests exceptions on network or HTTP errors.
    """
    response = requests.get(url, timeout=timeout)
    response.raise_for_status()
    return response.content


def parse_tables(html):
    """Return every HTML table on the page as a list of rows of cell text.

    Each table is a list of rows, and each row is a list of strings taken
    from its th/td cells. Tables with no rows are skipped.
    """
    soup = BeautifulSoup(html, "html.parser")
    tables = []
    for table in soup.find_all("table"):
        rows = []
        for row in table.find_all("tr"):
            cells = [cell.get_text(strip=True) for cell in row.find_all(["th", "td"])]
            rows.append(cells)
        if rows:
            tables.append(rows)
    return tables


def table_to_frame(rows):
    """Turn one parsed table into a DataFrame, using its first row as the header.

    Empty header cells are dropped. Rows whose cell count does not match the
    header are left out, because they cannot be aligned with the columns.
    Returns None when the table has no usable header.
    """
    if not rows:
        return None
    max_columns = max(len(row) for row in rows)
    padded = [row + [""] * (max_columns - len(row)) for row in rows]
    header = [cell for cell in padded[0] if cell]
    if not header:
        return None
    body = [row for row in padded[1:] if len(row) == len(header)]
    return pd.DataFrame(body, columns=header)
