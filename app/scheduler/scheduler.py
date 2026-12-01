import logging
from apscheduler.schedulers.background import BackgroundScheduler
from app.database import SessionLocal
from app.services.deadlines import check_expired_tasks, send_due_reminders

logger = logging.getLogger(__name__)
scheduler = BackgroundScheduler()


def reminder_job():
    db = SessionLocal()
    try:
        send_due_reminders(db)
    except Exception:
        db.rollback()
        logger.exception("Reminder job failed")
    finally:
        db.close()


def missed_task_job():
    db = SessionLocal()
    try:
        check_expired_tasks(db)
    except Exception:
        db.rollback()
        logger.exception("Missed task job failed")
    finally:
        db.close()


def start_scheduler():
    scheduler.add_job(
        reminder_job,
        "interval",
        minutes=1,
        id="reminder_job",
        max_instances=1,
        coalesce=True,
        replace_existing=True,
    )
    scheduler.add_job(
        missed_task_job,
        "interval",
        minutes=1,
        id="missed_task_job",
        max_instances=1,
        coalesce=True,
        replace_existing=True,
    )
    if not scheduler.running:
        scheduler.start()