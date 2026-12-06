# MEMORIA

An immersive, private 3D personal memory gallery built with Flask, SQLite, Three.js, and Pillow.

## Local setup

```bash
cd /Users/rakin/memoria
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/seed_demo.py
python scripts/create_admin.py
python app.py
```

Open http://127.0.0.1:5000. Three.js loads from jsDelivr. The server is intentionally bound to localhost.

## Usage

- Drag the gallery to explore; use the mouse wheel or controls to zoom.
- Click a photograph to open its story.
- Press Escape to close details.
- Visit `/admin` to upload, edit, and delete memories.
- Private memories require an authenticated admin session.

## Backup

```bash
python scripts/backup.py
```

Backups are placed in `backups/` with a timestamp and include the SQLite database and both upload folders.
