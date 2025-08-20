# src/clean_data.py

import pandas as pd
import os

def clean_neo_data():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    input_path = os.path.abspath(os.path.join(base_dir, "..", "data", "raw", "neo_data.csv"))
    output_path = os.path.abspath(os.path.join(base_dir, "..", "data", "raw", "neo_data_cleaned.csv"))

    try:
        df = pd.read_csv(input_path)
        print(f"[*] Loaded {len(df)} records")

        # Print available columns for debug
        print(f"[*] Columns: {df.columns.tolist()}")

        # Convert close-approach date
        if 'cd' in df.columns:
            df['cd'] = pd.to_datetime(df['cd'], errors='coerce')

        # Convert numeric fields (check if they exist first)
        numeric_cols = ['dist', 'v_rel']
        for col in numeric_cols:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce')

        # Drop missing values in essential columns
        essential_cols = ['cd', 'dist', 'v_rel']
        df.dropna(subset=essential_cols, inplace=True)

        # Sort by date
        df = df.sort_values(by='cd')

        # Save cleaned file
        df.to_csv(output_path, index=False)
        print(f"[✓] Cleaned data saved to {output_path} ({len(df)} records remaining)")

    except Exception as e:
        print(f"[!] Error during cleaning: {e}")

if __name__ == "__main__":
    clean_neo_data()
