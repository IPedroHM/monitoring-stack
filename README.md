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
docker-compose up -d

# Verificar containers
docker-compose ps
```

## Acessos

| Serviço | URL | Credenciais |
|---|---|---|
| Grafana | http://localhost:3000 | admin / admin123 |
| Prometheus | http://localhost:9090 | - |
| Node Exporter | http://localhost:9100/metrics | - |

## Dashboard

Após subir a stack, importe o dashboard Node Exporter Full (ID: 1860) no Grafana apontando para o Prometheus como data source.

## Preview
![Dashboard](Screenshot.png)