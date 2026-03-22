import streamlit as st
from src.data_loader import load_uploaded_file


def select_app_mode():
    """
    Allows the user to select the application mode.
    """
    st.subheader("Mode Selection")

    mode = st.radio(
        "Analysis mode:",
        ["Single-file analysis", "Comparison mode"]
    )
    return mode


def load_single_file():
    """
    Loads a single EEG file uploaded by the user.
    """
    st.subheader("Data Upload")

    uploaded_file = st.file_uploader(
        "Upload an EEG file (.fif or .edf)",
        type=["fif", "edf"],
        key="single_file"
    )

    if uploaded_file is not None:
        try:
            raw = load_uploaded_file(uploaded_file)
            st.session_state["raw"] = raw
            st.success(f"{uploaded_file.name} uploaded successfully.")
        except Exception as e:
            st.error(f"Error while loading file: {e}")
            st.session_state["raw"] = None

    return st.session_state.get("raw", None)


def load_comparison_files():
    """
    Loads two EEG files for comparison mode.
    """
    st.subheader("Upload Data for Comparison")

    uploaded_file_1 = st.file_uploader(
        "Upload first EEG file (.fif or .edf)",
        type=["fif", "edf"],
        key="comparison_file_1"
    )

    uploaded_file_2 = st.file_uploader(
        "Upload second EEG file (.fif or .edf)",
        type=["fif", "edf"],
        key="comparison_file_2"
    )

    raw_1 = None
    raw_2 = None

    if uploaded_file_1 is not None:
        try:
            raw_1 = load_uploaded_file(uploaded_file_1)
            st.session_state["raw_1"] = raw_1
            st.success(f"First file loaded: {uploaded_file_1.name}")
        except Exception as e:
            st.error(f"Error loading first file: {e}")
            st.session_state["raw_1"] = None

    if uploaded_file_2 is not None:
        try:
            raw_2 = load_uploaded_file(uploaded_file_2)
            st.session_state["raw_2"] = raw_2
            st.success(f"Second file loaded: {uploaded_file_2.name}")
        except Exception as e:
            st.error(f"Error loading second file: {e}")
            st.session_state["raw_2"] = None

    return (
        st.session_state.get("raw_1", None),
        st.session_state.get("raw_2", None),
    )