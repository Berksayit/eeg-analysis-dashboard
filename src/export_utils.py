import io
import pandas as pd


def figure_to_png_bytes(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=200, bbox_inches="tight")
    buf.seek(0)
    return buf


def bandpower_to_csv_bytes(channel_names, band_power, band_name="Band"):
    df = pd.DataFrame({
        "Channel": channel_names,
        f"{band_name}_Power": band_power
    })
    return df.to_csv(index=False).encode("utf-8")