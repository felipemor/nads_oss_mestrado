CREATE TABLE IF NOT EXISTS features_win1m (
  ts DateTime,
  src_ip IPv4, dst_ip IPv4, dst_port UInt16, proto LowCardinality(String),
  bytes_sum UInt64, packets_sum UInt64, flows_count UInt32, bps Float64, pps Float64,
  syn_count UInt32, rst_ratio Float32, fin_ratio Float32,
  qps Float32, nxdomain_ratio Float32, dns_entropy Float32,
  ja3 LowCardinality(String), tls_version LowCardinality(String), sni_len UInt16,
  asn_distance UInt8, geo_changed UInt8, is_internal UInt8,
  hour_of_day UInt8, day_of_week UInt8,
  robust_z_bytes Float32, robust_z_flows Float32
) ENGINE = MergeTree
PARTITION BY toDate(ts)
ORDER BY (ts, src_ip, dst_ip, dst_port, proto);
