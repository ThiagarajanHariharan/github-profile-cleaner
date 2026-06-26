# app.py
import os
import io
import re
import zipfile
import ast
import requests
from flask import Flask, jsonify, request, send_from_directory, render_template
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright
from portfolio_templates import TEMPLATES

# Load environment variables
load_dotenv()
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GITHUB_USERNAME = os.getenv("GITHUB_USERNAME")

app = Flask(__name__, static_folder='static', template_folder='templates')

# Check credentials
if not GITHUB_TOKEN or not GITHUB_USERNAME:
    print("WARNING: GITHUB_TOKEN or GITHUB_USERNAME not set in .env!")

HEADERS = {
    "Authorization": f"token {GITHUB_TOKEN}",
    "Accept": "application/vnd.github.v3+json"
}

# Ensure screenshot and output directories exist
os.makedirs("static/screenshots", exist_ok=True)
os.makedirs("dist/screenshots", exist_ok=True)

# Helper: Fetch details from GitHub API
def github_api_get(endpoint):
    url = f"https://api.github.com/{endpoint.lstrip('/')}"
    response = requests.get(url, headers=HEADERS)
    if response.status_code != 200:
        return None, response.status_code
    return response.json(), 200

# Helper: Check code for secrets and syntax
def scan_zipball_contents(zip_content):
    results = {
        "secrets": [],
        "errors": [],
        "total_files": 0,
        "languages": {}
    }
    
    # Secret Scanning Regex Patterns
    regexes = {
        "AWS Access Key ID": r"(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA)[A-Z0-9]{16}",
        "GitHub Personal Access Token": r"ghp_[A-Za-z0-9_]{36,251}",
        "Generic Secret/API Key": r"(?:api[-_]?key|secret|token|password|passwd|auth)\s*[:=]\s*['\"][a-zA-Z0-9_\-\.\+\=\/]{16,}['\"]",
        "Slack Webhook": r"https://hooks.slack.com/services/T[A-Z0-9]{8}/B[A-Z0-9]{8}/[A-Za-z0-9]{24}",
        "Private Key": r"-----BEGIN [A-Z ]+ PRIVATE KEY-----"
    }

    try:
        with zipfile.ZipFile(io.BytesIO(zip_content)) as z:
            for file_info in z.infolist():
                if file_info.is_dir():
                    continue
                
                # Get relative file path
                parts = file_info.filename.split('/')
                # Remove the top-level repo-commit hash folder from zip
                rel_path = "/".join(parts[1:]) if len(parts) > 1 else file_info.filename
                
                # Ignore common configuration/lock/asset files for scans
                if any(x in rel_path.lower() for x in ["node_modules", "package-lock.json", ".git", "yarn.lock", "dist", "build", "jpg", "png", "gif", "ico", "pdf", "zip"]):
                    continue
                
                results["total_files"] += 1
                
                # Read content
                try:
                    with z.open(file_info) as f:
                        file_data = f.read()
                        
                    # Handle text files
                    text_content = file_data.decode('utf-8', errors='ignore')
                except Exception as e:
                    # Skip binary files that can't be decoded
                    continue
                
                # Detect language count
                ext = os.path.splitext(rel_path)[1].lower()
                if ext:
                    results["languages"][ext] = results["languages"].get(ext, 0) + 1

                # 1. Scan for Secrets
                for name, regex in regexes.items():
                    # For generic secrets, we perform case-insensitive match
                    flags = re.IGNORECASE if "Generic" in name else 0
                    matches = re.finditer(regex, text_content, flags)
                    for match in matches:
                        # Obfuscate secret for safety
                        matched_str = match.group(0)
                        
                        # Don't flag the developer token we are currently using
                        if GITHUB_TOKEN and GITHUB_TOKEN in matched_str:
                            continue
                            
                        # Obfuscation: keep first 4 and last 4, middle becomes asterisks
                        obfuscated = matched_str
                        if len(matched_str) > 8:
                            obfuscated = matched_str[:4] + "*" * (len(matched_str) - 8) + matched_str[-4:]
                        else:
                            obfuscated = "****"
                            
                        # Extract a snippet around the match
                        start = max(0, match.start() - 30)
                        end = min(len(text_content), match.end() + 30)
                        snippet = text_content[start:end].replace('\n', ' ').strip()
                        
                        results["secrets"].append({
                            "file": rel_path,
                            "type": name,
                            "line": text_content.count('\n', 0, match.start()) + 1,
                            "snippet": f"...{snippet}...",
                            "value": obfuscated
                        })
                
                # 2. Basic Python Syntax Linting
                if ext == ".py":
                    try:
                        ast.parse(text_content)
                    except SyntaxError as se:
                        results["errors"].append({
                            "file": rel_path,
                            "line": se.lineno,
                            "error": f"Python Syntax Error: {se.msg}"
                        })
                        
    except Exception as e:
        results["errors"].append({
            "file": "ZIP Archive",
            "line": 0,
            "error": f"Failed to unzip/read repository contents: {str(e)}"
        })

    return results

@app.route('/')
def index():
    return render_template('index.html')

# Endpoint: Fetch all repos
@app.route('/api/repos')
def get_repos():
    repos, status_code = github_api_get(f"users/{GITHUB_USERNAME}/repos")
    if status_code != 200:
        return jsonify({
            "success": False, 
            "message": f"GitHub API returned error status {status_code}"
        }), status_code
    
    # Process repo data to return only what we need
    processed_repos = []
    for r in repos:
        # Check if local screenshot exists
        screenshot_path = f"static/screenshots/{r['name']}.png"
        has_screenshot = os.path.exists(screenshot_path)
        
        processed_repos.append({
            "name": r["name"],
            "description": r["description"] or "No description provided.",
            "language": r["language"] or "Unknown",
            "stars": r["stargazers_count"],
            "forks": r["forks_count"],
            "url": r["html_url"],
            "homepage": r["homepage"],
            "default_branch": r["default_branch"],
            "has_screenshot": has_screenshot,
            "screenshot_url": f"/static/screenshots/{r['name']}.png" if has_screenshot else None
        })
        
    return jsonify({
        "success": True,
        "username": GITHUB_USERNAME,
        "repos": processed_repos
    })

# Endpoint: Fetch README content
@app.route('/api/readme/<repo>')
def get_readme(repo):
    # GitHub contents API to fetch README
    url_endpoint = f"repos/{GITHUB_USERNAME}/{repo}/readme"
    readme_data, status_code = github_api_get(url_endpoint)
    
    if status_code != 200:
        return jsonify({
            "success": False, 
            "message": "README not found or API error. You can create a new README."
        }), 404
        
    # Content is base64 encoded
    import base64
    try:
        content_decoded = base64.b64decode(readme_data["content"]).decode('utf-8')
    except Exception as e:
        return jsonify({
            "success": False, 
            "message": f"Failed to decode README: {str(e)}"
        }), 500
        
    return jsonify({
        "success": True,
        "content": content_decoded,
        "sha": readme_data["sha"], # Need this to update/commit
        "path": readme_data["path"]
    })

# Endpoint: Commit README update
@app.route('/api/readme/<repo>', methods=['POST'])
def update_readme(repo):
    data = request.json
    content = data.get("content")
    sha = data.get("sha") # If editing
    message = data.get("message", "docs: update README.md via GitHub Cleaner Suite")
    
    if not content:
        return jsonify({"success": False, "message": "Content is required"}), 400
        
    # Prepare payload
    import base64
    content_bytes = content.encode('utf-8')
    content_b64 = base64.b64encode(content_bytes).decode('utf-8')
    
    payload = {
        "message": message,
        "content": content_b64,
        "branch": "main" # We can default to main or first fetch the default branch
    }
    if sha:
        payload["sha"] = sha
        
    # First, let's find the default branch or check if sha matches
    # We write directly to path README.md
    url = f"https://api.github.com/repos/{GITHUB_USERNAME}/{repo}/contents/README.md"
    
    # Perform PUT request to commit
    response = requests.put(url, headers=HEADERS, json=payload)
    if response.status_code in [200, 201]:
        res_json = response.json()
        return jsonify({
            "success": True,
            "message": "README.md updated and committed successfully!",
            "sha": res_json["content"]["sha"]
        })
    else:
        return jsonify({
            "success": False,
            "message": f"Failed to commit README: {response.status_code} - {response.text}"
        }), response.status_code

# Endpoint: Scan repo code for secrets & error checks
@app.route('/api/scan/<repo>', methods=['POST'])
def scan_repo(repo):
    # Get the repository details first to find the default branch
    repo_info, r_status = github_api_get(f"repos/{GITHUB_USERNAME}/{repo}")
    if r_status != 200:
        return jsonify({"success": False, "message": "Failed to fetch repository metadata."}), r_status
        
    default_branch = repo_info.get("default_branch", "main")
    
    # Download ZIP archive
    zip_url = f"https://api.github.com/repos/{GITHUB_USERNAME}/{repo}/zipball/{default_branch}"
    response = requests.get(zip_url, headers=HEADERS)
    
    if response.status_code != 200:
        return jsonify({
            "success": False, 
            "message": f"Failed to download repository zipball: status {response.status_code}"
        }), response.status_code
        
    # Scan Zip content
    scan_results = scan_zipball_contents(response.content)
    
    return jsonify({
        "success": True,
        "repo": repo,
        "total_files": scan_results["total_files"],
        "languages": scan_results["languages"],
        "secrets": scan_results["secrets"],
        "errors": scan_results["errors"]
    })

# Endpoint: Capture screenshot of live site
@app.route('/api/screenshot', methods=['POST'])
def take_screenshot():
    data = request.json
    url = data.get("url")
    repo = data.get("repo")
    
    if not url or not repo:
        return jsonify({"success": False, "message": "URL and Repo Name are required"}), 400
        
    # Normalize URL
    if not url.startswith("http://") and not url.startswith("https://"):
        url = "https://" + url
        
    try:
        screenshot_filename = f"{repo}.png"
        screenshot_path = os.path.join("static/screenshots", screenshot_filename)
        
        with sync_playwright() as p:
            # Launch browser
            browser = p.chromium.launch(headless=True)
            page = browser.new_page(viewport={"width": 1280, "height": 800})
            
            # Go to URL
            page.goto(url, wait_until="networkidle", timeout=20000)
            
            # Allow some dynamic assets to load
            page.wait_for_timeout(2000)
            
            # Take screenshot
            page.screenshot(path=screenshot_path)
            browser.close()
            
        return jsonify({
            "success": True,
            "message": f"Screenshot captured successfully!",
            "screenshot_url": f"/static/screenshots/{screenshot_filename}"
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "message": f"Failed to capture screenshot: {str(e)}"
        }), 500

# Endpoint: Generate Portfolio Site
@app.route('/api/portfolio/generate', methods=['POST'])
def generate_portfolio():
    data = request.json
    selected_repos = data.get("repos", [])
    theme = data.get("theme", "glassmorphic")
    name = data.get("name", GITHUB_USERNAME)
    bio = data.get("bio", "A passionate developer building the future.")
    logo_text = data.get("logo_text", name.upper())
    
    if theme not in TEMPLATES:
        return jsonify({"success": False, "message": f"Theme '{theme}' not supported."}), 400
        
    # Get details for selected repos
    repos_list = []
    
    # We can query all repos and filter
    repos_data, status_code = github_api_get(f"users/{GITHUB_USERNAME}/repos")
    if status_code != 200:
        return jsonify({"success": False, "message": "Failed to fetch user repository metadata from GitHub"}), 500
        
    # Process and build HTML blocks
    project_cards = []
    
    for r in repos_data:
        if r["name"] not in selected_repos:
            continue
            
        repo_name = r["name"]
        description = r["description"] or "No description provided."
        lang = r["language"] or "Code"
        stars = r["stargazers_count"]
        html_url = r["html_url"]
        homepage = r["homepage"] or ""
        
        # Check screenshot
        local_screenshot = f"static/screenshots/{repo_name}.png"
        image_html = ""
        
        # In generated portfolio, we reference screenshots/repo_name.png
        dist_screenshot_dir = "dist/screenshots"
        os.makedirs(dist_screenshot_dir, exist_ok=True)
        
        if os.path.exists(local_screenshot):
            # Copy screenshot to dist/screenshots
            import shutil
            shutil.copy(local_screenshot, os.path.join(dist_screenshot_dir, f"{repo_name}.png"))
            image_html = f'<img src="screenshots/{repo_name}.png" alt="{repo_name}" class="project-img">'
        else:
            image_html = f'<div class="project-img-placeholder">{repo_name[0].upper()}</div>'
            
        # Compile tags (e.g. language)
        tags_html = f'<span class="project-tag">{lang}</span>'
        if stars > 0:
            tags_html += f'<span class="project-tag">★ {stars}</span>'
            
        # Compile links
        links_html = f'<a href="{html_url}" target="_blank" class="project-link">'
        links_html += '<svg viewBox="0 0 24 24"><path d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z"/></svg> GitHub</a>'
        
        if homepage:
            links_html += f'<a href="{homepage}" target="_blank" class="project-link">'
            links_html += '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="width:14px;height:14px;"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path><polyline points="15 3 21 3 21 9"></polyline><line x1="10" y1="14" x2="21" y2="3"></line></svg> Live Demo</a>'
            
        # Card block HTML
        card_html = f"""
        <div class="project-card">
            <div class="project-img-container">
                {image_html}
            </div>
            <div class="project-content">
                <h3 class="project-title">{repo_name}</h3>
                <p class="project-desc">{description}</p>
                <div class="project-tags">
                    {tags_html}
                </div>
                <div class="project-links">
                    {links_html}
                </div>
            </div>
        </div>
        """
        project_cards.append(card_html)
        
    # Get user avatar
    avatar_url = f"https://github.com/{GITHUB_USERNAME}.png"
    
    # Compile template
    import datetime
    template_html = TEMPLATES[theme]["html"]
    portfolio_html = template_html.format(
        name=name,
        bio=bio,
        logo_text=logo_text,
        username=GITHUB_USERNAME,
        avatar_url=avatar_url,
        project_cards="\n".join(project_cards),
        year=datetime.datetime.now().year
    )
    
    # Save portfolio site to dist/index.html
    os.makedirs("dist", exist_ok=True)
    portfolio_file = os.path.join("dist", "index.html")
    with open(portfolio_file, "w", encoding="utf-8") as f:
        f.write(portfolio_html)
        
    return jsonify({
        "success": True,
        "message": f"Portfolio site generated successfully in the 'dist' folder!",
        "preview_url": "/dist/index.html"
    })

# Serve generated portfolio file locally for preview
@app.route('/dist/<path:filename>')
def serve_dist(filename):
    return send_from_directory('dist', filename)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
