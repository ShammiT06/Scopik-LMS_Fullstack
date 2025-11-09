from django.apps import AppConfig
import sys

import os

def ready(self):
    if os.environ.get("RUN_MAIN") != "true":
        return
    from .scheduler import start_scheduler
    start_scheduler()
