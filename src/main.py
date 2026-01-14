import schedule
import time
import os
import sys
import logging
from datetime import datetime

# Add project root to path to allow imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.etl import ingest, process, report
from src.utils import notifications

# Configure logging
LOG_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'logs')
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)

logging.basicConfig(
    filename=os.path.join(LOG_DIR, 'pipeline.log'),
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def run_pipeline():
    logging.info("Starting Batch Pipeline Job...")
    print("\n[Scheduler] Triggering pipeline job...")
    
    start_time = time.time()
    
    try:
        # Define paths
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        raw_dir = os.path.join(base_dir, 'data', 'raw')
        reports_dir = os.path.join(base_dir, 'data', 'reports')
        
        # 1. Ingest
        logging.info("Step 1: Ingestion")
        df_raw = ingest.generate_mock_data(num_records=500)
        raw_filepath = ingest.save_raw_data(df_raw, raw_dir)
        
        # 2. Process
        # In a real scenario, we might read the file back to ensure decoupling
        logging.info("Step 2: Processing")
        df_loaded = ingest.load_data(raw_filepath)
        processed_data = process.process_transactions(df_loaded)
        
        # 3. Report
        logging.info("Step 3: Reporting")
        report_path = report.generate_excel_report(processed_data, reports_dir)
        
        # 4. Notify
        if report_path:
            logging.info("Step 4: Notification")
            subject = f"Daily Financial Report - {datetime.now().strftime('%Y-%m-%d')}"
            body = f"The night batch processing has completed successfully.\n\nStats:\nTotal Volume: ${processed_data['stats']['total_volume']:,.2f}\nTransactions: {processed_data['stats']['transaction_count']}"
            notifications.send_email_notification(subject, body, report_path)
            
        logging.info("Pipeline completed successfully.")
        print(f"[Scheduler] Job finished in {time.time() - start_time:.2f} seconds.\nWaiting for next schedule...")
        
    except Exception as e:
        logging.error(f"Pipeline failed: {e}")
        print(f"[Scheduler] ERROR: {e}")
        notifications.send_email_notification("Pipeline FAILURE", f"Error details: {e}")

if __name__ == "__main__":
    print("Batch Processing Pipeline Scheduler Started")
    print("Press Ctrl+C to exit.")
    
    # Schedule the job
    # For demonstration, we run it every 30 seconds.
    # In production, this would be .every().day.at("01:00")
    schedule.every(30).seconds.do(run_pipeline)
    
    # Run once immediately for instant gratification/verification
    run_pipeline()
    
    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nScheduler stopped by user.")
