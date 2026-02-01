# GKE Kubernetes Backend Platform

A production-style, Kubernetes-native backend application deployed on **Google Kubernetes Engine (GKE)**. The project demonstrates container orchestration, infrastructure provisioning with Terraform, secure configuration using Kubernetes Secrets & ConfigMaps, and integration with **Google Cloud Storage (GCS)** for persistent object storage.

This repository is intentionally designed to mirror how real cloud teams separate **infrastructure**, **platform**, and **application** responsibilities.

---

## 📐 Architecture Overview

```
Client
  |
  v
Google Cloud LoadBalancer (Service: LoadBalancer)
  |
  v
Kubernetes Deployment
  |
  v
Pods (Dockerized FastAPI Backend)
  |
  v
Google Cloud Storage (Object Storage)
```

**Key design choices**:

* Stateless application pods
* Managed object storage instead of node disks
* Horizontal Pod Autoscaling for elasticity
* Infrastructure as Code for cluster provisioning

---

## 🧱 Tech Stack

### Cloud & Infrastructure

* **Google Cloud Platform (GCP)**
* **Google Kubernetes Engine (GKE)**
* **Terraform** (Infrastructure provisioning)

### Container & Orchestration

* **Docker** (multi-stage, non-root image)
* **Kubernetes**

  * Deployment
  * Service (LoadBalancer)
  * ConfigMap
  * Secret
  * Horizontal Pod Autoscaler (HPA)

### Backend

* **Python**
* **FastAPI**
* **Uvicorn**

### Storage

* **Google Cloud Storage (GCS)**

---

## 📁 Repository Structure

```
gke-k8s-backend-platform/
├── app/                    # Backend application
│   ├── main.py
│   ├── config.py
│   └── requirements.txt
│
├── k8s/                    # Kubernetes manifests
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── configmap.yaml
│   └── hpa.yaml
│
├── terraform/              # Infrastructure as Code
│   ├── main.tf
│   ├── providers.tf
│   ├── variables.tf
│   ├── outputs.tf
│   └── terraform.tfvars.json
│
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

---

## 🚀 End-to-End Setup & Deployment

### 1️⃣ Prerequisites

* Google Cloud account
* GCP project created
* APIs enabled:

  * Kubernetes Engine API
  * Compute Engine API
  * Cloud Storage API
  * Artifact Registry API
* Tools installed locally:

  * `gcloud`
  * `kubectl`
  * `terraform`
  * `docker`

---

### 2️⃣ Infrastructure Provisioning (Terraform)

Terraform is used **only** to provision infrastructure (GKE cluster + node pool).

```bash
cd terraform
terraform init
terraform plan
terraform apply
```

This creates:

* GKE cluster
* Managed node pool

---

### 3️⃣ Configure kubectl Access

```bash
gcloud container clusters get-credentials gke-k8s-backend-cluster \
  --zone asia-south1-a \
  --project <PROJECT_ID>
```

Verify:

```bash
kubectl get nodes
```

---

### 4️⃣ Build & Push Docker Image

```bash
docker build -t gcr.io/<PROJECT_ID>/backend-app:latest .
docker push gcr.io/<PROJECT_ID>/backend-app:latest
```

---

### 5️⃣ Create Cloud Storage Bucket

```bash
gsutil mb -p <PROJECT_ID> -l asia-south1 gs://<UNIQUE_BUCKET_NAME>
```

Grant bucket access to the service account used by the application:

```bash
gsutil iam ch \
  serviceAccount:<SERVICE_ACCOUNT_EMAIL>:roles/storage.objectAdmin \
  gs://<UNIQUE_BUCKET_NAME>
```

---

### 6️⃣ Create Kubernetes Secret (Safe Method)

```bash
kubectl create secret generic gcp-sa-secret \
  --from-file=key.json=terraform/terraform-sa-key.json
```

---

### 7️⃣ Deploy Kubernetes Manifests

```bash
kubectl apply -f k8s/
```

Verify:

```bash
kubectl get pods
kubectl get svc
```

---

### 8️⃣ Test the Application

#### Health Check

```bash
curl http://<EXTERNAL-IP>/health
```

Expected:

```json
{"status":"ok"}
```

#### File Upload

```bash
curl -X POST -F "file=@README.md" http://<EXTERNAL-IP>/upload
```

Expected:

```json
{
  "message": "uploaded",
  "file": "README.md"
}
```

File will appear in the configured GCS bucket.

---

## 🔐 Security & Configuration

* Sensitive credentials stored as **Kubernetes Secrets**
* Application configuration via **ConfigMaps**
* Containers run as **non-root users**
* IAM permissions follow **least privilege** principle

---

## 📈 Scaling & Reliability

* Horizontal Pod Autoscaler (CPU-based)
* Stateless pods allow safe scaling & rescheduling
* Managed GKE control plane

---

## 🧠 Key Learnings

* Clear separation of infra vs application lifecycle
* Debugging IAM-related production issues
* Secure secret handling in Kubernetes
* Cloud-native storage design

---

## 📎 Future Enhancements

* Workload Identity (remove JSON keys)
* Remote Terraform state in GCS
* Centralized logging & monitoring
* CI/CD pipeline integration

---