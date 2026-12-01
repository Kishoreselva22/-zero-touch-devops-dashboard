
## Run the Complete Dashboard Locally

### 1. Start the FastAPI Backend

Open a terminal:

```bash
cd ~/zero-touch-devops-dashboard/backend
source venv/bin/activate
read -rsp "Paste your GitHub token: " GITHUB_TOKEN
echo
export GITHUB_TOKEN
uvicorn main:app --host 0.0.0.0 --port 8000
```

Keep this terminal running.

### 2. Start the Frontend

Open another terminal:

```bash
cd ~/zero-touch-devops-dashboard
python3 -m http.server 8080
```

Keep this terminal running.

### 3. Open the Dashboard

Open your browser:

- Dashboard: http://localhost:8080
- Backend API: http://localhost:8000/api/status
- Kubernetes API: http://localhost:8000/api/kubernetes
