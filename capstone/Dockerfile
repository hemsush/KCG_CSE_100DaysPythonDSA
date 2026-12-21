FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN useradd --create-home app && mkdir -p /data && chown app:app /data
COPY --chown=app:app app.py .
COPY --chown=app:app static ./static
ENV PORTAL_DB=/data/portal.db PYTHONUNBUFFERED=1
USER app
EXPOSE 8000
CMD ["uvicorn", "app:create_app", "--factory", "--host", "0.0.0.0", "--port", "8000", "--log-level", "info"]
