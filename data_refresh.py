import schedule
import time
import subprocess

def run_pipeline():
    print("Starting data refresh pipeline...")

    # Run cleaning and preparation
    subprocess.run(["python", "load_and_prepare_data.py"], check=True)

    # Run sales analysis
    subprocess.run(["python", "sales_analysis.py"], check=True)

    # Generate report (charts + PDF)
    subprocess.run(["python", "generate_report.py"], check=True)

    print("Data refresh pipeline completed!")

# Schedule the pipeline daily at 2:00 AM
schedule.every().day.at("02:00").do(run_pipeline)

print("Scheduler started, waiting for next run at 2:00 AM daily...")

while True:
    schedule.run_pending()
    time.sleep(60)  # wait one minute
