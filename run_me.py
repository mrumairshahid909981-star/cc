"""
run_me.py
---------
Run this in VS Code (or any terminal). It will:

  1. Start a local web server that serves play_audio.html
  2. Detect your computer's local network IP address
  3. Generate a QR code pointing to that address
  4. Open the QR code image so you can scan it

IMPORTANT: Your phone must be connected to the SAME Wi-Fi network
as this computer for scanning to work. This does NOT work over
mobile data, and does NOT work if you're on a different network.

USAGE:
    python run_me.py

Then scan the QR code (qr_code.png, opened automatically) with your
phone's camera. It'll open a page with a "Play Sound" button.

Press Ctrl+C in the terminal to stop the server when you're done.
"""

import http.server
import socketserver
import socket
import threading
import webbrowser
import qrcode
import os

PORT = 8000
HTML_FILE = "play_audio.html"


def get_local_ip():
    """Find this machine's local network IP (e.g. 192.168.x.x)."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # Doesn't actually send data, just used to find the right interface
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    except Exception:
        ip = "127.0.0.1"
    finally:
        s.close()
    return ip


def start_server():
    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("0.0.0.0", PORT), handler) as httpd:
        httpd.serve_forever()


def main():
    if not os.path.exists(HTML_FILE):
        print(f"ERROR: {HTML_FILE} not found in this folder.")
        print("Make sure run_me.py and play_audio.html are in the same directory.")
        return

    local_ip = get_local_ip()
    url = f"http://{local_ip}:{PORT}/{HTML_FILE}"

    # Generate QR code pointing to the local server
    qr = qrcode.QRCode(border=4, box_size=10)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save("qr_code.png")

    print("=" * 50)
    print(f"Server running at: {url}")
    print(f"QR code saved to:  qr_code.png")
    print("Scan it with your phone (same Wi-Fi network!)")
    print("Press Ctrl+C to stop.")
    print("=" * 50)

    # Open the QR code image on this computer so you can see/scan it
    webbrowser.open("qr_code.png")

    # Start the web server (runs until Ctrl+C)
    server_thread = threading.Thread(target=start_server, daemon=True)
    server_thread.start()

    try:
        while True:
            pass
    except KeyboardInterrupt:
        print("\nServer stopped.")


if __name__ == "__main__":
    main()
