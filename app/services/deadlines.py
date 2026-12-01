import logging
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.models.task import Task
from app.models.user import User
from app.notifications.notification_service import send_deadline_reminder

logger = logging.getLogger(__name__)

GRACE_PERIOD = timedelta(minutes=5)
REMINDER_WINDOW = timedelta(minutes=10)


def check_expired_tasks(db: Session):
    now = datetime.utcnow()
    tasks = (
        db.query(Task)
        .filter(
            Task.status == "pending",
            Task.deadline.isnot(None),
            Task.deadline < now - GRACE_PERIOD,
        )
        .all()
    )
    for task in tasks:
        task.status = "missed"
    db.commit()


def send_due_reminders(db: Session):
    now = datetime.utcnow()
    tasks = (
        db.query(Task)
        .filter(
            Task.status == "pending",
            Task.reminder_sent.is_(False),
            Task.deadline.isnot(None),
            Task.deadline > now,
            Task.deadline <= now + REMINDER_WINDOW,
        )
        .all()
    )
    for task in tasks:
        task_id = task.id
        try:
            user = db.get(User, task.user_id)
            if user is None:
                continue
            send_deadline_reminder(user, task)
            task.reminder_sent = True
            db.commit()
        except Exception:
            db.rollback()
            logger.exception("Could not send reminder for task %s", task_id)