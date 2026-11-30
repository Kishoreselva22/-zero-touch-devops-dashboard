import os
import subprocess
import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Zero-Touch DevOps Dashboard API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
REPO = "Kishoreselva22/-zero-touch-devops-dashboard"

KUBECTL = os.getenv("KUBECTL", "kubectl")
KUBECONFIG = os.getenv(
    "KUBECONFIG",
    os.path.expanduser("~/.kube/config")
)


@app.get("/")
def root():
    return {"message": "Zero-Touch DevOps Dashboard API is running"}


@app.get("/api/status")
async def status():

    headers = {
        "Accept": "application/vnd.github+json"
    }

    if GITHUB_TOKEN:
        headers["Authorization"] = f"Bearer {GITHUB_TOKEN}"

    url = f"https://api.github.com/repos/{REPO}/actions/runs"

    try:
        async with httpx.AsyncClient(timeout=15) as client:
            response = await client.get(url, headers=headers)

        response.raise_for_status()
        data = response.json()

        if not data.get("workflow_runs"):
            return {"error": "No GitHub Actions runs found"}

        latest_run = data["workflow_runs"][0]

        return {
            "workflow": latest_run["name"],
            "status": latest_run["status"],
            "conclusion": latest_run["conclusion"],
            "commit": latest_run["head_sha"],
            "branch": latest_run["head_branch"]
        }

    except httpx.HTTPStatusError as e:
        return {
            "error": "GitHub API request failed",
            "status_code": e.response.status_code
        }
    except Exception as e:
        return {
            "error": "Unable to fetch GitHub Actions status",
            "details": str(e)
        }


@app.get("/api/kubernetes")
def kubernetes_status():

    env = os.environ.copy()
    env["KUBECONFIG"] = KUBECONFIG

    try:
        deployment = subprocess.run(
            [
                KUBECTL,
                "get",
                "deployment",
                "zero-touch-dashboard",
                "-o",
                "jsonpath={.status.readyReplicas},{.status.replicas},{.status.availableReplicas}"
            ],
            capture_output=True,
            text=True,
            check=True,
            env=env
        )

        values = deployment.stdout.strip().split(",")

        ready = int(values[0] or 0)
        replicas = int(values[1] or 0)
        available = int(values[2] or 0)

        pods = subprocess.run(
            [
                KUBECTL,
                "get",
                "pods",
                "-l",
                "app=zero-touch-dashboard",
                "--field-selector=status.phase=Running",
                "--no-headers"
            ],
            capture_output=True,
            text=True,
            check=True,
            env=env
        )

        running_pods = len(
            [line for line in pods.stdout.strip().splitlines() if line]
        )

        return {
            "deployment": "zero-touch-dashboard",
            "replicas": replicas,
            "ready_replicas": ready,
            "available_replicas": available,
            "running_pods": running_pods,
            "health": (
                "healthy"
                if ready == replicas and running_pods == replicas
                else "degraded"
            )
        }

    except Exception as e:
        return {
            "error": "Unable to get Kubernetes status",
            "details": str(e)
        }
