"""Tests for prometheus/prometheus.yml configuration."""

import os

import yaml

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROMETHEUS_PATH = os.path.join(REPO_ROOT, "prometheus", "prometheus.yml")


class TestPrometheusYAMLValidity:
    def test_file_exists(self):
        assert os.path.isfile(PROMETHEUS_PATH)

    def test_valid_yaml(self):
        with open(PROMETHEUS_PATH) as f:
            data = yaml.safe_load(f)
        assert data is not None

    def test_has_global_section(self, prometheus_config):
        assert "global" in prometheus_config

    def test_has_scrape_configs(self, prometheus_config):
        assert "scrape_configs" in prometheus_config


class TestGlobalConfig:
    def test_scrape_interval_present(self, prometheus_config):
        assert "scrape_interval" in prometheus_config["global"]

    def test_scrape_interval_value(self, prometheus_config):
        assert prometheus_config["global"]["scrape_interval"] == "15s"

    def test_scrape_interval_is_reasonable(self, prometheus_config):
        interval = prometheus_config["global"]["scrape_interval"]
        seconds = int(interval.rstrip("s"))
        assert 5 <= seconds <= 300, (
            f"Scrape interval {seconds}s is outside reasonable range (5-300s)"
        )


class TestScrapeConfigs:
    def test_scrape_configs_is_list(self, prometheus_config):
        assert isinstance(prometheus_config["scrape_configs"], list)

    def test_scrape_configs_not_empty(self, prometheus_config):
        assert len(prometheus_config["scrape_configs"]) > 0

    def test_all_jobs_have_name(self, prometheus_config):
        for job in prometheus_config["scrape_configs"]:
            assert "job_name" in job, f"Scrape config missing job_name: {job}"

    def test_all_jobs_have_unique_names(self, prometheus_config):
        names = [j["job_name"] for j in prometheus_config["scrape_configs"]]
        assert len(names) == len(set(names)), f"Duplicate job names: {names}"

    def test_all_jobs_have_static_configs(self, prometheus_config):
        for job in prometheus_config["scrape_configs"]:
            assert "static_configs" in job, (
                f"Job '{job['job_name']}' missing static_configs"
            )

    def test_all_jobs_have_targets(self, prometheus_config):
        for job in prometheus_config["scrape_configs"]:
            for sc in job["static_configs"]:
                assert "targets" in sc, (
                    f"Job '{job['job_name']}' static_config missing targets"
                )
                assert len(sc["targets"]) > 0, (
                    f"Job '{job['job_name']}' has empty targets list"
                )


class TestPrometheusSelfScrape:
    def _get_job(self, prometheus_config, name):
        for job in prometheus_config["scrape_configs"]:
            if job["job_name"] == name:
                return job
        return None

    def test_prometheus_job_exists(self, prometheus_config):
        job = self._get_job(prometheus_config, "prometheus")
        assert job is not None, "Missing 'prometheus' scrape job"

    def test_prometheus_target(self, prometheus_config):
        job = self._get_job(prometheus_config, "prometheus")
        targets = job["static_configs"][0]["targets"]
        assert "prometheus:9090" in targets


class TestNodeExporterScrape:
    def _get_job(self, prometheus_config, name):
        for job in prometheus_config["scrape_configs"]:
            if job["job_name"] == name:
                return job
        return None

    def test_node_exporter_job_exists(self, prometheus_config):
        job = self._get_job(prometheus_config, "node-exporter")
        assert job is not None, "Missing 'node-exporter' scrape job"

    def test_node_exporter_target(self, prometheus_config):
        job = self._get_job(prometheus_config, "node-exporter")
        targets = job["static_configs"][0]["targets"]
        assert "node-exporter:9100" in targets


class TestTargetConsistency:
    """Verify that Prometheus targets match docker-compose service names."""

    def test_prometheus_target_uses_compose_service_name(
        self, prometheus_config, docker_compose
    ):
        services = docker_compose["services"]
        for job in prometheus_config["scrape_configs"]:
            for sc in job["static_configs"]:
                for target in sc["targets"]:
                    host = target.split(":")[0]
                    assert host in services, (
                        f"Target host '{host}' in job '{job['job_name']}' "
                        f"does not match any docker-compose service"
                    )

    def test_target_ports_match_compose_ports(
        self, prometheus_config, docker_compose
    ):
        services = docker_compose["services"]
        for job in prometheus_config["scrape_configs"]:
            for sc in job["static_configs"]:
                for target in sc["targets"]:
                    host, port = target.split(":")
                    if host in services:
                        svc_ports = services[host].get("ports", [])
                        container_ports = [
                            str(p).split(":")[-1] for p in svc_ports
                        ]
                        assert port in container_ports, (
                            f"Target port {port} for '{host}' doesn't match "
                            f"any container port in docker-compose"
                        )
