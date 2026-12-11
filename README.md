# SipSafe Python (Flask) Website

This is a Python-powered SipSafe campus water-hygiene awareness website.

## Pages
Home, Awareness, Hygiene Check, Report, Dashboard.

## Run on Windows / VS Code
1. Extract the ZIP and open the folder in VS Code.
2. Open Terminal → New Terminal.
3. (Recommended) Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   ```
4. Install Flask:
   ```powershell
   pip install -r requirements.txt
   ```
5. Run:
   ```powershell
   python app.py
   ```
6. Open http://127.0.0.1:5000 in your browser.

## Data and limitations
Reports are stored in a local SQLite database (`sipsafe.db`) on the computer running Flask. This is a demo: it has no authentication, does not notify campus staff, and does not synchronize across devices. The checklist is observational and cannot establish water safety; appropriate water testing is required.

## Structure
- `app.py`: Flask routes and SQLite operations
- `templates/`: Jinja2 HTML templates
- `static/styles.css`: shared responsive design
- `requirements.txt`: dependency list
