# Monitoring Stack

Stack de monitoramento de infraestrutura utilizando Prometheus, Grafana e Node Exporter, orquestrados com Docker Compose.

## Tecnologias

- **Prometheus** - Coleta e armazenamento de métricas
- **Grafana** - Visualização de dashboards
- **Node Exporter** - Exportação de métricas do sistema operacional
- **Docker Compose** - Orquestração dos containers

## Arquitetura
Node Exporter (métricas do SO)

↓

Prometheus (coleta a cada 15s)

↓

Grafana (visualização)

## Como executar

Pré-requisitos: Docker e Docker Compose instalados.

```bash
# Clonar o repositório
git clone https://github.com/IPedroHM/monitoring-stack.git
cd monitoring-stack

# Subir a stack
make up

# Verificar containers
make status
```

## Configuração

As variáveis de configuração ficam no arquivo `.env` na raiz do projeto:

| Variável | Padrão | Descrição |
|---|---|---|
| `PROMETHEUS_IMAGE` | `prom/prometheus:latest` | Imagem do Prometheus |
| `GRAFANA_IMAGE` | `grafana/grafana:latest` | Imagem do Grafana |
| `NODE_EXPORTER_IMAGE` | `prom/node-exporter:latest` | Imagem do Node Exporter |
| `PROMETHEUS_PORT` | `9090` | Porta do Prometheus |
| `GRAFANA_PORT` | `3000` | Porta do Grafana |
| `NODE_EXPORTER_PORT` | `9100` | Porta do Node Exporter |
| `GF_ADMIN_PASSWORD` | `admin123` | Senha do admin do Grafana |

## Comandos úteis (Makefile)

| Comando | Descrição |
|---|---|
| `make up` | Sobe a stack em background |
| `make down` | Para a stack |
| `make restart` | Reinicia a stack |
| `make status` | Mostra o status dos containers |
| `make logs` | Exibe logs de todos os serviços |
| `make logs-prometheus` | Exibe logs do Prometheus |
| `make logs-grafana` | Exibe logs do Grafana |
| `make logs-node-exporter` | Exibe logs do Node Exporter |
| `make clean` | Remove containers, volumes e imagens locais |
| `make validate` | Valida a configuração do docker-compose |

## Acessos

| Serviço | URL | Credenciais |
|---|---|---|
| Grafana | http://localhost:3000 | admin / admin123 |
| Prometheus | http://localhost:9090 | - |
| Node Exporter | http://localhost:9100/metrics | - |

## Dashboard

Após subir a stack, importe o dashboard Node Exporter Full (ID: 1860) no Grafana apontando para o Prometheus como data source.

## Preview
![Dashboard](screenshot.jpg)
