import streamlit as st


def init_session_state():
    if "raw" not in st.session_state:
        st.session_state["raw"] = None

    if "raw_1" not in st.session_state:
        st.session_state["raw_1"] = None

    if "raw_2" not in st.session_state:
        st.session_state["raw_2"] = None