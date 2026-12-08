PYTHONPATH=.:chapter57_resume_analyzer python -m resume_analyzer.cli \
    chapter57_resume_analyzer/sample_resume.txt \
    chapter57_resume_analyzer/criteria.example.json \
    --demo \
    --out shared_data/resume-evidence-review.md
