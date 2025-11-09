from apscheduler.schedulers.background import BackgroundScheduler
from django_apscheduler.jobstores import DjangoJobStore
from .enrollment import enroll_students_function

scheduler = BackgroundScheduler()
scheduler_started = False

def start_scheduler():
    global scheduler_started
    if scheduler_started:
        return

    if not scheduler.running:
        if "default" not in scheduler._jobstores:
            scheduler.add_jobstore(DjangoJobStore(), "default")

        scheduler.add_job(
            enroll_students_function,
            "interval",
            hours=12,
            name="Periodic student enrollment",
            replace_existing=True,
        )
        scheduler.start()

    scheduler_started = True
