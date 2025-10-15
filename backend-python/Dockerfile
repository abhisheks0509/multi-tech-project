# backend-python/Dockerfile
FROM python:3.10
WORKDIR /app
COPY . .
RUN pip install flask prometheus_client
EXPOSE 5000 8000
CMD ["python", "app.py"]

