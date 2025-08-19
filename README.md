# NADS-OSS — Network Anomaly Detection System (100% Open Source)

Este repositório contém um projeto de referência para um sistema de detecção de anomalias
em tráfego de rede, usando apenas ferramentas open source.

## Componentes principais
- **Coleta**: Zeek, Suricata, NetFlow (ElastiFlow OSS), tcpdump/pcap
- **Ingestão**: Apache Kafka (KRaft)
- **Processamento**: Apache Flink (stream), Airflow (batch/treino)
- **Armazenamento**: ClickHouse (OLAP/timeseries), MinIO (Data Lake S3 OSS)
- **Modelos**: scikit-learn, PyOD, PyTorch (Autoencoder)
- **Registro**: MLflow (OSS)
- **SIEM/SOAR**: Wazuh, TheHive/Cortex, Shuffle
- **Observabilidade**: Prometheus+Grafana, OpenSearch

## Como usar (PoC local via Docker Compose)
```bash
docker compose up -d
```

Serviços expostos (padrão):
- Kafka: 9092
- ClickHouse: 8123 (HTTP), 9000 (native)
- MinIO: 9000 (API), 9001 (Console) — user: `admin` / pass: `admin123`
- MLflow: 5000
- Grafana: 3000
- OpenSearch: 9200
- Wazuh: 5601 (dashboards)

> Observação: Zeek/Suricata em `docker-compose` estão em modo de demonstração.
Para tráfego real, execute em host/VM conectada a um SPAN/TAP e monte a interface de rede.

## Estrutura
- `docker-compose.yml` — PoC local
- `fastapi_service/` — serviço de inferência online (REST/gRPC)
- `flink_job/` — job de streaming (agregações/janelas + feature engineering)
- `airflow/` — DAG de treinamento (Isolation Forest com PyOD + MLflow)
- `helm/` — Chart para o serviço FastAPI (implantação em K8s)
- `terraform/` — Instalação via Terraform (Helm + Kubernetes providers) para K8s
- `configs/` — arquivos de exemplo (Zeek, Suricata)
- `schemas/` — DDL ClickHouse e exemplos
- `data/` — exemplo de features artificiais (pequeno CSV/Parquet)

## Licença
Apache-2.0 (para os arquivos deste projeto). Consulte licenças de terceiros nos respectivos repositórios.
