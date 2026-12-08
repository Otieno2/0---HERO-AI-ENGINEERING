PYTHONPATH=.:chapter55_email_assistant python -m email_assistant.cli \
    chapter55_email_assistant/sample_message.eml \
    --goal "Ask Pat to confirm the date and whether participants need laptops." \
    --demo \
    --out shared_data/email-reply-draft.md
