import snowflake.connector

conn = snowflake.connector.connect(
    user="DIPAYAN",
    password="2hXytae3hHnxBXZ",
    account="JRCOWIE-JD09974",
    warehouse="COMPUTE_WH",
    database="ETL_DB",
    schema="RAW"
)

cursor = conn.cursor()

cursor.execute("""
SELECT
    COUNT(*) AS TOTAL_USERS
FROM USERS_CLEAN
""")

for row in cursor:
    print(row)

cursor.close()
conn.close()