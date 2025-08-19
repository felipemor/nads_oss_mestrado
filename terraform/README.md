Este módulo Terraform instala componentes do NADS-OSS em um cluster Kubernetes existente:
- Namespace e chart do serviço de inferência (Helm)
- (Opcional) Instalação de ClickHouse e Kafka via Helm (adicione repositórios públicos)

> Pré-requisitos: `kubectl` configurado (KUBECONFIG), providers `kubernetes` e `helm`.
