"""Tests for docker-compose.yml configuration."""

import os

import yaml

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COMPOSE_PATH = os.path.join(REPO_ROOT, "docker-compose.yml")


class TestDockerComposeYAMLValidity:
    def test_file_exists(self):
        assert os.path.isfile(COMPOSE_PATH)

    def test_valid_yaml(self):
        with open(COMPOSE_PATH) as f:
            data = yaml.safe_load(f)
        assert data is not None

    def test_has_version(self, docker_compose):
        assert "version" in docker_compose
        assert docker_compose["version"] == "3.8"

    def test_has_services_key(self, docker_compose):
        assert "services" in docker_compose


class TestPrometheusService:
    def test_service_exists(self, docker_compose):
        assert "prometheus" in docker_compose["services"]

    def test_image(self, docker_compose):
        svc = docker_compose["services"]["prometheus"]
        assert svc["image"] == "prom/prometheus:latest"

    def test_container_name(self, docker_compose):
        svc = docker_compose["services"]["prometheus"]
        assert svc["container_name"] == "prometheus"

    def test_port_mapping(self, docker_compose):
        svc = docker_compose["services"]["prometheus"]
        assert "ports" in svc
        assert "9090:9090" in svc["ports"]

    def test_volume_mount(self, docker_compose):
        svc = docker_compose["services"]["prometheus"]
        assert "volumes" in svc
        expected = "./prometheus/prometheus.yml:/etc/prometheus/prometheus.yml"
        assert expected in svc["volumes"]

    def test_restart_policy(self, docker_compose):
        svc = docker_compose["services"]["prometheus"]
        assert svc["restart"] == "unless-stopped"


class TestGrafanaService:
    def test_service_exists(self, docker_compose):
        assert "grafana" in docker_compose["services"]

    def test_image(self, docker_compose):
        svc = docker_compose["services"]["grafana"]
        assert svc["image"] == "grafana/grafana:latest"

    def test_container_name(self, docker_compose):
        svc = docker_compose["services"]["grafana"]
        assert svc["container_name"] == "grafana"

    def test_port_mapping(self, docker_compose):
        svc = docker_compose["services"]["grafana"]
        assert "ports" in svc
        assert "3000:3000" in svc["ports"]

    def test_depends_on_prometheus(self, docker_compose):
        svc = docker_compose["services"]["grafana"]
        assert "depends_on" in svc
        assert "prometheus" in svc["depends_on"]

    def test_admin_password_env(self, docker_compose):
        svc = docker_compose["services"]["grafana"]
        assert "environment" in svc
        assert "GF_SECURITY_ADMIN_PASSWORD=admin123" in svc["environment"]

    def test_restart_policy(self, docker_compose):
        svc = docker_compose["services"]["grafana"]
        assert svc["restart"] == "unless-stopped"


class TestNodeExporterService:
    def test_service_exists(self, docker_compose):
        assert "node-exporter" in docker_compose["services"]

    def test_image(self, docker_compose):
        svc = docker_compose["services"]["node-exporter"]
        assert svc["image"] == "prom/node-exporter:latest"

    def test_container_name(self, docker_compose):
        svc = docker_compose["services"]["node-exporter"]
        assert svc["container_name"] == "node-exporter"

    def test_port_mapping(self, docker_compose):
        svc = docker_compose["services"]["node-exporter"]
        assert "ports" in svc
        assert "9100:9100" in svc["ports"]

    def test_restart_policy(self, docker_compose):
        svc = docker_compose["services"]["node-exporter"]
        assert svc["restart"] == "unless-stopped"


class TestServiceCompleteness:
    EXPECTED_SERVICES = {"prometheus", "grafana", "node-exporter"}

    def test_all_required_services_present(self, docker_compose):
        actual = set(docker_compose["services"].keys())
        assert self.EXPECTED_SERVICES.issubset(actual)

    def test_no_unexpected_services(self, docker_compose):
        actual = set(docker_compose["services"].keys())
        assert actual == self.EXPECTED_SERVICES

    def test_all_services_have_restart_policy(self, docker_compose):
        for name, svc in docker_compose["services"].items():
            assert "restart" in svc, f"Service '{name}' missing restart policy"

    def test_all_services_have_container_name(self, docker_compose):
        for name, svc in docker_compose["services"].items():
            assert "container_name" in svc, (
                f"Service '{name}' missing container_name"
            )

    def test_no_duplicate_ports(self, docker_compose):
        all_ports = []
        for svc in docker_compose["services"].values():
            for mapping in svc.get("ports", []):
                host_port = str(mapping).split(":")[0]
                all_ports.append(host_port)
        assert len(all_ports) == len(set(all_ports)), "Duplicate host ports found"
