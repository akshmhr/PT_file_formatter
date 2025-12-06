import pandas as pd
import re

def process(df, original_filename):
    # Logic from USPA_Reformator.ipynb
    
    # USPA doesnt seem to need header adjustment like others (df.iloc[1]), 
    # the script directly used pd.read_excel(path). 
    # Assuming standard header row 0.
    
    df['BRAND'] = "U.S.POLO ASSN."
    
    # Season logic from script
    # season = df.loc[1, 'SEASON'] -> referenced but overwritten
    df['SEASON'] = "AW-25"
    
    # Size replacement
    if 'SIZE' in df.columns:
        df['SIZE'] = df['SIZE'].replace('XXL', '2XL')
        
    # Colour Code replacement
    if 'Colour Code' in df.columns:
        df['Colour Code'] = df['Colour Code'].replace({
            'FS' : 'F/S' ,
            'HS' : 'H/S'
        })
        
    # UDF04 replacement
    if 'UDF04' in df.columns:
        df['UDF04'] = df['UDF04'].replace({
            'USP-MWT-SWEAT SHIRT' : 'SWEAT SHIRT',
            'USP_MWT_SWEAT SHIRT' : 'SWEAT SHIRT',
            'USP_MWT_JACKET' : 'JACKET',
            'USP-MWT-JACKET' : 'JACKET',
            'USP_MWT_TROUSER' : 'TROUSER',
            'USP-MWT-JEANS' : 'JEANS',
            'USP_MWT_SHIRT' : 'SHIRT',
            'USP_MWT_POLO T-SHIRT' : 'T-SHIRT',
            'USP_MWT_SWEATER' : 'SWEATER',
            'USP-MWT-TRACKPANT' : 'TRACKPANT'
        })
        
    df['GROUP'] = "MENS"
    
    # Extract number from filename
    try:
        number = re.search(r'\d+', original_filename).group()
    except:
        number = "output"
        
    output_filename = f"{number}_USPA.xlsx"
    
    return df, output_filename
