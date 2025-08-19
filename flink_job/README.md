Este diretório contém um esqueleto de job do Apache Flink (PyFlink) para:
- Ler tópicos Kafka com eventos/flows/logs (Zeek/Suricata).
- Agregar por janelas de 1 minuto.
- Calcular features e escrever no ClickHouse.
- Opcionalmente, chamar o serviço FastAPI para scoring online.
