import pandas as pd
from faker import Faker
import random
import os
from datetime import datetime, timedelta

def generate_mock_data(num_records=100, date_str=None):
    """
    Generates mock financial transaction data.
    
    Args:
        num_records (int): Number of records to generate.
        date_str (str): Date string (YYYY-MM-DD) for the transactions. 
                        If None, uses today's date.
    
    Returns:
        pd.DataFrame: DataFrame containing the mock data.
    """
    fake = Faker()
    
    if date_str:
        base_date = datetime.strptime(date_str, "%Y-%m-%d")
    else:
        base_date = datetime.now()
        
    data = []
    
    categories = ['Food', 'Transport', 'Utilities', 'Entertainment', 'Healthcare', 'Salary', 'Investment']
    statuses = ['Completed', 'Pending', 'Failed']
    
    for _ in range(num_records):
        # Random time within the day
        time_offset = random.randint(0, 86400)
        txn_date = base_date + timedelta(seconds=time_offset)
        
        record = {
            'TransactionID': fake.uuid4(),
            'Date': txn_date.strftime("%Y-%m-%d %H:%M:%S"),
            'Category': random.choice(categories),
            'Amount': round(random.uniform(-500.0, 3000.0), 2),
            'Description': fake.sentence(nb_words=4),
            'Status': random.choice(statuses)
        }
        data.append(record)
        
    df = pd.DataFrame(data)
    return df

def save_raw_data(df, output_dir):
    """
    Saves the DataFrame to a CSV file in the specified directory.
    
    Args:
        df (pd.DataFrame): Data to save.
        output_dir (str): Directory to save the file.
        
    Returns:
        str: Path to the saved file.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    filename = f"transactions_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    filepath = os.path.join(output_dir, filename)
    
    df.to_csv(filepath, index=False)
    print(f"[Ingest] Generator: Data saved to {filepath}")
    return filepath

def load_data(filepath):
    """
    Loads data from a CSV file.
    
    Args:
        filepath (str): Path to the CSV file.
        
    Returns:
        pd.DataFrame: Loaded data.
    """
    print(f"[Ingest] Loader: Reading from {filepath}")
    return pd.read_csv(filepath)
