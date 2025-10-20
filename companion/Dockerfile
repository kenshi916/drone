FROM python:3.11-slim
WORKDIR /app
COPY bridge/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY bridge ./bridge
ENV PYTHONPATH=/app/bridge
CMD ["python", "-m", "atlas_companion.main"]
