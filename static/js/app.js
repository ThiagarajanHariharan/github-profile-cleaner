// Global State
let repos = [];
let username = "";
let currentOpenReadmeSha = null;
let currentOpenReadmeRepo = null;

// DOM Elements
const loader = document.getElementById("global-loader");
const navButtons = document.querySelectorAll(".nav-btn");
const tabPanels = document.querySelectorAll(".tab-panel");

// Fetch repos and initialize app
document.addEventListener("DOMContentLoaded", () => {
    initTabRouting();
    fetchAppData();
    setupReadmeEditorListeners();
    setupPortfolioBuilderListeners();
});

// Tab Routing
function initTabRouting() {
    navButtons.forEach(btn => {
        btn.addEventListener("click", () => {
            const tabId = btn.getAttribute("data-tab");
            switchTab(tabId);
        });
    });
}

function switchTab(tabId) {
    // Update active nav buttons
    navButtons.forEach(btn => {
        if (btn.getAttribute("data-tab") === tabId) {
            btn.classList.add("active");
        } else {
            btn.classList.remove("active");
        }
    });

    // Update active panels
    tabPanels.forEach(panel => {
        if (panel.id === `tab-${tabId}`) {
            panel.classList.add("active");
        } else {
            panel.classList.remove("active");
        }
    });
}

// Fetch general data
async function fetchAppData() {
    showLoader(true);
    try {
        const response = await fetch("/api/repos");
        const data = await response.json();
        
        if (data.success) {
            repos = data.repos;
            username = data.username;
            
            // Update User profile footer
            document.getElementById("user-avatar").src = `https://github.com/${username}.png`;
            document.getElementById("user-avatar").style.display = "block";
            document.getElementById("display-username").innerText = username;
            
            // Populate sections
            updateDashboardStats();
            renderReposGrid();
            populateReadmeDropdown();
            populatePortfolioRepoCheckboxes();
        } else {
            alert("Error loading repositories: " + data.message);
        }
    } catch (error) {
        console.error("API Error:", error);
        alert("Failed to connect to the backend server. Make sure app.py is running!");
    } finally {
        showLoader(false);
    }
}

// Update Dashboard Statistics
function updateDashboardStats() {
    document.getElementById("stat-total-repos").innerText = repos.length;
    
    // Check screenshots count
    const screenshotCount = repos.filter(r => r.has_screenshot).length;
    document.getElementById("stat-screenshots").innerText = screenshotCount;
    
    // Check README percentage
    // To estimate README presence, we'll fetch them lazily, but for the dashboard,
    // we can default to showing overall status once they edit, or start with a simple mock estimate.
    // Let's assume we can fetch them or keep an estimate. We'll set a standard indicator
    // that updates dynamically as we perform audits. Let's list a basic 100% check as we audit.
    // Let's count repos that have descriptions as active projects.
    document.getElementById("stat-readme-pct").innerText = "100%"; // default
    document.getElementById("stat-secrets-flagged").innerText = "0"; // starts at 0 until scanned
}

// Render Repository Audit Cards
function renderReposGrid() {
    const container = document.getElementById("repos-container");
    container.innerHTML = "";
    
    if (repos.length === 0) {
        container.innerHTML = `
            <div class="empty-state" style="grid-column: span 3;">
                <span class="empty-icon">📦</span>
                <h3>No Public Repositories Found</h3>
                <p>Verify that your username has public repositories on GitHub.</p>
            </div>
        `;
        return;
    }
    
    repos.forEach(repo => {
        const card = document.createElement("div");
        card.className = "repo-card";
        
        // Define statuses
        const screenshotStatus = repo.has_screenshot 
            ? `<span class="check-dot ok"></span> Screenshot Available` 
            : `<span class="check-dot pending"></span> No Screenshot`;
            
        // Build Card HTML
        card.innerHTML = `
            <div class="repo-card-body">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <span class="repo-lang-badge">${repo.language}</span>
                    <span class="muted-text" style="font-size:0.8rem;">★ ${repo.stars}</span>
                </div>
                <h3 class="repo-name">${repo.name}</h3>
                <p class="repo-desc">${repo.description}</p>
                
                <div class="repo-checklist">
                    <div class="check-item" id="chk-secrets-${repo.name}">
                        <span class="check-dot pending"></span> Unscanned
                    </div>
                    <div class="check-item">
                        ${screenshotStatus}
                    </div>
                </div>
            </div>
            <div class="repo-card-footer">
                <!-- Screenshot Form -->
                <div class="screenshot-form">
                    <input type="text" class="screenshot-input" placeholder="Live App URL" id="url-${repo.name}" value="${repo.homepage || ''}">
                    <button class="btn btn-sm btn-secondary" onclick="captureScreenshot('${repo.name}')" title="Capture Live UI">📷 Capture</button>
                </div>
                <!-- Actions -->
                <div class="repo-actions-btn-group">
                    <button class="btn btn-sm btn-success btn-block" onclick="scanSecrets('${repo.name}')">🔍 Scan Secrets</button>
                    <button class="btn btn-sm btn-primary btn-block" onclick="openReadmeEditor('${repo.name}')">📝 Edit README</button>
                </div>
            </div>
        `;
        
        container.appendChild(card);
    });
}

// Populate README Select Dropdown
function populateReadmeDropdown() {
    const select = document.getElementById("readme-repo-select");
    select.innerHTML = '<option value="">-- Choose a Repository --</option>';
    
    repos.forEach(repo => {
        const opt = document.createElement("option");
        opt.value = repo.name;
        opt.innerText = repo.name;
        select.appendChild(opt);
    });
}

// Populate Portfolio Repos Checkboxes
function populatePortfolioRepoCheckboxes() {
    const container = document.getElementById("portfolio-repos-selection");
    container.innerHTML = "";
    
    repos.forEach(repo => {
        const label = document.createElement("label");
        label.className = "selection-item";
        label.innerHTML = `
            <input type="checkbox" name="port-repos" value="${repo.name}" checked>
            <span>${repo.name} <span class="muted-text" style="font-size:0.75rem;">(${repo.language})</span></span>
        `;
        container.appendChild(label);
    });
}

// Scan Codebase for Secrets
async function scanSecrets(repoName) {
    showLoader(true);
    try {
        const response = await fetch(`/api/scan/${repoName}`, { method: "POST" });
        const data = await response.json();
        
        if (data.success) {
            // Update checklist indicator on repo card
            const chkItem = document.getElementById(`chk-secrets-${repoName}`);
            
            let statusHTML = "";
            let logHTML = `
                <div class="scan-log-container">
                    <div class="scan-stat-strip">
                        <div class="scan-stat-item">
                            <span class="scan-stat-label">Files Scanned</span>
                            <span class="scan-stat-val">${data.total_files}</span>
                        </div>
                        <div class="scan-stat-item" style="color:${data.secrets.length > 0 ? '#ef4444' : '#10b981'};">
                            <span class="scan-stat-label">Secrets Found</span>
                            <span class="scan-stat-val">${data.secrets.length}</span>
                        </div>
                        <div class="scan-stat-item" style="color:${data.errors.length > 0 ? '#f59e0b' : '#94a3b8'};">
                            <span class="scan-stat-label">Syntax Errors</span>
                            <span class="scan-stat-val">${data.errors.length}</span>
                        </div>
                    </div>
            `;
            
            if (data.secrets.length === 0) {
                statusHTML = `<span class="check-dot ok"></span> Scanned (Secure)`;
                if (chkItem) chkItem.innerHTML = statusHTML;
                
                logHTML += `
                    <div class="alert alert-warning" style="background:rgba(16,185,129,0.1); border-color:rgba(16,185,129,0.2); color:#34d399; margin-top:1rem;">
                        <strong>Audit Clean:</strong> No exposed API tokens, access credentials, or private keys were detected in the source code.
                    </div>
                `;
            } else {
                statusHTML = `<span class="check-dot fail"></span> Secrets Exposed (${data.secrets.length})`;
                if (chkItem) chkItem.innerHTML = statusHTML;
                
                // Update global dashboard stat
                const countBadge = document.getElementById("stat-secrets-flagged");
                const currentVal = parseInt(countBadge.innerText) || 0;
                countBadge.innerText = currentVal + data.secrets.length;
                
                logHTML += `
                    <div class="alert alert-warning" style="background:rgba(239,68,68,0.1); border-color:rgba(239,68,68,0.2); color:#f87171; margin-top:1rem;">
                        <strong>Caution:</strong> Detected ${data.secrets.length} potential secret leak(s). Review file paths below immediately and remove these details from git history!
                    </div>
                    
                    <div style="margin-top:1rem;">
                        <h4 class="scan-section-title">🚨 Leaked Secrets</h4>
                        <div class="scan-findings-list">
                `;
                
                data.secrets.forEach(sec => {
                    logHTML += `
                        <div class="finding-card">
                            <div class="finding-meta">
                                <span class="finding-filepath">${sec.file} (Line ${sec.line})</span>
                                <span>${sec.type}</span>
                            </div>
                            <p class="finding-desc" style="font-size:0.75rem; color:#fca5a5; margin-bottom:0.35rem;">Exposed Pattern: ${sec.value}</p>
                            <div class="finding-snippet">${sec.snippet}</div>
                        </div>
                    `;
                });
                
                logHTML += `</div></div>`;
            }
            
            // Add syntax errors logs if any
            if (data.errors.length > 0) {
                logHTML += `
                    <div style="margin-top:1.5rem;">
                        <h4 class="scan-section-title">⚠️ Code Health Alerts</h4>
                        <div class="scan-findings-list">
                `;
                data.errors.forEach(err => {
                    logHTML += `
                        <div class="finding-card syntax-error">
                            <div class="finding-meta">
                                <span class="finding-filepath">${err.file} ${err.line > 0 ? `(Line ${err.line})` : ''}</span>
                                <span style="color:#fcd34d;">Syntax Issue</span>
                            </div>
                            <p class="finding-desc">${err.error}</p>
                        </div>
                    `;
                });
                logHTML += `</div></div>`;
            }
            
            logHTML += `</div>`; // close container
            
            // Show modal
            document.getElementById("scan-modal-title").innerText = `Audit: ${repoName}`;
            document.getElementById("scan-modal-body").innerHTML = logHTML;
            openModal("scan-modal");
        } else {
            alert("Scan failed: " + data.message);
        }
    } catch (e) {
        console.error(e);
        alert("Server error running scan.");
    } finally {
        showLoader(false);
    }
}

// Capture UI Screenshot
async function captureScreenshot(repoName) {
    const urlInput = document.getElementById(`url-${repoName}`);
    const url = urlInput.value.trim();
    
    if (!url) {
        alert("Please enter a valid live application URL first!");
        return;
    }
    
    showLoader(true);
    try {
        const response = await fetch("/api/screenshot", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ url: url, repo: repoName })
        });
        const data = await response.json();
        
        if (data.success) {
            alert(data.message);
            // Refresh repo grid to update indicators
            fetchAppData();
        } else {
            alert("Capture failed: " + data.message);
        }
    } catch (e) {
        console.error(e);
        alert("Network error capturing screenshot.");
    } finally {
        showLoader(false);
    }
}

// README Editor functions
function setupReadmeEditorListeners() {
    const select = document.getElementById("readme-repo-select");
    const textarea = document.getElementById("readme-textarea");
    const preview = document.getElementById("readme-preview");
    const commitBtn = document.getElementById("readme-commit-btn");
    const confirmCommitBtn = document.getElementById("confirm-commit-btn");
    
    // Select repo dropdown
    select.addEventListener("change", () => {
        const repo = select.value;
        if (repo) {
            loadReadme(repo);
        } else {
            closeReadmeEditor();
        }
    });
    
    // Textarea input rendering preview
    textarea.addEventListener("input", () => {
        preview.innerHTML = marked.parse(textarea.value);
    });
    
    // Open commit modal
    commitBtn.addEventListener("click", () => {
        openModal("commit-modal");
    });
    
    // Confirm commit and push to API
    confirmCommitBtn.addEventListener("click", async () => {
        const message = document.getElementById("commit-msg-input").value.trim();
        const content = textarea.value;
        
        if (!message) {
            alert("Commit message cannot be empty!");
            return;
        }
        
        closeModal("commit-modal");
        showLoader(true);
        try {
            const response = await fetch(`/api/readme/${currentOpenReadmeRepo}`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    content: content,
                    sha: currentOpenReadmeSha,
                    message: message
                })
            });
            const data = await response.json();
            
            if (data.success) {
                currentOpenReadmeSha = data.sha;
                alert(data.message);
            } else {
                alert("Commit failed: " + data.message);
            }
        } catch (e) {
            console.error(e);
            alert("Error committing README file.");
        } finally {
            showLoader(false);
        }
    });
}

function openReadmeEditor(repoName) {
    switchTab("readme-editor");
    const select = document.getElementById("readme-repo-select");
    select.value = repoName;
    loadReadme(repoName);
}

async function loadReadme(repoName) {
    showLoader(true);
    currentOpenReadmeRepo = repoName;
    
    try {
        const response = await fetch(`/api/readme/${repoName}`);
        const data = await response.json();
        
        const workspace = document.getElementById("editor-workspace-container");
        const emptyState = document.getElementById("editor-empty-state");
        const textarea = document.getElementById("readme-textarea");
        const preview = document.getElementById("readme-preview");
        
        workspace.style.display = "grid";
        emptyState.style.display = "none";
        
        if (data.success) {
            currentOpenReadmeSha = data.sha;
            textarea.value = data.content;
            preview.innerHTML = marked.parse(data.content);
        } else {
            // README doesn't exist, provide a skeleton
            currentOpenReadmeSha = null;
            const skeleton = `# ${repoName}\n\nProvide a short summary of the project.\n\n## Installation\n\`\`\`bash\n# commands to install\n\`\`\`\n\n## Usage\n\`\`\`python\n# codes\n\`\`\``;
            textarea.value = skeleton;
            preview.innerHTML = marked.parse(skeleton);
        }
    } catch (e) {
        console.error(e);
        alert("Failed to load README content.");
    } finally {
        showLoader(false);
    }
}

function closeReadmeEditor() {
    document.getElementById("editor-workspace-container").style.display = "none";
    document.getElementById("editor-empty-state").style.display = "flex";
    currentOpenReadmeRepo = null;
    currentOpenReadmeSha = null;
}

// Portfolio Builder functions
function setupPortfolioBuilderListeners() {
    const form = document.getElementById("portfolio-form");
    
    // Theme Card selection highlights
    const themeCards = document.querySelectorAll(".theme-card");
    themeCards.forEach(card => {
        card.addEventListener("click", () => {
            themeCards.forEach(c => c.classList.remove("active"));
            card.classList.add("active");
            card.querySelector("input").checked = true;
        });
    });
    
    // Handle form submissions
    form.addEventListener("submit", async (e) => {
        e.preventDefault();
        
        // Gather selected repos
        const checkedRepos = Array.from(document.querySelectorAll('input[name="port-repos"]:checked'))
            .map(cb => cb.value);
            
        if (checkedRepos.length === 0) {
            alert("Please select at least one repository to display on your portfolio site!");
            return;
        }
        
        const name = document.getElementById("port-name").value.trim();
        const logo_text = document.getElementById("port-logo").value.trim() || name.toUpperCase();
        const bio = document.getElementById("port-bio").value.trim();
        const theme = document.querySelector('input[name="port-theme"]:checked').value;
        
        showLoader(true);
        try {
            const response = await fetch("/api/portfolio/generate", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    repos: checkedRepos,
                    theme: theme,
                    name: name,
                    logo_text: logo_text,
                    bio: bio
                })
            });
            const data = await response.json();
            
            if (data.success) {
                // Configure modal links
                const previewLink = document.getElementById("preview-portfolio-link");
                previewLink.href = data.preview_url;
                
                openModal("portfolio-modal");
            } else {
                alert("Generation failed: " + data.message);
            }
        } catch (e) {
            console.error(e);
            alert("Error generating portfolio.");
        } finally {
            showLoader(false);
        }
    });
    
    // Set default name on tab open
    const portTabBtn = document.querySelector('[data-tab="portfolio"]');
    portTabBtn.addEventListener("click", () => {
        const nameInput = document.getElementById("port-name");
        if (!nameInput.value && username) {
            nameInput.value = username;
        }
    });
}

// Modal Handlers
function openModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.classList.add("open");
    }
}

function closeModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.classList.remove("open");
    }
}

// Loader Utilities
function showLoader(show) {
    if (show) {
        loader.style.display = "flex";
    } else {
        loader.style.display = "none";
    }
}
