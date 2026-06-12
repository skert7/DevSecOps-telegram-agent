import os
from pathlib import Path

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

from agent.agent import DevSecOpsAgent


BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"

load_dotenv(ENV_PATH)

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

agent = DevSecOpsAgent()


def notify(title, message):
    return (
        f"DevSecOps Notification\n\n"
        f"{title}\n\n"
        f"{message}"
    )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        notify(
            "Agent started",
            "AI DevSecOps Telegram Agent is online.\n\nUse /help to see available commands."
        )
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(agent.help())


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    result = agent.get_status()
    await update.message.reply_text(
        notify(
            "Status report",
            result
        )
    )


async def run_pipeline(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        notify(
            "Pipeline request received",
            "Launching GitLab CI/CD pipeline..."
        )
    )

    result = agent.run_pipeline()

    if "successfully" in result.lower():
        title = "Pipeline started successfully"
    else:
        title = "Pipeline error"

    await update.message.reply_text(
        notify(
            title,
            result
        )
    )


async def stop_pipeline(update: Update, context: ContextTypes.DEFAULT_TYPE):
    result = agent.stop_pipeline()

    await update.message.reply_text(
        notify(
            "Pipeline stop notification",
            result
        )
    )


async def retry_pipeline(update: Update, context: ContextTypes.DEFAULT_TYPE):
    result = agent.retry_pipeline()

    await update.message.reply_text(
        notify(
            "Pipeline retry notification",
            result
        )
    )


async def scan(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        notify(
            "Security scan started",
            "Launching SAST, dependency scan, Docker scan, and secret analysis..."
        )
    )

    result = agent.run_scan()

    if "ISSUES FOUND" in result:
        title = "Vulnerabilities detected"
    else:
        title = "Security scan passed"

    await update.message.reply_text(
        notify(
            title,
            result
        )
    )


async def deploy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        notify(
            "Deployment started",
            "Deploying the application using Docker Compose..."
        )
    )

    result = agent.deploy_application()

    if "successfully" in result.lower():
        title = "Deployment successful"
    else:
        title = "Deployment error"

    await update.message.reply_text(
        notify(
            title,
            result
        )
    )


async def logs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    result = agent.get_logs()

    await update.message.reply_text(
        notify(
            "Pipeline logs",
            result
        )
    )


async def critical_alert(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        notify(
            "Critical alert",
            "Demo critical alert generated.\n\n"
            "Example: suspicious deployment activity or high-severity vulnerability detected."
        )
    )


def main():
    if not TELEGRAM_BOT_TOKEN:
        raise ValueError(
            "Missing TELEGRAM_BOT_TOKEN. Check that .env exists in the project root."
        )

    app = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("run_pipeline", run_pipeline))
    app.add_handler(CommandHandler("stop_pipeline", stop_pipeline))
    app.add_handler(CommandHandler("retry_pipeline", retry_pipeline))
    app.add_handler(CommandHandler("scan", scan))
    app.add_handler(CommandHandler("deploy", deploy))
    app.add_handler(CommandHandler("logs", logs))
    app.add_handler(CommandHandler("critical_alert", critical_alert))

    print("Telegram bot is running with AI Agent layer and notifications...")
    app.run_polling()


if __name__ == "__main__":
    main()
