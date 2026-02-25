FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml README.md ./
COPY subnet ./subnet
COPY validator.py miner.py ./
RUN pip install --no-cache-dir .
CMD ["python", "validator.py"]
