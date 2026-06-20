🚀 Snowflake ETL Pipeline







📌 Overview

This project demonstrates an end-to-end ETL (Extract, Transform, Load) pipeline using Python and Snowflake.

The pipeline extracts user data from a REST API, stores it as CSV, loads it into Snowflake, performs transformations, and generates analytics-ready datasets.

🏗️ Architecture
                +------------------+
                |   Public API     |
                | JSONPlaceholder  |
                +--------+---------+
                         |
                         v
                +------------------+
                |   extract.py     |
                | Extract JSON     |
                +--------+---------+
                         |
                         v
                +------------------+
                |    users.csv     |
                +--------+---------+
                         |
                         v
                +------------------+
                |    load.py       |
                | Load to Snowflake|
                +--------+---------+
                         |
                         v
                +------------------+
                |    USERS_RAW     |
                +--------+---------+
                         |
                         v
                +------------------+
                |  transform.py    |
                +--------+---------+
                         |
                         v
                +------------------+
                |   USERS_CLEAN    |
                +--------+---------+
                         |
                         v
                +------------------+
                |  analytics.py    |
                +------------------+
🔄 ETL Workflow
flowchart TD

A[REST API] --> B[Extract Data]
B --> C[users.csv]
C --> D[Load to Snowflake]
D --> E[USERS_RAW]
E --> F[Transform Data]
F --> G[USERS_CLEAN]
G --> H[Analytics]
🛠️ Tech Stack
Technology	Purpose
Python	ETL Development
Requests	API Extraction
Pandas	Data Processing
Snowflake	Data Warehouse
SQL	Data Transformation
Git	Version Control
GitHub	Repository Hosting
📂 Project Structure
snowflake-etl/

├── data/
│   └── users.csv

├── extract.py
├── load.py
├── transform.py
├── analytics.py
├── main.py

├── requirements.txt
├── .env
├── .gitignore
└── README.md
🔍 Data Transformation
Before
ID	NAME	EMAIL
1	Leanne Graham	Sincere@april.biz
After
ID	NAME	EMAIL	EMAIL_DOMAIN
1	LEANNE GRAHAM	sincere@april.biz	april.biz
Transformations Applied

✅ Convert names to uppercase

✅ Convert emails to lowercase

✅ Extract email domains

✅ Create analytics-ready table

▶️ Running the Project
Create Virtual Environment
python -m venv venv
Activate

Windows

venv\Scripts\activate
Install Dependencies
pip install -r requirements.txt
Run Complete Pipeline
python main.py
📊 Pipeline Execution
Extract Data
      ↓
Generate CSV
      ↓
Load to Snowflake
      ↓
Create USERS_RAW
      ↓
Transform Data
      ↓
Create USERS_CLEAN
      ↓
Analytics
🎯 Learning Outcomes
REST API Integration
Data Extraction
Data Loading into Snowflake
SQL Transformations
ETL Design Patterns
Environment Variable Management
Git & GitHub Workflow
🚀 Future Enhancements
Apache Airflow Integration
Snowflake Stage + COPY INTO
Automated Scheduling
Logging & Monitoring
AWS Deployment
👨‍💻 Author

Dipayan Lodh

Aspiring Data Engineer | Python | SQL | Snowflake | Airflow
