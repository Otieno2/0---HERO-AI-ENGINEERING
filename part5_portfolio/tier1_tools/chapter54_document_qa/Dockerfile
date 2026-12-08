FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 HERO_DATA_DIR=/app/data
WORKDIR /app
COPY requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
COPY backend/ ./backend/
COPY sample_policy.md ./sample_policy.md
RUN useradd --create-home --uid 10001 appuser && mkdir -p /app/data && chown -R appuser:appuser /app
USER 10001:10001
EXPOSE 8000
CMD ["uvicorn", "document_qa.api:app", "--app-dir", "backend", "--host", "0.0.0.0", "--port", "8000"]
