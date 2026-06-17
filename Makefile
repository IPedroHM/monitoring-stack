.PHONY: up down restart status logs logs-prometheus logs-grafana logs-node-exporter clean validate

COMPOSE = docker-compose

up:
	$(COMPOSE) up -d

down:
	$(COMPOSE) down

restart:
	$(COMPOSE) down
	$(COMPOSE) up -d

status:
	$(COMPOSE) ps

logs:
	$(COMPOSE) logs -f

logs-prometheus:
	$(COMPOSE) logs -f prometheus

logs-grafana:
	$(COMPOSE) logs -f grafana

logs-node-exporter:
	$(COMPOSE) logs -f node-exporter

clean:
	$(COMPOSE) down -v --rmi local

validate:
	$(COMPOSE) config --quiet
