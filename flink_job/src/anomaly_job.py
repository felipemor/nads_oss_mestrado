# Esqueleto de PyFlink — ajuste para seu ambiente/clusters
from pyflink.datastream import StreamExecutionEnvironment, TimeCharacteristic, Time
from pyflink.datastream.connectors.kafka import FlinkKafkaConsumer
from pyflink.common.serialization import SimpleStringSchema
import json, time

def parse_and_project(value: str):
    try:
        evt = json.loads(value)
    except Exception:
        return None
    # Projete campos básicos de exemplo; ajuste aos seus logs/flows
    return {
        "ts": evt.get("ts"),
        "src_ip": evt.get("src_ip"),
        "dst_ip": evt.get("dst_ip"),
        "dst_port": evt.get("dst_port", 0),
        "proto": evt.get("proto", "TCP"),
        "bytes": evt.get("bytes", 0),
        "packets": evt.get("packets", 0),
        "flags": evt.get("flags", ""),
    }

def main():
    env = StreamExecutionEnvironment.get_execution_environment()
    env.set_parallelism(1)
    # Configure consumer Kafka (exemplo mínimo)
    consumer = FlinkKafkaConsumer(
        topics="flows.raw",
        deserialization_schema=SimpleStringSchema(),
        properties={"bootstrap.servers": "kafka:9092", "group.id": "flink-consumer"}
    )
    ds = env.add_source(consumer).map(parse_and_project)
    # TODO: windowing (1m), aggregates, sink to ClickHouse or Kafka topic features.win1m
    env.execute("nads-oss-flink-job")

if __name__ == "__main__":
    main()
