import re
import subprocess
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent


class SecurityScanner:
    def run_command(self, command, timeout=120):
        try:
            result = subprocess.run(
                command,
                cwd=BASE_DIR,
                capture_output=True,
                text=True,
                timeout=timeout
            )

            output = result.stdout + "\n" + result.stderr

            if not output.strip():
                output = "No output."

            return result.returncode, output[-2500:]

        except FileNotFoundError:
            return 127, f"Command not found: {command[0]}"

        except Exception as e:
            return 1, f"Error: {e}"

    def sast_scan(self):
        code, output = self.run_command(
            ["bandit", "-r", "app", "bot", "agent", "security", "-ll"],
            timeout=120
        )

        status = "PASSED" if code == 0 else "ISSUES FOUND"
        return f"SAST Scan: {status}\n\n{output}"

    def dependency_scan(self):
        code, output = self.run_command(
            ["pip-audit", "-r", "requirements.txt"],
            timeout=120
        )

        status = "PASSED" if code == 0 else "ISSUES FOUND"
        return f"Dependency Scan: {status}\n\n{output}"

    def dockerfile_scan(self):
        dockerfile = BASE_DIR / "Dockerfile"

        if not dockerfile.exists():
            return "Docker Scan: FAILED\n\nDockerfile not found."

        content = dockerfile.read_text(errors="ignore")
        issues = []

        if "FROM python:3.11-slim" not in content:
            issues.append("Base image is not pinned to python:3.11-slim.")

        if "USER " not in content:
            issues.append("No non-root USER is defined in Dockerfile.")

        if "--no-cache-dir" not in content:
            issues.append("pip install does not use --no-cache-dir.")

        if issues:
            return "Docker Scan: ISSUES FOUND\n\n" + "\n".join(f"- {i}" for i in issues)

        return "Docker Scan: PASSED\n\nDockerfile follows basic security practices."

    def secret_scan(self):
        patterns = {
            "Telegram token": r"\b\d{8,12}:[A-Za-z0-9_-]{30,}\b",
            "GitLab token": r"\bglpat-[A-Za-z0-9_-]{20,}\b",
            "Generic API key": r"(?i)(api_key|apikey|secret|token|password)\s*=\s*['\"][^'\"]+['\"]"
        }

        findings = []

        ignored_dirs = {"env", "venv", ".git", "__pycache__"}
        ignored_files = {".env", ".env.example", "security_scan_report.txt"}

        for path in BASE_DIR.rglob("*"):
            if path.is_dir():
                continue

            if any(part in ignored_dirs for part in path.parts):
                continue

            if path.name in ignored_files:
                continue

            try:
                text = path.read_text(errors="ignore")
            except Exception:
                continue

            for name, pattern in patterns.items():
                matches = re.findall(pattern, text)
                if matches:
                    findings.append(f"{name} found in {path.relative_to(BASE_DIR)}")

        if findings:
            return "Secret Scan: ISSUES FOUND\n\n" + "\n".join(f"- {f}" for f in findings[:20])

        return "Secret Scan: PASSED\n\nNo obvious secrets found in project files."

    def run_all_scans(self):
        results = [
            "Security Scan Report",
            "====================",
            self.sast_scan(),
            self.dependency_scan(),
            self.dockerfile_scan(),
            self.secret_scan()
        ]

        report = "\n\n".join(results)

        report_path = BASE_DIR / "security_scan_report.txt"
        report_path.write_text(report)

        return report[-3900:]
