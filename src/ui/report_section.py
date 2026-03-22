import streamlit as st

from src.pdf_report import build_pdf_report
from src.ui.sections import select_channels_for_display
from src.visualization import (
    plot_psd,
    plot_band_bar,
    plot_topomap,
    plot_raw_eeg,
    plot_filtered_eeg,
)


def render_report_section(
    raw,
    raw_clean,
    freqs,
    mean_psd,
    delta_power,
    theta_power,
    alpha_power,
    beta_power,
    gamma_power,
    display_mode,
    n_channels_to_show,
):
    """
    Renders the PDF report export section.

    The generated report includes:
    - raw EEG
    - filtered EEG
    - PSD
    - band power bar charts
    - topographic maps (when available)
    """
    st.subheader("Report")

    if st.button("Generate PDF report"):
        fig_raw = plot_raw_eeg(raw, n_channels=10, duration=10)
        fig_filtered = plot_filtered_eeg(raw_clean, n_channels=10, duration=10)
        fig_psd = plot_psd(freqs, mean_psd)

        delta_names, delta_vals = select_channels_for_display(
            raw_clean.ch_names, delta_power, display_mode, n_channels_to_show
        )
        theta_names, theta_vals = select_channels_for_display(
            raw_clean.ch_names, theta_power, display_mode, n_channels_to_show
        )
        alpha_names, alpha_vals = select_channels_for_display(
            raw_clean.ch_names, alpha_power, display_mode, n_channels_to_show
        )
        beta_names, beta_vals = select_channels_for_display(
            raw_clean.ch_names, beta_power, display_mode, n_channels_to_show
        )
        gamma_names, gamma_vals = select_channels_for_display(
            raw_clean.ch_names, gamma_power, display_mode, n_channels_to_show
        )

        fig_delta = plot_band_bar(delta_names, delta_vals, band_name="Delta")
        fig_theta = plot_band_bar(theta_names, theta_vals, band_name="Theta")
        fig_alpha = plot_band_bar(alpha_names, alpha_vals, band_name="Alpha")
        fig_beta = plot_band_bar(beta_names, beta_vals, band_name="Beta")
        fig_gamma = plot_band_bar(gamma_names, gamma_vals, band_name="Gamma")

        fig_delta_topomap = None
        fig_theta_topomap = None
        fig_alpha_topomap = None
        fig_beta_topomap = None
        fig_gamma_topomap = None

        try:
            fig_delta_topomap = plot_topomap(
                delta_power,
                raw_clean.info,
                band_name="Delta",
                figsize=(4.2, 4.2),
            )
        except Exception:
            pass

        try:
            fig_theta_topomap = plot_topomap(
                theta_power,
                raw_clean.info,
                band_name="Theta",
                figsize=(4.2, 4.2),
            )
        except Exception:
            pass

        try:
            fig_alpha_topomap = plot_topomap(
                alpha_power,
                raw_clean.info,
                band_name="Alpha",
                figsize=(4.2, 4.2),
            )
        except Exception:
            pass

        try:
            fig_beta_topomap = plot_topomap(
                beta_power,
                raw_clean.info,
                band_name="Beta",
                figsize=(4.2, 4.2),
            )
        except Exception:
            pass

        try:
            fig_gamma_topomap = plot_topomap(
                gamma_power,
                raw_clean.info,
                band_name="Gamma",
                figsize=(4.2, 4.2),
            )
        except Exception:
            pass

        pdf_bytes = build_pdf_report(
            channel_count=len(raw_clean.ch_names),
            sfreq=raw_clean.info["sfreq"],
            duration=raw_clean.times[-1],
            fig_raw=fig_raw,
            fig_filtered=fig_filtered,
            fig_psd=fig_psd,
            fig_delta=fig_delta,
            fig_theta=fig_theta,
            fig_alpha=fig_alpha,
            fig_beta=fig_beta,
            fig_gamma=fig_gamma,
            fig_delta_topomap=fig_delta_topomap,
            fig_theta_topomap=fig_theta_topomap,
            fig_alpha_topomap=fig_alpha_topomap,
            fig_beta_topomap=fig_beta_topomap,
            fig_gamma_topomap=fig_gamma_topomap,
        )

        st.download_button(
            label="Download PDF report",
            data=pdf_bytes,
            file_name="EEG_Report.pdf",
            mime="application/pdf",
        )