import numpy as np
import streamlit as st

from src.preprocessing import preprocess_basic
from src.spectral import compute_psd, compute_mean_psd
from src.bandpower import (
    compute_delta_power,
    compute_theta_power,
    compute_alpha_power,
    compute_beta_power,
    compute_gamma_power,
)
from src.visualization import (
    plot_raw_eeg,
    plot_filtered_eeg,
    plot_psd,
    plot_band_bar,
    plot_topomap,
)
from src.export_utils import figure_to_png_bytes, bandpower_to_csv_bytes


def render_data_summary(raw):
    """
    Renders a summary of the uploaded EEG dataset.
    """
    st.subheader("Data Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Number of Channels", len(raw.ch_names))
    with col2:
        st.metric("Sampling Frequency (Hz)", f"{raw.info['sfreq']:.2f}")
    with col3:
        st.metric("Duration (s)", f"{raw.times[-1]:.2f}")

    st.write("Channel Names", raw.ch_names)


def select_channels_for_display(channel_names, band_power, display_mode, n_channels_to_show=None):
    """
    Selects channels and corresponding power values based on the chosen display mode.

    display_mode options:
    - "Top channels"
    - "Random channels"
    - "All channels"
    """
    channel_names = np.array(channel_names)
    band_power = np.array(band_power)

    total_channels = len(channel_names)

    if display_mode == "All channels" or n_channels_to_show is None or n_channels_to_show >= total_channels:
        return channel_names.tolist(), band_power.tolist()

    if display_mode == "Top channels":
        selected_idx = np.argsort(band_power)[::-1][:n_channels_to_show]

    elif display_mode == "Random channels":
        rng = np.random.default_rng(42)  # keeps random selection stable across reruns
        selected_idx = rng.choice(total_channels, size=n_channels_to_show, replace=False)

    else:
        selected_idx = np.arange(min(n_channels_to_show, total_channels))

    selected_names = channel_names[selected_idx].tolist()
    selected_power = band_power[selected_idx].tolist()

    return selected_names, selected_power


def render_analysis_options(raw):
    """
    Renders analysis and visualization options.
    """
    st.subheader("Analysis Options")

    total_channels = len(raw.ch_names)

    display_mode = st.selectbox(
        "Channel display mode for band-power bar charts:",
        options=["Top channels", "Random channels", "All channels"],
        index=0
    )

    if display_mode != "All channels":
        n_channels_to_show = st.slider(
            "Number of channels to display:",
            min_value=1,
            max_value=total_channels,
            value=min(16, total_channels),
            step=1
        )
    else:
        n_channels_to_show = total_channels

    options = {
        "show_raw": st.checkbox("Show raw EEG signal"),
        "show_filtered": st.checkbox("Show filtered EEG signal (1–40 Hz + 50 Hz notch)"),
        "show_psd": st.checkbox("Show power spectrum"),

        "show_delta": st.checkbox("Show delta band power"),
        "show_theta": st.checkbox("Show theta band power"),
        "show_alpha": st.checkbox("Show alpha band power"),
        "show_beta": st.checkbox("Show beta band power"),
        "show_gamma": st.checkbox("Show gamma band power"),

        "show_delta_topomap": st.checkbox("Show delta topomap"),
        "show_theta_topomap": st.checkbox("Show theta topomap"),
        "show_alpha_topomap": st.checkbox("Show alpha topomap"),
        "show_beta_topomap": st.checkbox("Show beta topomap"),
        "show_gamma_topomap": st.checkbox("Show gamma topomap"),

        "display_mode": display_mode,
        "n_channels_to_show": n_channels_to_show,
    }

    return options


def render_raw_section(raw, show_raw):
    """
    Renders the raw EEG section.
    """
    if show_raw:
        try:
            st.markdown("### Raw EEG")
            fig_raw = plot_raw_eeg(raw, n_channels=10, duration=10)
            st.pyplot(fig_raw)

            st.download_button(
                label="Download raw EEG figure (PNG)",
                data=figure_to_png_bytes(fig_raw),
                file_name="raw_eeg.png",
                mime="image/png"
            )
        except Exception as e:
            st.warning(f"Raw EEG figure could not be displayed: {e}")


def prepare_processed_data(raw):
    """
    Runs preprocessing, PSD computation, and band-power extraction safely.
    Returns None if any critical processing step fails.
    """
    try:
        raw_clean = preprocess_basic(raw)
    except Exception as e:
        st.error(f"An error occurred during preprocessing: {e}")
        return None

    try:
        psds, freqs = compute_psd(raw_clean)
        mean_psd = compute_mean_psd(psds)
    except Exception as e:
        st.error(f"An error occurred while computing the power spectrum: {e}")
        return None

    try:
        delta_power = compute_delta_power(psds, freqs)
        theta_power = compute_theta_power(psds, freqs)
        alpha_power = compute_alpha_power(psds, freqs)
        beta_power = compute_beta_power(psds, freqs)
        gamma_power = compute_gamma_power(psds, freqs)
    except Exception as e:
        st.error(f"An error occurred while computing band power: {e}")
        return None

    return (
        raw_clean,
        psds,
        freqs,
        mean_psd,
        delta_power,
        theta_power,
        alpha_power,
        beta_power,
        gamma_power,
    )


def render_filtered_section(raw_clean, show_filtered):
    """
    Renders the filtered EEG section.
    """
    if show_filtered:
        try:
            st.markdown("### Filtered EEG")
            fig_filtered = plot_filtered_eeg(raw_clean, n_channels=10, duration=10)
            st.pyplot(fig_filtered)

            st.download_button(
                label="Download filtered EEG figure (PNG)",
                data=figure_to_png_bytes(fig_filtered),
                file_name="filtered_eeg.png",
                mime="image/png"
            )
        except Exception as e:
            st.warning(f"Filtered EEG figure could not be displayed: {e}")


def render_psd_section(freqs, mean_psd, show_psd):
    """
    Renders the power spectrum section.
    """
    if show_psd:
        try:
            st.markdown("### EEG Power Spectrum")
            fig_psd = plot_psd(freqs, mean_psd)
            st.pyplot(fig_psd)

            st.download_button(
                label="Download power spectrum figure (PNG)",
                data=figure_to_png_bytes(fig_psd),
                file_name="power_spectrum.png",
                mime="image/png"
            )
        except Exception as e:
            st.warning(f"Power spectrum could not be displayed: {e}")


def render_bandpower_section(
    raw_clean,
    delta_power,
    theta_power,
    alpha_power,
    beta_power,
    gamma_power,
    show_delta,
    show_theta,
    show_alpha,
    show_beta,
    show_gamma,
    display_mode,
    n_channels_to_show,
):
    """
    Renders bar charts for all frequency bands.
    """
    band_configs = [
        ("Delta", delta_power, show_delta, "delta_band_power.png", "delta_band_power.csv"),
        ("Theta", theta_power, show_theta, "theta_band_power.png", "theta_band_power.csv"),
        ("Alpha", alpha_power, show_alpha, "alpha_band_power.png", "alpha_band_power.csv"),
        ("Beta", beta_power, show_beta, "beta_band_power.png", "beta_band_power.csv"),
        ("Gamma", gamma_power, show_gamma, "gamma_band_power.png", "gamma_band_power.csv"),
    ]

    for band_name, band_values, should_show, png_name, csv_name in band_configs:
        if should_show:
            try:
                st.markdown(f"### {band_name} Band Power")

                selected_names, selected_power = select_channels_for_display(
                    raw_clean.ch_names,
                    band_values,
                    display_mode,
                    n_channels_to_show,
                )

                fig_band = plot_band_bar(
                    selected_names,
                    selected_power,
                    band_name=band_name,
                )
                st.pyplot(fig_band)

                st.download_button(
                    label=f"Download {band_name.lower()} figure (PNG)",
                    data=figure_to_png_bytes(fig_band),
                    file_name=png_name,
                    mime="image/png"
                )

                st.download_button(
                    label=f"Download {band_name.lower()} values (CSV)",
                    data=bandpower_to_csv_bytes(raw_clean.ch_names, band_values, band_name=band_name),
                    file_name=csv_name,
                    mime="text/csv"
                )

            except Exception as e:
                st.warning(f"{band_name} band figure could not be displayed: {e}")


def render_topomap_section(
    raw_clean,
    delta_power,
    theta_power,
    alpha_power,
    beta_power,
    gamma_power,
    show_delta_topomap,
    show_theta_topomap,
    show_alpha_topomap,
    show_beta_topomap,
    show_gamma_topomap,
):
    """
    Renders topographic maps for all selected frequency bands.
    """
    topomap_configs = [
        ("Delta", delta_power, show_delta_topomap, "delta_topomap.png"),
        ("Theta", theta_power, show_theta_topomap, "theta_topomap.png"),
        ("Alpha", alpha_power, show_alpha_topomap, "alpha_topomap.png"),
        ("Beta", beta_power, show_beta_topomap, "beta_topomap.png"),
        ("Gamma", gamma_power, show_gamma_topomap, "gamma_topomap.png"),
    ]

    visible_maps = [cfg for cfg in topomap_configs if cfg[2]]

    if visible_maps:
        st.markdown("### Topographic Maps")
        cols = st.columns(2)

        for idx, (band_name, band_values, _, file_name) in enumerate(visible_maps):
            with cols[idx % 2]:
                st.markdown(f"{band_name} Topomap")
                try:
                    fig_topomap = plot_topomap(
                        band_values,
                        raw_clean.info,
                        band_name=band_name,
                        figsize=(3.8, 3.8)
                    )
                    st.pyplot(fig_topomap)

                    st.download_button(
                        label=f"Download {band_name.lower()} topomap (PNG)",
                        data=figure_to_png_bytes(fig_topomap),
                        file_name=file_name,
                        mime="image/png"
                    )

                except Exception as e:
                    st.info(f"{band_name} topomap could not be generated for this dataset: {e}")