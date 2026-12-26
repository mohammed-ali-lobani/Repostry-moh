# DevInsight AI Lite

![CI](https://github.com/abdalimlhem/Devinsight-AI-lite/actions/workflows/ci.yml/badge.svg)

**DevInsight AI Lite** is an Intelligent Software Issue Tracking and Analysis System built incrementally across the 8-week training roadmap. It combines a FastAPI backend, SQLAlchemy/SQLite persistence, a Jinja2/Bootstrap web interface, TF-IDF cosine similarity for duplicate issue detection, automated `pytest` tests, and GitHub Actions CI.

---

## Project Structure & Roadmap Alignment

| Week | Roadmap Focus | Repository Location |
| :--- | :--- | :--- |
| **Week 1** | Python foundations, OOP, data structures, and issue-processing utility | `week1_issue_utility/` |
| **Week 2** | SDLC, SRS, backlog, ERD, and system architecture design | `week2_system_design/` |
| **Week 3** | Relational database design, SQLAlchemy models, Pydantic schemas, and FastAPI CRUD | `database.py`, `models.py`, `schemas.py`, `main.py` |
| **Week 4** | Interactive full-stack web interface (HTML, CSS, Bootstrap, Jinja2) | `templates/index.html` |
| **Week 5–6** | NLP / TF-IDF & cosine similarity integration for duplicate issue detection | `similarity.py`, `/api/issues/check-duplicate` |
| **Week 7** | Automated testing (`pytest`) and Continuous Integration (GitHub Actions) | `test_app.py`, `.github/workflows/ci.yml` |
| **Week 8** | Final integration, documentation, verification, and presentation | `README.md` (this document) |

---

## Tech Stack

- **Backend:** FastAPI, Uvicorn, Pydantic
- **Database:** SQLAlchemy, SQLite (`issues.db`)
- **Frontend:** Jinja2, HTML5, CSS3, Bootstrap, JavaScript
- **AI / Similarity:** scikit-learn (TF-IDF Vectorizer & Cosine Similarity)
- **Testing & CI:** pytest, HTTPX, GitHub Actions

---

## Getting Started (Local Setup)

### 1. Clone the repository
```bash
git clone [https://github.com/abdalimlhem/Devinsight-AI-lite.git](https://github.com/abdalimlhem/Devinsight-AI-lite.git)
cd Devinsight-AI-lite