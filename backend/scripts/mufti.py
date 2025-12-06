import pandas as pd
import re

def process(df):
    # Logic from MUFTI_formatter.ipynb
    
    # Header adjustment
    df.columns = df.iloc[1]
    df = df.iloc[2:].reset_index(drop=True)
    
    # Size normalization
    if 'Size' in df.columns:
        df['Size'] = df['Size'].astype(str).str.strip().replace("XXL", "2XL")
        
    # Pattern replacement
    if 'Pattern' in df.columns:
        patterns = {
            'H/S': 'H/S',
            'F/S': 'F/S',
            'S/L': 'S/L'
        }
        for pat, val in patterns.items():
            df.loc[df['Pattern'].astype(str).str.contains(pat, na=False), 'Pattern'] = val

    # Extract Bill No for filename
    try:
        number = df['Bill No'].iloc[0]
    except:
        number = "output"
        
    output_filename = f"{number}_MUFTI.xlsx"
    
    return df, output_filename
