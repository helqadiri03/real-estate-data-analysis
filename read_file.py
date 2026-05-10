import pandas as pd
import streamlit as st


@st.cache_data
def read_excel_file(file_path):
    """Read an Excel file from a path or uploaded file object."""
    return pd.read_excel(file_path)
