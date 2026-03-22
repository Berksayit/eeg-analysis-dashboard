import numpy as np


def compute_psd(raw, fmin=1.0, fmax=40.0, method="welch"):
    """
    Computes the Power Spectral Density (PSD) of EEG data.

    Parameters
    ----------
    raw : mne.io.Raw
        MNE Raw object containing EEG data.
    fmin : float
        Minimum frequency (Hz).
    fmax : float
        Maximum frequency (Hz).
    method : str
        PSD estimation method (default: "welch").

    Returns
    -------
    psds : np.ndarray
        Power values with shape (n_channels, n_frequencies).
    freqs : np.ndarray
        Frequency axis corresponding to the PSD values.
    """
    spectrum = raw.compute_psd(method=method, fmin=fmin, fmax=fmax)
    psds, freqs = spectrum.get_data(return_freqs=True)

    return psds, freqs


def compute_mean_psd(psds):
    """
    Computes the average PSD across all channels.

    Parameters
    ----------
    psds : np.ndarray
        Power spectral density values (channels x frequencies).

    Returns
    -------
    np.ndarray
        Mean PSD across channels.
    """
    return np.mean(psds, axis=0)


def compute_channel_psd(psds, channel_index):
    """
    Returns the PSD of a specific channel.

    Parameters
    ----------
    psds : np.ndarray
        Power spectral density values.
    channel_index : int
        Index of the channel.

    Returns
    -------
    np.ndarray
        PSD values for the selected channel.
    """
    return psds[channel_index]