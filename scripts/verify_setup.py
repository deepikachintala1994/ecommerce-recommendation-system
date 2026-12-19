"""Check that storage, Kafka, Redis and MLflow all work."""

import os
import sys
import time
import uuid

import boto3
import mlflow
import redis
from botocore.exceptions import ClientError
from confluent_kafka import Consumer, KafkaError, KafkaException, Producer
from confluent_kafka.admin import AdminClient, NewTopic

from recsys.config import env, settings


def check_storage() -> None:
    cfg = env()
    s3 = boto3.client(
        "s3",
        endpoint_url=cfg.s3_endpoint_url,
        aws_access_key_id=cfg.aws_access_key_id,
        aws_secret_access_key=cfg.aws_secret_access_key,
        region_name=cfg.aws_default_region,
    )
    buckets = settings()["storage"]
    for bucket in (buckets["data_bucket"], buckets["mlflow_bucket"]):
        try:
            s3.head_bucket(Bucket=bucket)
        except ClientError:
            s3.create_bucket(Bucket=bucket)
    bucket = buckets["data_bucket"]
    s3.put_object(Bucket=bucket, Key="setup/check.txt", Body=b"ok")
    reply = s3.get_object(Bucket=bucket, Key="setup/check.txt")
    if reply["Body"].read() != b"ok":
        raise RuntimeError("file content does not match")


def check_kafka() -> None:
    servers = {"bootstrap.servers": env().kafka_bootstrap_servers}
    topic = "setup-check"
    admin = AdminClient(servers)
    future = admin.create_topics([NewTopic(topic, 1, 1)])[topic]
    try:
        future.result(timeout=15)
    except KafkaException as exc:
        if exc.args[0].code() != KafkaError.TOPIC_ALREADY_EXISTS:
            raise
    message = uuid.uuid4().hex.encode()
    producer = Producer(servers)
    producer.produce(topic, value=message)
    if producer.flush(15) != 0:
        raise RuntimeError("message was not delivered")
    consumer = Consumer(
        servers
        | {"group.id": f"check-{uuid.uuid4().hex}", "auto.offset.reset": "earliest"}
    )
    consumer.subscribe([topic])
    try:
        deadline = time.monotonic() + 30
        while time.monotonic() < deadline:
            record = consumer.poll(1.0)
            if record is None or record.error():
                continue
            if record.value() == message:
                return
        raise RuntimeError("message was not read back")
    finally:
        consumer.close()


def check_redis() -> None:
    client = redis.Redis.from_url(env().redis_url, socket_timeout=5)
    client.set("setup:check", "ok", ex=60)
    if client.get("setup:check") != b"ok":
        raise RuntimeError("value does not match")


def check_mlflow() -> None:
    os.environ.setdefault("MLFLOW_HTTP_REQUEST_MAX_RETRIES", "2")
    mlflow.set_tracking_uri(env().mlflow_tracking_uri)
    mlflow.set_experiment(settings()["mlflow"]["experiment"])
    with mlflow.start_run(run_name="setup-check"):
        mlflow.log_param("check", "ok")
        mlflow.log_text("ok", "check.txt")


CHECKS = {
    "SeaweedFS (S3 storage)": check_storage,
    "Kafka": check_kafka,
    "Redis": check_redis,
    "MLflow": check_mlflow,
}


def main() -> int:
    failed = 0
    for name, check in CHECKS.items():
        try:
            check()
            print(f"PASS {name}")
        except Exception as exc:
            failed += 1
            print(f"FAIL {name}: {type(exc).__name__} {exc}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
