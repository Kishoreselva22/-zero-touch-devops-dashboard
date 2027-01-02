import os
import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from kubernetes import client, config

app = FastAPI(title="Zero-Touch DevOps Dashboard API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

REPO = "Kishoreselva22/-zero-touch-devops-dashboard"

@app.get("/")
def root():
    return {"message": "Zero-Touch DevOps Dashboard API is running"}

@app.get("/api/status")
async def status():
    try:
        async with httpx.AsyncClient(timeout=15) as session:
            response = await session.get(
                f"https://api.github.com/repos/{REPO}/actions/runs"
            )
            response.raise_for_status()
            runs = response.json().get("workflow_runs", [])

        if not runs:
            return {"error": "No workflow runs found"}

        run = runs[0]
        return {
            "workflow": run["name"],
            "status": run["status"],
            "conclusion": run["conclusion"],
            "commit": run["head_sha"],
            "branch": run["head_branch"]
        }
    except Exception as error:
        return {"error": str(error)}

@app.get("/api/kubernetes")
def kubernetes_status():
    try:
        config.load_incluster_config()
        apps = client.AppsV1Api()
        core = client.CoreV1Api()

        deployment = apps.read_namespaced_deployment(
            "zero-touch-dashboard", "default"
        )

        replicas = deployment.spec.replicas or 0
        ready = deployment.status.ready_replicas or 0
        available = deployment.status.available_replicas or 0

        pods = core.list_namespaced_pod(
            "default", label_selector="app=zero-touch-dashboard"
        )
        running = sum(
            1 for pod in pods.items if pod.status.phase == "Running"
        )

        return {
            "deployment": "zero-touch-dashboard",
            "replicas": replicas,
            "ready_replicas": ready,
            "available_replicas": available,
            "running_pods": running,
            "health": "healthy" if ready == replicas and replicas > 0 else "degraded"
        }
    except Exception as error:
        return {"error": str(error)}
