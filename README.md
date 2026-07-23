# QR Code → Play Audio

## Important: how QR codes actually work
A QR code can only store **text** (usually a URL) — it cannot store audio
directly (there's not enough room). So the setup is:

1. `play_audio.html` — a self-contained webpage with your `chacah.mp3`
   embedded inside it. When opened, it plays the sound.
2. You **host** that HTML file somewhere public, so it has a real URL.
3. `generate_qr.py` — turns that URL into a QR code. Scanning the QR
   code opens the page in a phone's browser, which plays the audio.

## Steps

### 1. Host `play_audio.html`
Pick any of these free options:
- **Netlify Drop**: go to https://app.netlify.com/drop and drag the
  `play_audio.html` file in. It gives you an instant public URL.
- **GitHub Pages**: create a repo, upload the file, enable Pages in
  repo settings.
- **Google Drive**: upload it, set sharing to "Anyone with the link,"
  but note Drive links open a preview page rather than running the
  HTML directly — Netlify Drop is simpler for this.

### 2. Generate the QR code
Once you have the hosted URL (e.g. `https://yoursite.netlify.app/play_audio.html`):

```bash
python generate_qr.py "https://yoursite.netlify.app/play_audio.html"
```

This creates `qr_code.png`. Print it or display it — anyone who scans
it with a phone camera will be taken to the page, and can tap the
"Play Sound" button to hear the audio. (Most mobile browsers block
audio from auto-playing without a tap, so the button is the reliable
way to trigger it.)

### 3. Test it
Open the hosted URL yourself first to confirm the audio plays before
sharing the QR code.

## Files in this folder
- `play_audio.html` — the webpage with your audio embedded
- `generate_qr.py` — script to create the QR code from a URL
- `chacah.mp3` — your original audio file
