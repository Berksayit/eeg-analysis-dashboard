import streamlit as st
import matplotlib.pyplot as plt

from src.ui.sections import (
    render_data_summary,
    prepare_processed_data,
)
from src.visualization import plot_topomap


def render_comparison_section(raw_1, raw_2):
    """
    Renders the comparison mode for two uploaded EEG recordings.

    This section displays:
    - basic dataset summaries for both files
    - PSD comparison
    - alpha topomap comparison
    - beta topomap comparison
    """
    if raw_1 is None or raw_2 is None:
        st.info("Please upload both EEG files to enable comparison.")
        return

    st.header("Comparison Mode")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("## Dataset 1")
        render_data_summary(raw_1)

    with col2:
        st.markdown("## Dataset 2")
        render_data_summary(raw_2)

    processed_1 = prepare_processed_data(raw_1)
    processed_2 = prepare_processed_data(raw_2)

    if processed_1 is None or processed_2 is None:
        st.error("One of the datasets could not be processed.")
        return

    (
        raw_clean_1,
        psds_1,
        freqs_1,
        mean_psd_1,
        delta_power_1,
        theta_power_1,
        alpha_power_1,
        beta_power_1,
        gamma_power_1,
    ) = processed_1

    (
        raw_clean_2,
        psds_2,
        freqs_2,
        mean_psd_2,
        delta_power_2,
        theta_power_2,
        alpha_power_2,
        beta_power_2,
        gamma_power_2,
    ) = processed_2

    st.subheader("Power Spectrum Comparison")

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(freqs_1, mean_psd_1, label="Dataset 1")
    ax.plot(freqs_2, mean_psd_2, label="Dataset 2")
    ax.set_xlabel("Frequency (Hz)")
    ax.set_ylabel("Power")
    ax.set_title("PSD Comparison")
    ax.legend()
    ax.grid(True, alpha=0.3)
    st.pyplot(fig)

    st.subheader("Alpha Topomap Comparison")
    col_a1, col_a2 = st.columns(2)

    with col_a1:
        st.markdown("Dataset 1 – Alpha")
        try:
            fig_alpha_1 = plot_topomap(
                alpha_power_1,
                raw_clean_1.info,
                band_name="Alpha",
                figsize=(4.2, 4.2),
            )
            st.pyplot(fig_alpha_1)
        except Exception as e:
            st.info(f"Alpha topomap for Dataset 1 could not be generated: {e}")

    with col_a2:
        st.markdown("Dataset 2 – Alpha")
        try:
            fig_alpha_2 = plot_topomap(
                alpha_power_2,
                raw_clean_2.info,
                band_name="Alpha",
                figsize=(4.2, 4.2),
            )
            st.pyplot(fig_alpha_2)
        except Exception as e:
            st.info(f"Alpha topomap for Dataset 2 could not be generated: {e}")

    st.subheader("Beta Topomap Comparison")
    col_b1, col_b2 = st.columns(2)

    with col_b1:
        st.markdown("Dataset 1 – Beta")
        try:
            fig_beta_1 = plot_topomap(
                beta_power_1,
                raw_clean_1.info,
                band_name="Beta",
                figsize=(4.2, 4.2),
            )
            st.pyplot(fig_beta_1)
        except Exception as e:
            st.info(f"Beta topomap for Dataset 1 could not be generated: {e}")

    with col_b2:
        st.markdown("Dataset 2 – Beta")
        try:
            fig_beta_2 = plot_topomap(
                beta_power_2,
                raw_clean_2.info,
                band_name="Beta",
                figsize=(4.2, 4.2),
            )
            st.pyplot(fig_beta_2)
        except Exception as e:
            st.info(f"Beta topomap for Dataset 2 could not be generated: {e}")