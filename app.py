import base64

import pandas as pd
import requests
import streamlit as st

from table_parser import fetch_html, parse_tables, table_to_frame


def scrape_tables(url):
    """Download a page and return its tables as lists of rows."""
    try:
        return parse_tables(fetch_html(url))
    except requests.exceptions.RequestException as error:
        st.error(f"An error occurred: {error}")
        return []


st.title("Table Scraping and Download App")
st.write("Enter a URL to scrape tables from a webpage.")

url = st.text_input("Enter a URL:", "https://en.wikipedia.org/wiki/Table_(information)")
submit_button = st.button("Scrape Tables")

if submit_button:
    table_data = scrape_tables(url)
    if table_data:
        for table_index, table_rows_data in enumerate(table_data, start=1):
            st.write(f"Table {table_index}:")
            frame = table_to_frame(table_rows_data)
            if frame is not None:
                st.write(frame)
                csv_data = frame.to_csv(index=False).encode()
                b64_csv = base64.b64encode(csv_data).decode()
                st.markdown(f"Download [Table {table_index} as CSV](data:file/csv;base64,{b64_csv})",
                            unsafe_allow_html=True)
