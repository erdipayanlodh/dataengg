import os

print("Step 1: Extracting data...")
os.system("python extract.py")

print("Step 2: Loading data...")
os.system("python load.py")

print("Step 3: Transforming data...")
os.system("python transform.py")

print("ETL Pipeline Completed!")