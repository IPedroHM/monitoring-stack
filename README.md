# Monitoring Stack

Stack de monitoramento de infraestrutura utilizando Prometheus, Grafana, Alertmanager e Node Exporter, orquestrados com Docker Compose.

## Tecnologias

- **Prometheus** - Coleta e armazenamento de métricas
- **Grafana** - Visualização de dashboards
- **Alertmanager** - Roteamento e notificação de alertas
- **Node Exporter** - Exportação de métricas do sistema operacional
- **Docker Compose** - Orquestração dos containers

## Arquitetura
Node Exporter (métricas do SO)

↓

Prometheus (coleta a cada 15s, avalia alertas)

↓

Alertmanager (roteia e propaga alertas)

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

# Verificar containers e health checks
docker-compose ps
```

## Acessos

| Serviço | URL | Credenciais |
|---|---|---|
| Grafana | http://localhost:3000 | admin / admin123 |
| Prometheus | http://localhost:9090 | - |
| Alertmanager | http://localhost:9093 | - |
| Node Exporter | http://localhost:9100/metrics | - |

## Alertas configurados

| Alerta | Condição | Severidade |
|---|---|---|
| TargetDown | Instância indisponível por >1min | critical |
| PrometheusConfigReloadFailed | Falha ao recarregar configuração | warning |
| HighMemoryUsage | Uso de memória >90% por 5min | warning |
| HighCpuUsage | Uso de CPU >90% por 5min | warning |
| DiskSpaceLow | Disco com <10% livre por 5min | critical |
| HighDiskIOUtilization | I/O de disco >90% por 5min | warning |

## Configuração do Alertmanager

O Alertmanager está configurado com receivers via webhook. Para receber notificações, configure a URL do webhook no arquivo `alertmanager/alertmanager.yml` apontando para o serviço desejado (Slack, PagerDuty, email, etc.).

## Dashboard

Após subir a stack, importe o dashboard Node Exporter Full (ID: 1860) no Grafana apontando para o Prometheus como data source.

## Preview
![Dashboard](screenshot.jpg)
