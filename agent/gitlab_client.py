import os
from pathlib import Path

import requests
from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


class GitLabClient:
    def __init__(self):
        self.gitlab_url = os.getenv("GITLAB_URL", "https://gitlab.com").rstrip("/")
        self.project_id = os.getenv("GITLAB_PROJECT_ID")
        self.token = os.getenv("GITLAB_TOKEN")
        self.ref = os.getenv("GITLAB_REF", "main")

        self.headers = {
            "PRIVATE-TOKEN": self.token
        }

    def is_configured(self):
        return (
            self.project_id
            and self.token
            and self.project_id != "your_project_id_here"
            and self.token != "your_gitlab_token_here"
        )

    def _latest_pipeline_data(self):
        url = f"{self.gitlab_url}/api/v4/projects/{self.project_id}/pipelines"

        response = requests.get(
            url,
            headers=self.headers,
            params={"per_page": 1},
            timeout=10
        )

        response.raise_for_status()
        pipelines = response.json()

        return pipelines[0] if pipelines else None

    def get_latest_pipeline(self):
        if not self.is_configured():
            return "GitLab is not configured yet. Add GITLAB_PROJECT_ID and GITLAB_TOKEN in .env."

        try:
            pipeline = self._latest_pipeline_data()

            if not pipeline:
                return "No pipelines found for this GitLab project."

            return (
                "Latest GitLab Pipeline:\n\n"
                f"ID: {pipeline.get('id')}\n"
                f"Status: {pipeline.get('status')}\n"
                f"Ref: {pipeline.get('ref')}\n"
                f"Created at: {pipeline.get('created_at')}\n"
                f"Web URL: {pipeline.get('web_url')}"
            )

        except Exception as e:
            return f"Error while getting pipeline status: {e}"

    def run_pipeline(self):
        if not self.is_configured():
            return "GitLab is not configured yet. Add GITLAB_PROJECT_ID and GITLAB_TOKEN in .env."

        url = f"{self.gitlab_url}/api/v4/projects/{self.project_id}/pipeline"

        try:
            response = requests.post(
                url,
                headers=self.headers,
                data={"ref": self.ref},
                timeout=10
            )

            response.raise_for_status()
            pipeline = response.json()

            return (
                "Pipeline launched successfully.\n\n"
                f"ID: {pipeline.get('id')}\n"
                f"Status: {pipeline.get('status')}\n"
                f"Ref: {pipeline.get('ref')}\n"
                f"Web URL: {pipeline.get('web_url')}"
            )

        except Exception as e:
            return f"Error while launching pipeline: {e}"

    def stop_latest_pipeline(self):
        if not self.is_configured():
            return "GitLab is not configured yet. Add GITLAB_PROJECT_ID and GITLAB_TOKEN in .env."

        try:
            pipeline = self._latest_pipeline_data()

            if not pipeline:
                return "No pipeline found to stop."

            pipeline_id = pipeline["id"]

            url = f"{self.gitlab_url}/api/v4/projects/{self.project_id}/pipelines/{pipeline_id}/cancel"

            response = requests.post(
                url,
                headers=self.headers,
                timeout=10
            )

            response.raise_for_status()
            data = response.json()

            return (
                "Pipeline stop requested.\n\n"
                f"ID: {data.get('id')}\n"
                f"Status: {data.get('status')}\n"
                f"Web URL: {data.get('web_url')}"
            )

        except Exception as e:
            return f"Error while stopping pipeline: {e}"

    def retry_latest_pipeline(self):
        if not self.is_configured():
            return "GitLab is not configured yet. Add GITLAB_PROJECT_ID and GITLAB_TOKEN in .env."

        try:
            pipeline = self._latest_pipeline_data()

            if not pipeline:
                return "No pipeline found to retry."

            pipeline_id = pipeline["id"]

            url = f"{self.gitlab_url}/api/v4/projects/{self.project_id}/pipelines/{pipeline_id}/retry"

            response = requests.post(
                url,
                headers=self.headers,
                timeout=10
            )

            response.raise_for_status()
            data = response.json()

            return (
                "Pipeline retry requested.\n\n"
                f"ID: {data.get('id')}\n"
                f"Status: {data.get('status')}\n"
                f"Web URL: {data.get('web_url')}"
            )

        except Exception as e:
            return f"Error while retrying pipeline: {e}"

    def get_latest_logs(self):
        if not self.is_configured():
            return "GitLab is not configured yet. Add GITLAB_PROJECT_ID and GITLAB_TOKEN in .env."

        try:
            pipeline = self._latest_pipeline_data()

            if not pipeline:
                return "No pipelines found."

            pipeline_id = pipeline["id"]

            jobs_url = f"{self.gitlab_url}/api/v4/projects/{self.project_id}/pipelines/{pipeline_id}/jobs"

            jobs_response = requests.get(
                jobs_url,
                headers=self.headers,
                timeout=10
            )

            jobs_response.raise_for_status()
            jobs = jobs_response.json()

            if not jobs:
                return f"No jobs found for pipeline {pipeline_id}. The pipeline may still be starting."

            jobs_summary = []

            for job in jobs:
                jobs_summary.append(
                    f"- {job.get('name')} | status: {job.get('status')} | stage: {job.get('stage')}"
                )

            latest_job = jobs[0]
            job_id = latest_job["id"]
            job_name = latest_job.get("name")
            job_status = latest_job.get("status")

            trace_url = f"{self.gitlab_url}/api/v4/projects/{self.project_id}/jobs/{job_id}/trace"

            trace_response = requests.get(
                trace_url,
                headers=self.headers,
                timeout=10
            )

            logs = ""

            if trace_response.status_code == 200:
                logs = trace_response.text.strip()

            if not logs:
                return (
                    f"Pipeline {pipeline_id} jobs:\n\n"
                    + "\n".join(jobs_summary)
                    + "\n\n"
                    f"Latest job selected:\n"
                    f"Job ID: {job_id}\n"
                    f"Job name: {job_name}\n"
                    f"Job status: {job_status}\n\n"
                    "No log trace is available yet. Wait a few seconds and run /logs again."
                )

            return (
                f"Latest logs from pipeline {pipeline_id}\n"
                f"Job: {job_name}\n"
                f"Status: {job_status}\n\n"
                f"{logs[-3500:]}"
            )

        except Exception as e:
            return f"Error while getting logs: {e}"
