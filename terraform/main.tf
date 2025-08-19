terraform {
  required_version = ">= 1.6.0"
  required_providers {
    kubernetes = { source = "hashicorp/kubernetes", version = ">= 2.25.0" }
    helm       = { source = "hashicorp/helm",       version = ">= 2.12.1" }
  }
}

provider "kubernetes" {}
provider "helm" {
  kubernetes {}
}

variable "namespace" { default = "nads" }
variable "fastapi_image" { default = "your-docker-registry/fastapi-anomaly:latest" }

resource "kubernetes_namespace" "nads" {
  metadata { name = var.namespace }
}

resource "helm_release" "fastapi" {
  name       = "fastapi-anomaly"
  repository = "file://../helm/fastapi-anomaly"
  namespace  = var.namespace
  values = [yamlencode({
    image = {
      repository = split(":", var.fastapi_image)[0]
      tag        = length(split(":", var.fastapi_image)) > 1 ? split(":", var.fastapi_image)[1] : "latest"
    }
  })]
}
