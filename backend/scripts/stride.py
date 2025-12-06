import pandas as pd
import re

def process(df, season):
    # Logic from STRIDE_formatter.ipynb
    
    # Header adjustment
    df.columns = df.iloc[1]
    df = df.iloc[2:].reset_index(drop=True)
    
    # Size normalization
    if 'Size' in df.columns:
        df['Size'] = df['Size'].astype(str).str.strip().replace("XXL", "2XL")
        
    # Season assignment
    df['Season'] = season
    
    # Item Name replacement
    if 'Item Name' in df.columns:
        df['Item Name'] = df['Item Name'].replace({
            'T-SHIRTS' : 'T-SHIRT',
            'TSHIRTS' : 'T-SHIRT',
            'SWEATSHIRT' : 'SWEAT SHIRT',
        })
        
    # Rate discount
    df['rat_dis%'] = 5
    
    # Extract Bill No for filename
    try:
        number = df['Bill No'].iloc[0]
    except:
        number = "output"
        
    output_filename = f"{number}_STRIDE.xlsx"
    
    return df, output_filename
