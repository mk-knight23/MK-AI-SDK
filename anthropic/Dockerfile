FROM python:3.12-slim
WORKDIR /app/anthropic
COPY anthropic/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY core /app/core
COPY anthropic/*.py ./
CMD ["python", "runner.py"]
