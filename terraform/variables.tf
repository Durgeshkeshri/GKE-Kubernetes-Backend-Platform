variable "project_id" {
  type = string
}

variable "region" {
  type    = string
  default = "asia-south1"
}

variable "zone" {
  type    = string
  default = "asia-south1-a"
}

variable "credentials_file" {
  type = string
}

variable "cluster_name" {
  type    = string
  default = "gke-k8s-backend-cluster"
}
