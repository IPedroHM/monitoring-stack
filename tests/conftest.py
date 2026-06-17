import os

import pytest
import yaml

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


@pytest.fixture
def docker_compose():
    path = os.path.join(REPO_ROOT, "docker-compose.yml")
    with open(path) as f:
        return yaml.safe_load(f)


@pytest.fixture
def prometheus_config():
    path = os.path.join(REPO_ROOT, "prometheus", "prometheus.yml")
    with open(path) as f:
        return yaml.safe_load(f)
