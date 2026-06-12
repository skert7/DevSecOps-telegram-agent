# AI DevSecOps Telegram Agent

## Project Overview

This project is a Telegram-controlled AI DevSecOps agent capable of interacting with a DevSecOps pipeline from Telegram.

The objective is to control CI/CD actions, launch security scans, consult logs, deploy an application, and receive security notifications using Telegram commands.

## Architecture

Telegram User → Telegram Bot → AI Agent → GitLab CI/CD → Docker → Security Tools

## Main Features

### Telegram Commands

| Command | Description |
|---|---|
| `/start` | Start the Telegram bot |
| `/help` | Show available commands |
| `/status` | Show GitLab pipeline and Docker status |
| `/run_pipeline` | Launch a GitLab CI/CD pipeline |
| `/stop_pipeline` | Stop the latest GitLab pipeline |
| `/retry_pipeline` | Retry the latest failed or canceled pipeline |
| `/scan` | Launch security scans |
| `/deploy` | Deploy the application using Docker Compose |
| `/logs` | Show latest GitLab job logs |
| `/critical_alert` | Generate a demo critical alert |

## DevSecOps Security Features

The project includes the following security checks:

- SAST scan using Bandit
- Dependency vulnerability scan using pip-audit
- Dockerfile security scan
- Secret detection scan
- GitLab CI/CD security pipeline

## Project Structure

```text
ai-devsecops-telegram-agent/
├── agent/
│   ├── __init__.py
│   ├── agent.py
│   ├── docker_deploy.py
│   └── gitlab_client.py
├── app/
│   └── app.py
├── bot/
│   ├── __init__.py
│   └── bot.py
├── docker/
├── docs/
├── screenshots/
├── scripts/
│   └── install.sh
├── security/
│   ├── __init__.py
│   └── scanner.py
├── .env.example
├── .gitignore
├── .gitlab-ci.yml
├── Dockerfile
├── docker-compose.yml
├── README.md
└── requirements.txt
