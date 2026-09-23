Zero-Touch DevOps Deployment Dashboard

A DevOps automation project that provides an end-to-end CI/CD pipeline and a live deployment dashboard.

The project automates the flow from a Git push to Docker image creation, security scanning, Docker Hub publishing, Kubernetes deployment, and deployment monitoring.

Architecture
Developer
    |
    | git push
    v
GitHub
    |
    v
GitHub Actions
    |
    +--> Docker Build
    |
    +--> Trivy Security Scan
    |
    +--> Docker Hub Push
    |
    v
Self-Hosted GitHub Actions Runner
    |
    v
Kubernetes (Minikube)
    |
    +--> Nginx Application
    |
    +--> Prometheus
    |
    +--> Grafana
    |
    v
FastAPI
    |
    v
Deployment Dashboard
Key Features
Automated CI/CD triggered by Git push
Docker image build and versioning
Trivy security scanning
Docker Hub image publishing
Self-hosted GitHub Actions runner
Automated Kubernetes deployment
Kubernetes rolling update and health verification
Multi-replica deployment
FastAPI backend
Live GitHub Actions status
Live Kubernetes deployment status
Prometheus and Grafana monitoring
Dashboard refreshes deployment information periodically
Technology Stack
Technology	Purpose
Linux	Development and automation environment
Git	Version control
GitHub	Source code hosting
GitHub Actions	CI/CD automation
Docker	Containerization
Trivy	Container security scanning
Docker Hub	Container image registry
Kubernetes	Container orchestration
Minikube	Local Kubernetes cluster
FastAPI	Backend API
Prometheus	Monitoring
Grafana	Visualization
Nginx	Web server
Python	Backend development
CI/CD Pipeline

The pipeline is triggered whenever code is pushed to the master branch.

Git Push
   |
   v
GitHub Actions
   |
   v
Build Docker Image
   |
   v
Trivy Security Scan
   |
   v
Push Image to Docker Hub
   |
   v
Self-Hosted Runner
   |
   v
Deploy to Kubernetes
   |
   v
Rollout Verification
   |
   v
Health Check
Dashboard

The dashboard displays:

Application status
CI/CD workflow status
Build status
Security scan status
Docker push status
Deployment status
Git branch
Kubernetes health
Ready replicas
Running pods
Available replicas

The dashboard obtains status information through the FastAPI backend from GitHub Actions and Kubernetes.

Kubernetes

The application runs as a multi-replica Kubernetes deployment.

Example deployment status:

Deployment: 5/5
Pods:       5/5
Health:     healthy

Kubernetes deployment updates are performed automatically by the self-hosted GitHub Actions runner.

Monitoring

Prometheus and Grafana are used to monitor the Kubernetes environment.

Monitoring includes:

CPU utilization
Memory utilization
Target health
FastAPI Backend

The FastAPI backend provides APIs for the dashboard.

GitHub Actions Status
GET /api/status

Returns information such as:

Workflow name
Workflow status
Conclusion
Commit SHA
Branch
Kubernetes Status
GET /api/kubernetes

Returns:

Deployment name
Replica count
Ready replicas
Available replicas
Running pods
Health status
Project Structure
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
├── index.html
├── Dockerfile
└── README.md
How It Works
Developer pushes code to GitHub.
GitHub Actions starts the CI/CD workflow.
Docker builds the application image.
Trivy scans the image for HIGH and CRITICAL vulnerabilities.
The image is tagged using the Git commit SHA.
The image is pushed to Docker Hub.
The self-hosted runner receives the deployment job.
Kubernetes updates the application image.
Kubernetes rollout status is verified.
Pods are checked for successful deployment.
A health check verifies the deployed application.
FastAPI retrieves GitHub Actions and Kubernetes status.
The dashboard displays the current deployment state.
Project Outcome

The project demonstrates an automated DevOps workflow where a Git push can trigger the complete build, security scanning, image publishing, Kubernetes deployment, and deployment verification process.

Author

Kishore S.

B.E. Computer Science and Engineering
J.J. College of Engineering and Technology
