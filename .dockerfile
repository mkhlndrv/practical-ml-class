FROM python:3.11-slim
WORKDIR /application
COPY . .

RUN pip install -r requirements.txt

CMD ["python", "taxi_model_FINAL.py"]