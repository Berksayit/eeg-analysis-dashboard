import io
import tempfile
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader


def _save_fig_to_temp_png(fig):
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".png")
    fig.savefig(temp_file.name, format="png", dpi=200, bbox_inches="tight")
    temp_file.close()
    return temp_file.name


def build_pdf_report(
    channel_count,
    sfreq,
    duration,
    fig_raw=None,
    fig_filtered=None,
    fig_psd=None,
    fig_alpha=None,
    fig_beta=None,
    fig_alpha_topomap=None,
    fig_beta_topomap=None,
):
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    # Başlık sayfası
    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, height - 50, "EEG Analysis Report")

    c.setFont("Helvetica", 11)
    c.drawString(50, height - 90, f"Channel count: {channel_count}")
    c.drawString(50, height - 110, f"Sampling frequency: {sfreq:.2f} Hz")
    c.drawString(50, height - 130, f"Duration: {duration:.2f} s")

    c.setFont("Helvetica-Oblique", 10)
    c.drawString(50, height - 170, "This report was generated automatically by the EEG Analyzer app.")
    c.showPage()

    figures = [
        ("Raw EEG Signal", fig_raw),
        ("Filtered EEG Signal", fig_filtered),
        ("Power Spectrum", fig_psd),
        ("Alpha Band Power", fig_alpha),
        ("Beta Band Power", fig_beta),
        ("Alpha Topomap", fig_alpha_topomap),
        ("Beta Topomap", fig_beta_topomap),
    ]

    for title, fig in figures:
        if fig is None:
            continue

        img_path = _save_fig_to_temp_png(fig)

        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, height - 40, title)

        img = ImageReader(img_path)

        c.drawImage(
            img,
            50,
            height - 560,
            width=500,
            height=500,
            preserveAspectRatio=True,
            mask="auto",
        )

        c.showPage()

    c.save()
    buffer.seek(0)
    return buffer