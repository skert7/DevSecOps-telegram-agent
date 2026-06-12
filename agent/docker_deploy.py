import subprocess
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent


class DockerDeployer:
    def deploy(self):
        try:
            result = subprocess.run(
                ["docker", "compose", "up", "-d", "--build"],
                cwd=BASE_DIR,
                capture_output=True,
                text=True,
                timeout=180
            )

            if result.returncode == 0:
                return (
                    "Deployment completed successfully.\n\n"
                    "Docker Compose executed:\n"
                    "docker compose up -d --build\n\n"
                    f"Output:\n{result.stdout[-3000:]}"
                )

            return (
                "Deployment failed.\n\n"
                f"Error:\n{result.stderr[-3000:]}"
            )

        except Exception as e:
            return f"Deployment error: {e}"

    def status(self):
        try:
            result = subprocess.run(
                ["docker", "compose", "ps"],
                cwd=BASE_DIR,
                capture_output=True,
                text=True,
                timeout=30
            )

            if result.returncode == 0:
                return f"Docker containers:\n\n{result.stdout}"

            return f"Docker status error:\n{result.stderr}"

        except Exception as e:
            return f"Docker status error: {e}"
