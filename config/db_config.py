# File: config/db_config.py

import os
from dotenv import load_dotenv

load_dotenv()

MYSQL_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASS', ''),
    'database': os.getenv('DB_NAME', 'mutualf_tm'),
    'port': int(os.getenv('DB_PORT', 3306))
}

TABLE_NAME = 'nav_data'

CREATE_TABLE_SQL = f'''
CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
    scheme_code VARCHAR(20),
    isin_div_payout_growth VARCHAR(20),
    isin_reinvestment VARCHAR(20),
    scheme_name TEXT,
    nav FLOAT,
    date DATE
)
'''