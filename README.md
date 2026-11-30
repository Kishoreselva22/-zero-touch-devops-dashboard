# Zero-Touch DevOps Deployment Dashboard

An end-to-end DevOps project that automates application build and deployment using GitHub Actions, Docker, and Kubernetes. It also integrates Prometheus and Grafana to monitor Kubernetes infrastructure and visualize application and cluster metrics.

## Project Overview

The Zero-Touch DevOps Deployment Dashboard demonstrates a DevOps workflow that connects source code management, CI/CD automation, containerization, Kubernetes deployment, and infrastructure monitoring.

The project includes a FastAPI backend that retrieves deployment and Kubernetes status and a web dashboard that displays the information.

## Architecture

```text
Developer
    |
    v
GitHub Repository
    |
    v
GitHub Actions
    |
    v
Docker Build
    |
    v
Trivy Security Scan
    |
    v
Docker Hub
    |
    v
Self-Hosted Runner
    |
    v
Kubernetes (Minikube)
    |
    +----------------------+
    |                      |
    v                      v
Application           Monitoring
    |                      |
    v                      v
Nginx Application     Prometheus
                           |
                           v
                         Grafana
                           |
                           v
                  Kubernetes Dashboards

FastAPI Backend
    |
    v
Deployment Dashboard
```

## Key Features

- Automated CI/CD workflow using GitHub Actions.
- Docker image building and containerization.
- Container image security scanning using Trivy.
- Docker Hub image publishing.
- Kubernetes deployment using Minikube.
- Application deployment with Kubernetes Deployment and Service resources.
- FastAPI backend for deployment and Kubernetes status.
- Prometheus integration for infrastructure metrics collection.
- Grafana dashboards for Kubernetes monitoring.
- Seven configured Grafana dashboard panels.
- Kubernetes pod CPU and memory monitoring.
- Grafana alert rules for high CPU usage and zero running pods.
- Persistent Grafana storage using Kubernetes PersistentVolumeClaim.

## Technology Stack

| Category | Technologies |
|---|---|
| Version Control | Git, GitHub |
| CI/CD | GitHub Actions |
| Containerization | Docker |
| Security Scanning | Trivy |
| Container Registry | Docker Hub |
| Orchestration | Kubernetes, Minikube |
| Backend | Python, FastAPI |
| Frontend | HTML, CSS, JavaScript |
| Monitoring | Prometheus |
| Visualization | Grafana |
| Infrastructure | Linux, Ubuntu |
| API Testing | curl |

## CI/CD Pipeline

The project uses GitHub Actions to automate the application delivery workflow.

### Pipeline Workflow

1. Developer pushes code to the GitHub repository.
2. GitHub Actions triggers the workflow.
3. Docker builds the application image.
4. Trivy performs container image security scanning.
5. Docker image is published to Docker Hub.
6. The deployment workflow uses a self-hosted runner.
7. The application is deployed to Kubernetes.

## Kubernetes Deployment

The application is deployed on a local Kubernetes cluster using Minikube.

### Kubernetes Resources

- Deployment: Manages application pod replicas.
- Service: Provides access to the deployed application.
- Pods: Run the containerized application.

### Verified Deployment Status

The Kubernetes deployment was verified with:

```bash
kubectl get deployment zero-touch-dashboard
```

Verified result:

```text
NAME                  READY   UP-TO-DATE   AVAILABLE
zero-touch-dashboard  3/3     3            3
```

This confirms that all three configured replicas were ready and available at the time of testing.

## Kubernetes Monitoring with Prometheus and Grafana

Prometheus and Grafana are integrated into the project to monitor Kubernetes infrastructure.

### Prometheus

Prometheus collects and stores monitoring metrics from the available monitoring targets.

It is used as the data source for Grafana dashboards.

### Grafana

Grafana is used to visualize the collected Prometheus metrics through monitoring dashboards.

The Kubernetes monitoring dashboard contains seven configured panels.

Monitoring includes:

- Kubernetes pod CPU usage.
- Kubernetes pod memory usage.
- Infrastructure and container metrics.
- Prometheus monitoring target status.
- Additional configured dashboard visualizations.

### Example Prometheus Queries

**Pod CPU Usage**

```promql
sum(rate(container_cpu_usage_seconds_total{container!="",pod!=""}[5m])) by (pod)
```

**Pod Memory Usage**

```promql
sum(container_memory_working_set_bytes{container!="",pod!=""}) by (pod) / 1024 / 1024
```

These queries display pod-level CPU usage and memory usage.

### Grafana Alert Rules

Two alert rules are configured through Grafana provisioning.

**1. Kubernetes High CPU Alert**

- Monitors average node CPU utilization.
- Triggers when CPU utilization exceeds 80%.
- Evaluation duration: 2 minutes.
- Severity: Warning.

**2. Kubernetes Pod Down Alert**

- Monitors the total number of running Kubernetes pods.
- Triggers when the total running pod count falls below 1.
- Evaluation duration: 2 minutes.
- Severity: Critical.

Note: The pod alert checks whether the total number of running pods becomes zero. It does not independently detect every individual pod failure.

### Grafana Persistent Storage

Grafana uses Kubernetes PersistentVolumeClaim (PVC) to retain its stored data.

Verified storage configuration:

| Property | Value |
|---|---|
| Namespace | monitoring |
| Storage Size | 10Gi |
| Access Mode | ReadWriteOnce |
| Storage Class | standard |
| PVC Status | Bound |

This helps preserve Grafana data when its pod is restarted, as long as the persistent volume is retained.

### Grafana Access

Use port forwarding to access Grafana locally:

```bash
kubectl port-forward -n monitoring svc/grafana 3000:80
```

Open:

```text
http://localhost:3000
```

## FastAPI Backend

The project includes a FastAPI backend that retrieves Kubernetes deployment information and provides API endpoints for the frontend dashboard.

### Available API Endpoints

| Endpoint | Purpose |
|---|---|
| `/api/status` | Retrieves CI/CD and deployment dashboard status |
| `/api/kubernetes` | Retrieves Kubernetes deployment and pod status |

### Start the Backend

```bash
cd backend
source venv/bin/activate
uvicorn main:app --host 0.0.0.0 --port 8000
```

Keep the backend terminal running while testing the API.

### Test Kubernetes API

```bash
curl http://localhost:8000/api/kubernetes
```

Verified example response:

```json
{
  "deployment": "zero-touch-dashboard",
  "replicas": 3,
  "ready_replicas": 3,
  "available_replicas": 3,
  "running_pods": 3,
  "health": "healthy"
}
```

The response confirms the deployment status retrieved during testing.

## Project Structure

```text
zero-touch-devops-dashboard/
│
├── .github/
│   └── workflows/
│       └── docker-build.yml
│
├── backend/
│   └── main.py
│
├── k8s/
│   ├── deployment.yaml
│   └── service.yaml
│
├── monitoring/
│   └── grafana/
│       └── provisioning/
│           ├── datasources/
│           │   └── prometheus.yaml
│           └── alerting/
│               └── kubernetes-alerts.yaml
│
├── Dockerfile
├── index.html
├── .gitignore
└── README.md
```

## Skills Demonstrated

- Linux system administration basics.
- Git and GitHub version control.
- CI/CD pipeline automation.
- Docker image creation and management.
- Kubernetes deployment and service management.
- Minikube cluster management.
- Prometheus metrics monitoring.
- Grafana dashboard creation and alert configuration.
- Kubernetes persistent storage concepts.
- FastAPI backend development.
- REST API testing and troubleshooting.

## Project Outcome

This project demonstrates how CI/CD automation, containerization, Kubernetes deployment, and infrastructure monitoring can work together in a DevOps environment.

It provides practical experience in automating application delivery, managing Kubernetes workloads, monitoring infrastructure metrics, and displaying deployment information through a web dashboard.

## Author

**Kishore S.**

B.E. Computer Science and Engineering

J.J. College of Engineering and Technology

GitHub: [Kishoreselva22](https://github.com/Kishoreselva22)
