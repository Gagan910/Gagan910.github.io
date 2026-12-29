from pathlib import Path
from datetime import datetime
import shutil

ROOT = Path.cwd()
HTML_PATH = ROOT / "index.html"

if not HTML_PATH.exists():
    raise SystemExit(
        "ERROR: index.html was not found. Run this script from your portfolio folder: "
        r"C:\\MLProjects\\Gagan910.github.io"
    )

html = HTML_PATH.read_text(encoding="utf-8")

start_marker = "<!-- Projects Section -->"
rag_marker = "<!-- Enterprise RAG Project -->"
ecommerce_marker = "<!-- E-Commerce Recommendation Engine -->"
skills_marker = "<!-- Skills Section -->"

required_markers = [start_marker, rag_marker, ecommerce_marker, skills_marker]
missing = [marker for marker in required_markers if marker not in html]
if missing:
    raise SystemExit(
        "ERROR: Expected project-section markers were not found. "
        "No changes were made. Missing: " + ", ".join(missing)
    )

start = html.index(start_marker)
skills_start = html.index(skills_marker, start)
projects_region = html[start:skills_start]

rag_start = projects_region.index(rag_marker)
ecommerce_start = projects_region.index(ecommerce_marker)

churn_section = projects_region[:rag_start]
rag_section = projects_region[rag_start:ecommerce_start]
ecommerce_section = projects_region[ecommerce_start:]

checks_before = [
    ("Customer Churn MLOps System", churn_section),
    ("Enterprise Document Intelligence & RAG Assistant", rag_section),
    ("E-Commerce Personalized Recommendation Engine", ecommerce_section),
]
for label, section in checks_before:
    if label not in section:
        raise SystemExit(f"ERROR: Could not identify {label}. No changes were made.")

payment_section = '''<!-- Projects Section -->
        <section id="projects" class="section projects-section">
            <div class="container">

                <div class="section-heading">
                    <p class="section-label">FEATURED PROJECT</p>
                    <h2>Payment Intelligence &amp; Smart Routing Platform</h2>
                </div>

                <div class="project-card">
                    <div class="project-content">
                        <p class="project-type">
                            ML-POWERED PAYMENT DECISIONING SYSTEM
                        </p>

                        <p class="project-description">
                            An end-to-end payment intelligence platform that predicts transaction
                            failure probabilities and evaluates alternative payment methods using
                            a machine learning model and a risk-aware routing policy. Built with
                            FastAPI, PostgreSQL, Docker, and a deployed interactive frontend.
                            Uses synthetic transaction data only; it does not process real payments.
                        </p>

                        <div class="project-flow">
                            <span>Synthetic Data</span>
                            <span>→</span>
                            <span>Feature Engineering</span>
                            <span>→</span>
                            <span>Risk Prediction</span>
                            <span>→</span>
                            <span>Smart Routing</span>
                            <span>→</span>
                            <span>Experiment Analytics</span>
                        </div>

                        <div class="project-tags">
                            <span>Python</span>
                            <span>Scikit-learn</span>
                            <span>Pandas</span>
                            <span>NumPy</span>
                            <span>FastAPI</span>
                            <span>PostgreSQL</span>
                            <span>Pytest</span>
                            <span>Docker</span>
                            <span>Render</span>
                        </div>

                        <div class="project-links">
                            <a
                                href="https://github.com/Gagan910/payment-intelligence-platform"
                                target="_blank"
                                rel="noopener noreferrer"
                            >
                                View on GitHub →
                            </a>

                            <a
                                href="https://payment-intelligence-frontend.onrender.com"
                                target="_blank"
                                rel="noopener noreferrer"
                            >
                                Live Demo →
                            </a>

                            <a
                                href="https://payment-intelligence-platform.onrender.com/docs"
                                target="_blank"
                                rel="noopener noreferrer"
                            >
                                API Docs →
                            </a>
                        </div>
                    </div>

                    <div class="project-highlight">
                        <div class="highlight-item">
                            <strong>ML Risk</strong>
                            <span>Predicted transaction failure probability</span>
                        </div>

                        <div class="highlight-item">
                            <strong>Smart Routing</strong>
                            <span>Risk-aware alternative evaluation</span>
                        </div>

                        <div class="highlight-item">
                            <strong>FastAPI + SQL</strong>
                            <span>API and PostgreSQL persistence</span>
                        </div>

                        <div class="highlight-item">
                            <strong>Synthetic Data</strong>
                            <span>Experiment reporting with sample-size safeguards</span>
                        </div>
                    </div>
                </div>
            </div>
        </section>


'''

# Order: Payment Intelligence, RAG, Customer Churn MLOps, E-Commerce.
new_projects_region = (
    payment_section
    + rag_section
    + churn_section.replace(start_marker, "<!-- Customer Churn MLOps Project -->", 1).replace(
        '<section id="projects" class="section projects-section">',
        '<section class="section projects-section">',
        1,
    )
    + ecommerce_section
)

if new_projects_region.count('id="projects"') != 1:
    raise SystemExit("ERROR: Project navigation anchor check failed. No changes were made.")

updated_html = html[:start] + new_projects_region + html[skills_start:]

checks_after = [
    "Payment Intelligence &amp; Smart Routing Platform",
    "Enterprise Document Intelligence & RAG Assistant",
    "Customer Churn MLOps System",
    "E-Commerce Personalized Recommendation Engine",
    "https://github.com/Gagan910/payment-intelligence-platform",
    "https://payment-intelligence-frontend.onrender.com",
]
failed = [item for item in checks_after if item not in updated_html]
if failed:
    raise SystemExit("ERROR: Validation failed. No changes were made: " + ", ".join(failed))

backup = ROOT / f"index.html.backup-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
shutil.copy2(HTML_PATH, backup)
HTML_PATH.write_text(updated_html, encoding="utf-8", newline="")

print("SUCCESS: Portfolio project section updated.")
print(f"Backup created: {backup.name}")
print("Project order:")
print("1. Payment Intelligence & Smart Routing Platform")
print("2. Enterprise Document Intelligence & RAG Assistant")
print("3. Customer Churn MLOps System")
print("4. E-Commerce Personalized Recommendation Engine")
print("Existing project-card CSS classes and links were preserved.")
print("Next: open index.html in your browser and review the Projects section before committing.")
