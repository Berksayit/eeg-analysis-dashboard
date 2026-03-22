import mne


def pick_eeg_and_eog(raw):
    raw_selected = raw.copy()
    raw_selected.pick_types(meg=False, eeg=True, eog=True)
    return raw_selected


def apply_bandpass_filter(raw, l_freq=1.0, h_freq=40.0):
    raw_filtered = raw.copy()
    raw_filtered.filter(l_freq=l_freq, h_freq=h_freq, verbose=False)
    return raw_filtered


def apply_notch_filter(raw, freqs=50):
    raw_notched = raw.copy()
    raw_notched.notch_filter(freqs=freqs, verbose=False)
    return raw_notched


def preprocess_basic(raw, l_freq=1.0, h_freq=40.0, notch_freq=50):
    processed = pick_eeg_and_eog(raw)
    processed = apply_bandpass_filter(processed, l_freq=l_freq, h_freq=h_freq)
    processed = apply_notch_filter(processed, freqs=notch_freq)
    return processed