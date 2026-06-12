from agent.gitlab_client import GitLabClient
from agent.docker_deploy import DockerDeployer
from security.scanner import SecurityScanner


class DevSecOpsAgent:
    """
    AI DevSecOps Agent.

    This layer receives Telegram commands and decides which DevSecOps action to perform.
    """

    def __init__(self):
        self.gitlab = GitLabClient()
        self.docker = DockerDeployer()
        self.scanner = SecurityScanner()

    def get_status(self):
        gitlab_status = self.gitlab.get_latest_pipeline()
        docker_status = self.docker.status()

        return (
            "Telegram Bot: Online\n"
            "AI Agent: Active\n\n"
            f"{gitlab_status}\n\n"
            f"{docker_status}"
        )

    def run_pipeline(self):
        return self.gitlab.run_pipeline()

    def stop_pipeline(self):
        return self.gitlab.stop_latest_pipeline()

    def retry_pipeline(self):
        return self.gitlab.retry_latest_pipeline()

    def run_scan(self):
        return self.scanner.run_all_scans()

    def deploy_application(self):
        return self.docker.deploy()

    def get_logs(self):
        return self.gitlab.get_latest_logs()

    def help(self):
        return (
            "AI DevSecOps Telegram Agent Commands:\n\n"
            "/start - Start the bot\n"
            "/status - Show GitLab and Docker status\n"
            "/run_pipeline - Launch GitLab CI/CD pipeline\n"
            "/stop_pipeline - Stop the latest GitLab pipeline\n"
            "/retry_pipeline - Retry the latest failed/canceled pipeline\n"
            "/scan - Launch SAST, dependency, Docker, and secret scans\n"
            "/deploy - Deploy the application with Docker\n"
            "/logs - Show latest GitLab job logs\n"
            "/critical_alert - Generate a demo critical alert\n"
            "/help - Show this help menu"
        )
