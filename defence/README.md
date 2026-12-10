# AI-Based Early Warning System for Identifying Students at Risk of Persistent Lateness

**Ajirioghene Grace Ovih — Master of Information Technology (AI & Machine Learning), Iconic Open University.** Case study: Sui-Unique Academy, Ijegun, Lagos State, Nigeria.

## Repository contents
- `sui_unique_dashboard_admin_escalations.py`: original final dashboard source, identical to the archive reproduced in Appendix A.
- The final dissertation was uploaded separately at the repository root.
- `complete_research_source.zip`: archived research source, models, and synthetic outputs; extract separately to reproduce offline research.
- `src/`, `scripts/`, `models/`, `reports/`: archived research implementation, trained model artefacts and synthetic evaluation evidence.
- `data/`: archived synthetic research data. The file at `data/real_school_data/processed_school_attendance.csv` is **not real school data** in this distribution: it is a 40-ID synthetic subset, relabelled DEMO-001 etc., with dates shifted for the demonstration academic year. The legacy path is retained solely for compatibility with the original dashboard. Numerical dashboard results therefore differ from the school-cohort results in the dissertation.

## Run the dashboard (Python 3.12)
```sh
python -m pip install -r requirements.txt
python -m streamlit run defence_app.py --server.port 8502
```
Create `.streamlit/secrets.toml` locally using `secrets.example.toml` as a template, with unique demo-only passwords. Do not commit the secrets file. For Community Cloud, use `defence/defence_app.py`, Python 3.12, and enter the secrets in Advanced settings.

## Demo features
Teacher, management and administrator login; attendance entry and duplicate checking; observed attendance warning categories and browser voice assistance; teacher escalation, administrator review, parent-message drafting and management PDF reports. Use fictional IDs only; do not enter actual guardian contacts or send messages. CSV changes on Community Cloud are temporary, not permanent school records.

## Machine learning and research reproduction
The archived training and evaluation scripts use synthetic student-week features; the trained models and synthetic outputs are retained separately from the rule-based traffic-light dashboard. The final dashboard does not execute live model inference; its risk loader is defined but not called in this source revision. See the dissertation for exploratory school inference and the limits of validation. Install `requirements-research.txt` separately for offline research work. The scripts that require private school data cannot be reproduced from this public-safe dataset; the original confidential data and risk output are intentionally excluded. Archived scripts and models are provided as-is; the listed dependency ranges are deployment suggestions, not a verified reconstruction of every original package version.

## Privacy
This repository is public for university submission. Never upload confidential source records or credentials. Do not commit actual school attendance, guardian contact details, real passwords, or generated reports. Use the hosted prototype for the defence only, not production student monitoring.
