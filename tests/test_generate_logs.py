import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from generate_logs import generate_logs


def test_generator_is_deterministic():
    assert generate_logs(20, seed=42) == generate_logs(20, seed=42)


def test_generator_returns_requested_count():
    assert len(generate_logs(15, seed=7)) == 15


def test_logs_are_synthetic_and_complete():
    required = {
        "timestamp", "event_type", "user_id_hash", "source_ip", "endpoint",
        "method", "status_code", "user_agent", "request_id", "risk_score", "synthetic",
    }
    for record in generate_logs(30, seed=42):
        assert required.issubset(record)
        assert record["synthetic"] is True
        assert 0 <= record["risk_score"] <= 100
