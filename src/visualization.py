import matplotlib.pyplot as plt
import numpy as np
import mne


def plot_raw_eeg(raw, n_channels=10, duration=10):
    """
    Plots the raw EEG signal.

    Parameters
    ----------
    raw : mne.io.Raw
        Raw EEG data.
    n_channels : int
        Number of channels to display.
    duration : int or float
        Duration to display in seconds.

    Returns
    -------
    matplotlib.figure.Figure
        Figure containing the raw EEG plot.
    """
    sfreq = raw.info["sfreq"]
    start = 0
    stop = int(duration * sfreq)

    data, times = raw[:n_channels, start:stop]

    fig, ax = plt.subplots(figsize=(12, 6))

    for i in range(data.shape[0]):
        ax.plot(times, data[i] * 1e6 + i * 80)

    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Amplitude (µV) + offset")
    ax.set_title("Raw EEG Signal")

    return fig


def plot_filtered_eeg(raw_filtered, n_channels=10, duration=10):
    """
    Plots the filtered EEG signal.

    Parameters
    ----------
    raw_filtered : mne.io.Raw
        Filtered EEG data.
    n_channels : int
        Number of channels to display.
    duration : int or float
        Duration to display in seconds.

    Returns
    -------
    matplotlib.figure.Figure
        Figure containing the filtered EEG plot.
    """
    sfreq = raw_filtered.info["sfreq"]
    start = 0
    stop = int(duration * sfreq)

    data, times = raw_filtered[:n_channels, start:stop]

    fig, ax = plt.subplots(figsize=(12, 6))

    for i in range(data.shape[0]):
        ax.plot(times, data[i] * 1e6 + i * 80)

    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Amplitude (µV) + offset")
    ax.set_title("Filtered EEG Signal")

    return fig


def plot_psd(freqs, mean_psd):
    """
    Plots the average EEG power spectrum.

    Parameters
    ----------
    freqs : np.ndarray
        Frequency axis.
    mean_psd : np.ndarray
        Mean power spectral density across channels.

    Returns
    -------
    matplotlib.figure.Figure
        Figure containing the PSD plot.
    """
    fig, ax = plt.subplots(figsize=(10, 5))

    ax.plot(freqs, mean_psd)
    ax.set_xlabel("Frequency (Hz)")
    ax.set_ylabel("Power")
    ax.set_title("EEG Power Spectrum")

    return fig


def plot_band_bar(channel_names, band_power, band_name="Band"):
    """
    Plots a bar chart for channel-wise band power values.

    Parameters
    ----------
    channel_names : list
        List of channel names.
    band_power : list or np.ndarray
        Band power values for the selected channels.
    band_name : str
        Name of the frequency band.

    Returns
    -------
    matplotlib.figure.Figure
        Figure containing the band power bar chart.
    """
    n_channels = len(channel_names)
    fig_width = max(12, n_channels * 0.45)

    fig, ax = plt.subplots(figsize=(fig_width, 5))
    ax.bar(channel_names, band_power)

    ax.set_xticks(range(n_channels))
    ax.set_xticklabels(channel_names, rotation=45, ha="right")

    ax.set_ylabel("Power")
    ax.set_title(f"{band_name} Power per Channel")

    return fig


def plot_topomap(band_power, info, band_name="Band", figsize=(4.2, 4.2)):
    """
    Plots a topographic map for a given frequency band.

    This function:
    - filters out problematic channels
    - removes channels with zero coordinates
    - removes overlapping channel positions
    - applies a cleaner interpolation strategy
    - adds a colorbar for readability

    Parameters
    ----------
    band_power : np.ndarray
        Band power values for all EEG channels.
    info : mne.Info
        MNE Info object containing channel metadata.
    band_name : str
        Name of the frequency band.
    figsize : tuple
        Figure size.

    Returns
    -------
    matplotlib.figure.Figure
        Figure containing the topographic map.
    """
    eeg_picks = mne.pick_types(info, eeg=True, meg=False, eog=False)

    positions = []
    valid_picks = []

    for pick in eeg_picks:
        ch_name = info["ch_names"][pick]

        # Exclude known problematic channels
        if ch_name in ["T9", "T10"]:
            continue

        loc = info["chs"][pick]["loc"][:3]

        # Skip channels with missing coordinates
        if np.allclose(loc, 0):
            continue

        positions.append(loc)
        valid_picks.append(pick)

    positions = np.array(positions)

    # Remove overlapping channel positions
    _, unique_indices = np.unique(
        np.round(positions, decimals=6),
        axis=0,
        return_index=True
    )

    valid_picks = [valid_picks[i] for i in sorted(unique_indices)]

    # Reduce band power and info to valid channels only
    reduced_band_power = band_power[valid_picks]
    reduced_info = mne.pick_info(info, sel=valid_picks)

    fig, ax = plt.subplots(figsize=figsize)

    im, _ = mne.viz.plot_topomap(
        reduced_band_power,
        reduced_info,
        axes=ax,
        show=False,
        extrapolate="local",
        contours=5,
        cmap="RdBu_r",
    )

    ax.set_title(f"{band_name} Band Topomap", fontsize=12)

    cbar = fig.colorbar(im, ax=ax, shrink=0.75)
    cbar.set_label("Power", rotation=270, labelpad=15)

    return fig