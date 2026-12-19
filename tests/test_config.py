from recsys.config import env, settings


def test_settings_file_loads():
    cfg = settings()
    assert cfg["dataset"]["category"] == "Video_Games"
    assert cfg["serving"]["candidates"] > cfg["serving"]["top_k"]


def test_env_has_connection_values():
    assert env().kafka_bootstrap_servers
    assert env().s3_endpoint_url.startswith("http")
