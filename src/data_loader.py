import tempfile
from pathlib import Path

import mne


def _clean_channel_names(raw):
    """
    Cleans EEG channel names to improve compatibility with standard montages.

    This is especially useful for EDF files whose channel labels may contain
    prefixes such as 'EEG ' or non-standard capitalization.
    """
    rename_dict = {}

    for ch in raw.ch_names:
        clean_name = ch.strip()

        if clean_name.upper().startswith("EEG "):
            clean_name = clean_name[4:]

        clean_name = clean_name.replace(".", "")
        clean_name = clean_name.upper()

        clean_name = clean_name.replace("FP", "Fp")
        clean_name = clean_name.replace("AF", "Af")
        clean_name = clean_name.replace("FC", "Fc")
        clean_name = clean_name.replace("CP", "Cp")
        clean_name = clean_name.replace("PO", "Po")
        clean_name = clean_name.replace("TP", "Tp")
        clean_name = clean_name.replace("FT", "Ft")
        clean_name = clean_name.replace("CZ", "Cz")
        clean_name = clean_name.replace("FZ", "Fz")
        clean_name = clean_name.replace("PZ", "Pz")
        clean_name = clean_name.replace("OZ", "Oz")

        rename_dict[ch] = clean_name

    raw.rename_channels(rename_dict)
    return raw


def _try_set_standard_montage(raw):
    """
    Attempts to assign a standard BioSemi 64 montage to the EEG recording.

    This improves compatibility with topographic visualization for EDF files.
    If montage assignment fails, the original Raw object is returned unchanged.
    """
    try:
        raw = _clean_channel_names(raw)
        montage = mne.channels.make_standard_montage("biosemi64")
        raw.set_montage(montage, match_case=False, on_missing="ignore")
    except Exception as e:
        print("Montage could not be assigned:", e)

    return raw


def load_uploaded_file(uploaded_file):
    """
    Loads an uploaded EEG file (.fif or .edf) into an MNE Raw object.

    Supported formats:
    - .fif
    - .edf
    """
    suffix = Path(uploaded_file.name).suffix.lower()

    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp_file:
        tmp_file.write(uploaded_file.read())
        tmp_path = tmp_file.name

    if suffix == ".fif":
        raw = mne.io.read_raw_fif(tmp_path, preload=True, verbose=False)

    elif suffix == ".edf":
        raw = mne.io.read_raw_edf(tmp_path, preload=True, verbose=False)
        raw = _try_set_standard_montage(raw)

    else:
        raise ValueError("Unsupported file format. Please upload a .fif or .edf file.")

    raw.pick_types(meg=False, eeg=True, eog=True)

    return raw