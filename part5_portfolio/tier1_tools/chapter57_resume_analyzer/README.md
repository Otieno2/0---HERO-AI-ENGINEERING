# Chapter 57 — Project 4: Resume analyser

A privacy-conscious evidence organiser. It redacts common contact details, checks user-supplied job-related criteria and returns exact evidence quotes plus follow-up questions. It does **not** score, rank, accept or reject candidates.

```bash
PYTHONPATH=. python -m resume_analyzer.cli sample_resume.txt criteria.example.json --demo --out outputs/resume-evidence-review.md
python -m pytest -q
```

PDF extraction is optional: `python -m pip install -r requirements-pdf.txt`. Keep real applicant documents private and delete test copies when finished.
