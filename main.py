"""
main.py
-------
The FastAPI application entrypoint.
"""

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(
    title="My FastAPI Application",
    description="A FastAPI application.",
    version="1. 0.0",
)


@app.get("/", response_class=HTMLResponse)
def read_root() -> str:
    """
    Human-facing route.
    Returns a simple HTML page (not JSON) so that opening this URL in a browser
    gives a readable, demo-friendly result instead of raw text.
    """
    html_content = f"""
    <html>
        <head>
            <title>API Title</title>
        </head>
        <body style="font-family: sans-serif; text-align: center; margin-top: 15%;">
            <h1>Hello from FastAPI</h1>
        </body>
    </html>
    """
    return html_content


@app.get("/health")
def health_check() -> dict:
    """
    Machine-facing route.

    Kubernetes (and most orchestration platforms) periodically calls a
    "health check" endpoint to decide if a running container is healthy.
    It expects a fast, predictable response - JSON with a simple status field
    is the standard convention, not an HTML page meant for humans.

    We will wire this exact endpoint into k8s/deployment.yaml in Section 6
    as a "liveness probe" and "readiness probe".
    """
    return {
        "status": "ok",
        "cloud_provider": "Local",
    }
