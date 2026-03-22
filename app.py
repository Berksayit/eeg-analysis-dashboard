import streamlit as st

from src.ui.state import init_session_state
from src.ui.sidebar import select_app_mode, load_single_file, load_comparison_files
from src.ui.sections import (
    render_data_summary,
    render_analysis_options,
    render_raw_section,
    prepare_processed_data,
    render_filtered_section,
    render_psd_section,
    render_bandpower_section,
    render_topomap_section,
)
from src.ui.report_section import render_report_section
from src.ui.comparison_section import render_comparison_section

st.set_page_config(page_title="EEG Analyzer", layout="wide")

st.title("🧠 EEG Analyzer")
st.write(
    "Upload your own EEG data (.fif or .edf) to explore core neuroscience analysis workflows."
)

init_session_state()

mode = select_app_mode()

if mode == "Single-file analysis":
    raw = load_single_file()

    if raw is not None:
        render_data_summary(raw)

        options = render_analysis_options(raw)

        render_raw_section(raw, options["show_raw"])

        processed = prepare_processed_data(raw)

        if processed is not None:
            (
                raw_clean,
                psds,
                freqs,
                mean_psd,
                delta_power,
                theta_power,
                alpha_power,
                beta_power,
                gamma_power,
            ) = processed

            render_filtered_section(raw_clean, options["show_filtered"])
            render_psd_section(freqs, mean_psd, options["show_psd"])

            render_bandpower_section(
                raw_clean,
                delta_power,
                theta_power,
                alpha_power,
                beta_power,
                gamma_power,
                options["show_delta"],
                options["show_theta"],
                options["show_alpha"],
                options["show_beta"],
                options["show_gamma"],
                options["display_mode"],
                options["n_channels_to_show"],
            )

            render_topomap_section(
                raw_clean,
                delta_power,
                theta_power,
                alpha_power,
                beta_power,
                gamma_power,
                options["show_delta_topomap"],
                options["show_theta_topomap"],
                options["show_alpha_topomap"],
                options["show_beta_topomap"],
                options["show_gamma_topomap"],
            )

            render_report_section(
                raw,
                raw_clean,
                freqs,
                mean_psd,
                delta_power,
                theta_power,
                alpha_power,
                beta_power,
                gamma_power,
                options["display_mode"],
                options["n_channels_to_show"],
            )
        else:
            st.error(
                "A critical error occurred during data processing. "
                "This file may not be suitable for all analysis steps."
            )

elif mode == "Comparison mode":
    raw_1, raw_2 = load_comparison_files()
    render_comparison_section(raw_1, raw_2)