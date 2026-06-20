import pandas as pd
import snowflake.connector

# Read CSV
df = pd.read_csv("data/users.csv")

# Connect to Snowflake
conn = snowflake.connector.connect(
    user="DIPAYAN",
    password="2hXytae3hHnxBXZ",
    account="JRCOWIE-JD09974",
    warehouse="COMPUTE_WH",
    database="ETL_DB",
    schema="RAW"
)
#2hXytae3hHnxBXZ
cursor = conn.cursor()

# Insert rows
for _, row in df.iterrows():
    cursor.execute(
        """
        INSERT INTO USERS_RAW
        (ID, NAME, USERNAME, EMAIL)
        VALUES (%s, %s, %s, %s)
        """,
        (
            int(row["id"]),
            row["name"],
            row["username"],
            row["email"]
        )
    )

conn.commit()

print(f"{len(df)} rows loaded successfully")

cursor.close()
conn.close()