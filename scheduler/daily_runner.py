# File: scheduler/daily_runner.py

import sys
import os
import logging
from apscheduler.schedulers.blocking import BlockingScheduler

# Ensure project root is in sys.path for reliable imports
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from jobs.fetch_nav import fetch_and_store_nav

# Setup logging
log_dir = os.path.join(PROJECT_ROOT, 'data', 'logs')
os.makedirs(log_dir, exist_ok=True)
log_file = os.path.join(log_dir, 'nav_scheduler.log')

logging.basicConfig(
    filename=log_file,
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(message)s'
)

scheduler = BlockingScheduler()
scheduler.add_job(fetch_and_store_nav, 'cron', hour=17, minute=50)

if __name__ == '__main__':
    logging.info("Starting NAV fetch scheduler for MySQL at 17:50 PM daily...")
    print("Starting NAV fetch scheduler for MySQL at 17:50 PM daily...")
    scheduler.start()

# This script sets up a daily job to fetch and store NAV data from the AMFI website into a MySQL database.
# It uses the APScheduler library to run the job at 17:50 PM every day and logs each run to data/logs/nav_scheduler.log
