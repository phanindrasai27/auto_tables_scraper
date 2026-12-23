import pandas as pd
import pytest
import requests

from table_parser import fetch_html, parse_tables, table_to_frame

TWO_TABLES = """
<html><body>
<table>
  <tr><th>Name</th><th>Score</th></tr>
  <tr><td>Ada</td><td>10</td></tr>
  <tr><td>Grace</td><td>12</td></tr>
</table>
<table>
  <tr><th>City</th><th>Country</th></tr>
  <tr><td>Chennai</td><td>India</td></tr>
</table>
</body></html>
"""

SHORT_ROW_TABLE = """
<table>
  <tr><th>Name</th><th>Score</th></tr>
  <tr><td>Ada</td><td>10</td></tr>
  <tr><td>Grace</td></tr>
</table>
"""

LONG_ROW_TABLE = """
<table>
  <tr><th>Name</th><th>Score</th></tr>
  <tr><td>Ada</td><td>10</td></tr>
  <tr><td>Alan</td><td>9</td><td>extra</td></tr>
</table>
"""


def test_parse_tables_returns_every_table_in_order():
    tables = parse_tables(TWO_TABLES)
    assert len(tables) == 2
    assert tables[0] == [["Name", "Score"], ["Ada", "10"], ["Grace", "12"]]
    assert tables[1] == [["City", "Country"], ["Chennai", "India"]]


def test_parse_tables_ignores_pages_without_tables():
    assert parse_tables("<html><body><p>no tables here</p></body></html>") == []


def test_parse_tables_skips_empty_tables():
    assert parse_tables("<table></table>") == []


def test_table_to_frame_uses_first_row_as_header():
    frame = table_to_frame(parse_tables(TWO_TABLES)[0])
    assert list(frame.columns) == ["Name", "Score"]
    assert frame.to_dict("records") == [{"Name": "Ada", "Score": "10"},
                                        {"Name": "Grace", "Score": "12"}]


def test_table_to_frame_pads_rows_with_missing_cells():
    frame = table_to_frame(parse_tables(SHORT_ROW_TABLE)[0])
    assert list(frame.columns) == ["Name", "Score"]
    assert frame.to_dict("records") == [{"Name": "Ada", "Score": "10"},
                                        {"Name": "Grace", "Score": ""}]


def test_table_to_frame_drops_rows_when_any_row_is_wider_than_the_header():
    # The parser pads every row to the widest row in the table, so one wide
    # row makes the others fail the header-length check. This is existing
    # behaviour; the test pins it so a change is deliberate.
    frame = table_to_frame(parse_tables(LONG_ROW_TABLE)[0])
    assert list(frame.columns) == ["Name", "Score"]
    assert frame.empty


def test_table_to_frame_returns_none_without_a_header():
    assert table_to_frame([]) is None
    assert table_to_frame([["", ""], ["Ada", "10"]]) is None


class FakeResponse:
    def __init__(self, content):
        self.content = content

    def raise_for_status(self):
        return None


def test_fetch_html_returns_page_bytes(monkeypatch):
    monkeypatch.setattr(requests, "get", lambda url, timeout: FakeResponse(b"<table></table>"))
    assert fetch_html("https://example.com") == b"<table></table>"


def test_fetch_html_raises_on_request_errors(monkeypatch):
    def boom(url, timeout):
        raise requests.exceptions.ConnectionError("no route")

    monkeypatch.setattr(requests, "get", boom)
    with pytest.raises(requests.exceptions.ConnectionError):
        fetch_html("https://example.com")
