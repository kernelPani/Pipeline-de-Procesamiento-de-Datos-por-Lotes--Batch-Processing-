import pandas as pd
import os
from datetime import datetime

def generate_excel_report(processed_data, output_dir):
    """
    Generates an Excel report from the processed data.
    
    Args:
        processed_data (dict): Output from the processing step.
        output_dir (str): Directory to save the report.
        
    Returns:
        str: Path to the generated report.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    report_filename = f"Financial_Report_{timestamp}.xlsx"
    report_path = os.path.join(output_dir, report_filename)
    
    print(f"[Report] Generating report at {report_path}...")
    
    summary_df = processed_data['summary_by_category']
    valid_txns = processed_data['valid_transactions']
    stats = processed_data['stats']
    
    # Create Stats DataFrame
    stats_df = pd.DataFrame([stats])
    
    try:
        with pd.ExcelWriter(report_path, engine='openpyxl') as writer:
            summary_df.to_excel(writer, sheet_name='Category Summary', index=False)
            stats_df.to_excel(writer, sheet_name='Daily Stats', index=False)
            valid_txns.to_excel(writer, sheet_name='All Valid Transactions', index=False)
            
        print("[Report] Report generated successfully.")
        return report_path
    except Exception as e:
        print(f"[Report] Error generating report: {e}")
        return None
