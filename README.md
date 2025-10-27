# P2P_WebApp — Peer-to-Peer File Sharing (Local & Hosted)

**Project type:** Computer Networks / Web App  
**Author:** Narendra Simha Pampati  
**Repo:** `P2P_WebApp`

---

## 1. Project Overview

This project converts a simple P2P file sharing system into a web-accessible, local-network file sharing application.  
- The app runs on a host machine (your laptop) and exposes a website that any device on the same local network (Wi-Fi) can open.  
- Devices can upload files from their browser to the host's `shared_files` folder and download files hosted there.  
- Optionally the app can be deployed online (Render or similar) so remote friends can access it.

Purpose: demonstrate sockets, HTTP file serving, and a lightweight web UI for peer-to-peer-ish file exchange on LAN.

---

## 2. Key Features

- Upload files via browser (mobile/desktop)
- Download files via browser
- Works across devices on the same Wi-Fi using the host's LAN IP
- Simple HTML/CSS UI for uploads and listing files
- Can be hosted publicly (Render) or shared temporarily using `ngrok`

---

## 3. Technologies & Libraries

- **Python 3.14+**  
- **Flask** — web framework for upload/download routes and templating  
- **Werkzeug** — for `secure_filename` (included with Flask)  
- **gunicorn** — WSGI server (recommended for deployment)  
- Standard libs: `os`, `json`, `socket` (for earlier P2P code), etc.

---

## 4. Project Structure

P2P_WebApp/
├─ app.py # Flask app (routes: /, /upload, /download/<file>)
├─ requirements.txt # Python dependencies
├─ templates/
│ ├─ index.html # Frontend upload/download UI
├─ shared_files/ # Folder where uploaded files are stored
└─ README.md

yaml
Copy code

---

## 5. Implementation Details (how it works)

1. **Flask server**
   - Exposes `GET /` — shows file list and upload form.
   - `POST /upload` — receives file, sanitizes filename with `secure_filename`, saves into `shared_files/`.
   - `GET /download/<filename>` — serves files using `send_from_directory(..., as_attachment=True)`.

2. **LAN visibility**
   - Flask is started with `host='0.0.0.0'` so it listens on all interfaces. The host machine's LAN IP (e.g., `192.168.x.y`) can be used from other devices on the same Wi-Fi.

3. **Deployment**
   - For local production-style run: use `gunicorn --bind 0.0.0.0:$PORT app:app`.
   - For free online hosting (Render): configure start command and set the app to use `os.environ["PORT"]` if needed.

---

## 6. How to run locally (development)

> From inside the project folder:

```bash
# create & activate virtualenv (macOS / Linux)
python3 -m venv venv
source venv/bin/activate

# upgrade pip and install deps
python -m pip install --upgrade pip
pip install -r requirements.txt

# run dev server (works only while terminal is open)
python app.py
