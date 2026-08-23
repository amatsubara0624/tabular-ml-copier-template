"""Streamlit review shell; it never claims a model is approved automatically."""

import streamlit as st

st.set_page_config(page_title="{{ project_name }}", layout="wide")
st.title("{{ project_name }}")
st.caption("Human review is required before model or threshold adoption.")
st.info("Run `make report` after an MLflow-backed evaluation to populate this view.")
