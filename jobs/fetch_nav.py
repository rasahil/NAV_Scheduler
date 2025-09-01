# File: jobs/fetch_nav.py

import requests
from datetime import datetime
from config.db_config import MYSQL_CONFIG, TABLE_NAME, CREATE_TABLE_SQL
import mysql.connector

def fetch_and_store_nav():
    url = 'https://www.amfiindia.com/spages/NAVAll.txt'
    response = requests.get(url)
    lines = response.text.splitlines()

    header_found = False
    rows = []

    for line in lines:
        if not header_found:
            if line.startswith("Scheme Code;"):
                header_found = True
            continue

        if header_found and line.strip():
            parts = line.strip().split(';')
            if len(parts) < 6 or not parts[0].strip().isdigit():
                continue

            cleaned_parts = [p.strip() for p in parts[:6]]
            try:
                cleaned_parts[4] = float(cleaned_parts[4])
                cleaned_parts[5] = datetime.strptime(cleaned_parts[5], "%d-%b-%Y").date()
            except:
                continue

            rows.append(tuple(cleaned_parts))

    if not rows:
        print("No valid rows to insert.")
        return

    conn = mysql.connector.connect(**MYSQL_CONFIG)
    cursor = conn.cursor()
    cursor.execute(CREATE_TABLE_SQL)

    insert_sql = f'''
        INSERT INTO {TABLE_NAME} 
        (scheme_code, isin_div_payout_growth, isin_reinvestment, scheme_name, nav, date)
        VALUES (%s, %s, %s, %s, %s, %s)
    '''

    cursor.executemany(insert_sql, rows)
    conn.commit()
    print(f"Inserted {cursor.rowcount} rows on {datetime.now().isoformat()}")

    cursor.close()
    conn.close()