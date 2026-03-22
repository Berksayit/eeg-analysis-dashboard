import numpy as np


def compute_band_power(psds, freqs, low_freq, high_freq):
    band_mask = (freqs >= low_freq) & (freqs <= high_freq)
    band_power = np.mean(psds[:, band_mask], axis=1)
    return band_power

def compute_delta_power(psds, freqs):
    return compute_band_power(psds, freqs, 1.0, 4.0)


def compute_alpha_power(psds, freqs):
    return compute_band_power(psds, freqs, 8.0, 12.0)


def compute_beta_power(psds, freqs):
    return compute_band_power(psds, freqs, 13.0, 30.0)


def compute_theta_power(psds, freqs):
    return compute_band_power(psds, freqs, 4.0, 8.0)

def compute_gamma_power(psds, freqs):
    return compute_band_power(psds, freqs, 30.0, 45.0)
