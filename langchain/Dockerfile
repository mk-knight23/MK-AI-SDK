FROM python:3.12-slim
WORKDIR /app/langchain
COPY langchain/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY core /app/core
COPY langchain/*.py ./
CMD ["python", "runner.py"]
