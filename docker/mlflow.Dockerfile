FROM python:3.12-slim-trixie
RUN pip install --no-cache-dir mlflow==3.18.1 boto3==1.44.23
