FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY taxiflow/ ./taxiflow/
COPY config.txt data.csv ./

CMD ["python", "-m", "taxiflow"]
