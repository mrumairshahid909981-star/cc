"""
generate_qr.py
--------------
Generates a QR code image that points to a URL.
Scanning the QR code with a phone camera opens that URL in the browser,
which then plays the audio (play_audio.html handles that part).

USAGE:
    python generate_qr.py "https://your-hosted-link.com/play_audio.html"

This will create qr_code.png in the same folder.

NOTE: QR codes can only store text/URLs, not actual audio data.
So you must first host play_audio.html somewhere public (see README.md
for free hosting options), then pass that URL to this script.
"""

import sys
import qrcode


def generate_qr(url: str, output_path: str = "qr_code.png"):
    qr = qrcode.QRCode(
        version=None,  # auto-size
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(output_path)
    print(f"QR code saved to: {output_path}")
    print(f"Encoded URL: {url}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python generate_qr.py <url>")
        sys.exit(1)

    url = sys.argv[1]
    generate_qr(url)
