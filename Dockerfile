FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt \
    && useradd --create-home appuser \
    && mkdir -p /data && chown appuser:appuser /data
COPY app.py models.py database.py ./
COPY templates/ ./templates/
ENV DATABASE_PATH=/data/mahasiswa.db
USER appuser
EXPOSE 5000
CMD ["python", "app.py"]
