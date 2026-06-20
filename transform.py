# import snowflake.connector

# conn = snowflake.connector.connect(
#     user="DIPAYAN",
#     password="2hXytae3hHnxBXZ",
#     account="JRCOWIE-JD09974",
#     warehouse="COMPUTE_WH",
#     database="ETL_DB",
#     schema="RAW"
# )

# cursor = conn.cursor()

# cursor.execute("""
# CREATE OR REPLACE TABLE USERS_CLEAN AS
# SELECT
#     ID,
#     UPPER(NAME) AS NAME,
#     USERNAME,
#     EMAIL
# FROM USERS_RAW
# """)

# print("Transformation completed")

# cursor.close()
# conn.close()
import snowflake.connector
import pandas as pd

conn = snowflake.connector.connect(
    user="DIPAYAN",
    password="2hXytae3hHnxBXZ",
    account="JRCOWIE-JD09974",
    warehouse="COMPUTE_WH",
    database="ETL_DB",
    schema="RAW"
)

print("\n========== BEFORE TRANSFORMATION ==========\n")

before_df = pd.read_sql("""
SELECT *
FROM USERS_RAW
LIMIT 5
""", conn)

print(before_df)

cursor = conn.cursor()

cursor.execute("""
CREATE OR REPLACE TABLE USERS_CLEAN AS
SELECT
    ID,
    UPPER(NAME) AS NAME,
    USERNAME,
    LOWER(EMAIL) AS EMAIL,
    SPLIT_PART(EMAIL,'@',2) AS EMAIL_DOMAIN
FROM USERS_RAW
""")

print("\nTransformation Completed Successfully!\n")

print("\n========== AFTER TRANSFORMATION ==========\n")

after_df = pd.read_sql("""
SELECT *
FROM USERS_CLEAN
LIMIT 5
""", conn)

print(after_df)

cursor.close()
conn.close()