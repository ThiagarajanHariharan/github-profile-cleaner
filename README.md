# GitHub Profile Cleaner

A Flask-based toolkit to clean up and improve your GitHub profile repositories from one dashboard.

## Features

- View repository metrics and status in a single UI
- Scan repositories for potential secrets and Python syntax errors
- Edit and commit `README.md` files directly to GitHub
- Capture screenshots of deployed projects for showcase cards
- Generate a static developer portfolio site in the `dist/` folder

## Tech Stack

- Python + Flask
- GitHub REST API
- Playwright (for screenshot capture)
- HTML/CSS/JavaScript frontend

## Prerequisites

- Python 3.10+
- A GitHub personal access token with repo permissions

## Setup

1. Clone the repository and move into it:
   ```bash
   git clone <your-repo-url>
   cd github-profile-cleaner
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Install Playwright browser binaries:
   ```bash
   python -m playwright install chromium
   ```
5. Create a `.env` file in the project root:
   ```env
   GITHUB_TOKEN=your_github_token
   GITHUB_USERNAME=your_github_username
   ```

## Run Locally

```bash
python app.py
```

Open: `http://localhost:5000`

## Project Structure

```text
.
├── app.py
├── portfolio_templates.py
├── requirements.txt
├── static/
│   ├── css/
│   └── js/
└── templates/
```

## Notes

- Screenshots are saved under `static/screenshots/`.
- Generated portfolio files are saved under `dist/`.
- The app warns on startup if `GITHUB_TOKEN` or `GITHUB_USERNAME` is missing.
