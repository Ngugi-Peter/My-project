from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.models.task import Task
from app.notifications.reminders import send_deadline_reminder  

REMINDER_WINDOW = timedelta(minutes=10)


def send_due_reminders(db: Session):
    now = datetime.utcnow()
    tasks = (
        db.query(Task)
        .filter(Task.status == "pending")
        .filter(Task.reminder_sent == False)
        .filter(Task.deadline != None)
        .filter(Task.deadline > now)
        .filter(Task.deadline <= now + REMINDER_WINDOW)
        .all()
    )

    for task in tasks:
        try:
            send_deadline_reminder(task.user, task)
            task.reminder_sent = True
        except Exception as error:
            print(f"Could not send reminder for task {task.id}: {error}")

    db.commit()