FROM python:3.12-slim AS base

RUN useradd -m -u 10001 user

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

USER user

CMD ["python3", "app.py"]