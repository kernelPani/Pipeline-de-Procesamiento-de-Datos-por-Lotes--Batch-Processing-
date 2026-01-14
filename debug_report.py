import pandas as pd
import os
import sys

# Add project root
sys.path.append(os.getcwd())

from src.etl import report

def test_report():
    print("Testing report generation...")
    
    # Mock data
    summary_df = pd.DataFrame({'Category': ['A', 'B'], 'Amount': [100, 200]})
    stats = {'total_volume': 300, 'transaction_count': 2}
    valid_txns = pd.DataFrame({'ID': [1, 2], 'Amount': [100, 200]})
    
    processed_data = {
        'summary_by_category': summary_df,
        'stats': stats,
        'valid_transactions': valid_txns
    }
    
    output_dir = 'data/reports'
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    try:
        path = report.generate_excel_report(processed_data, output_dir)
        print(f"Report generated at: {path}")
    except Exception as e:
        print(f"Report FAILED: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_report()
