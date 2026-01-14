import pandas as pd

def process_transactions(df):
    """
    Processes the raw transaction data to calculate metrics.
    
    Args:
        df (pd.DataFrame): Raw transaction data.
        
    Returns:
        dict: A dictionary containing 'summary' (DataFrame) and 'daily_stats' (dict).
    """
    print("[Process] Starting data processing...")
    
    # Ensure Date is datetime
    df['Date'] = pd.to_datetime(df['Date'])
    
    # 1. Filter for 'Completed' transactions only
    valid_txns = df[df['Status'] == 'Completed'].copy()
    print(f"[Process] Filtered {len(df) - len(valid_txns)} non-completed transactions.")
    
    # 2. Group by Category
    summary_by_category = valid_txns.groupby('Category').agg(
        TotalAmount=('Amount', 'sum'),
        TransactionCount=('TransactionID', 'count'),
        AvgAmount=('Amount', 'mean')
    ).reset_index()
    
    # 3. Calculate daily stats
    total_volume = valid_txns['Amount'].sum()
    tx_count = len(valid_txns)
    largest_txn = valid_txns.loc[valid_txns['Amount'].idxmax()] if not valid_txns.empty else None
    
    stats = {
        'total_volume': total_volume,
        'transaction_count': tx_count,
        'largest_transaction_id': largest_txn['TransactionID'] if largest_txn is not None else None,
        'largest_transaction_amount': largest_txn['Amount'] if largest_txn is not None else 0
    }
    
    print("[Process] Processing complete.")
    return {
        'summary_by_category': summary_by_category,
        'stats': stats,
        'valid_transactions': valid_txns
    }
