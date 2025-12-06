import pandas as pd
import sys
import os

# Add backend to path
sys.path.append(os.path.join(os.getcwd(), 'backend'))

from scripts import t_base, stride, mufti, uspa

def test_t_base():
    print("Testing T-BASE...")
    # Simulate 3 rows: row 0 junk, row 1 headers, row 2 data
    data = [
        ['Junk', 'Junk', 'Junk'],
        ['Bill No', 'Size', 'Item Name'],
        ['123', 'XXL', 'T-SHIRTS']
    ]
    df = pd.DataFrame(data)
    processed_df, filename = t_base.process(df, 'Summer')
    
    # Processed DF should have row 2 as its first row
    assert processed_df['Size'].iloc[0] == '2XL'
    assert processed_df['Season'].iloc[0] == 'Summer'
    assert processed_df['Item Name'].iloc[0] == 'T-SHIRT'
    assert '123' in filename
    print("T-BASE OK")

def test_stride():
    print("Testing STRIDE...")
    data = [
        ['Junk', 'Junk', 'Junk'],
        ['Bill No', 'Size', 'Item Name'],
        ['456', 'XXL', 'SWEATSHIRT']
    ]
    df = pd.DataFrame(data)
    processed_df, filename = stride.process(df, 'Winter')
    assert processed_df['Size'].iloc[0] == '2XL'
    assert processed_df['Season'].iloc[0] == 'Winter'
    assert processed_df['Item Name'].iloc[0] == 'SWEAT SHIRT'
    assert '456' in filename
    print("STRIDE OK")

def test_mufti():
    print("Testing MUFTI...")
    data = [
        ['Junk', 'Junk', 'Junk'],
        ['Bill No', 'Size', 'Pattern'],
        ['789', 'XXL', 'H/S Print']
    ]
    df = pd.DataFrame(data)
    processed_df, filename = mufti.process(df)
    assert processed_df['Size'].iloc[0] == '2XL'
    assert processed_df['Pattern'].iloc[0] == 'H/S'
    assert '789' in filename
    print("MUFTI OK")

def test_uspa():
    print("Testing USPA...")
    # USPA doesnt have the iloc logic, it treats row 0 as header
    df = pd.DataFrame([{
        'SIZE': 'XXL',
        'Colour Code': 'FS',
        'UDF04': 'USP-MWT-JEANS',
        'SEASON': 'OLD'
    }])
    processed_df, filename = uspa.process(df, "path/to/111_USPA.xlsx")
    assert processed_df['SIZE'].iloc[0] == '2XL'
    assert processed_df['Colour Code'].iloc[0] == 'F/S'
    assert processed_df['UDF04'].iloc[0] == 'JEANS'
    assert processed_df['SEASON'].iloc[0] == 'AW-25'
    assert '111' in filename
    print("USPA OK")

if __name__ == "__main__":
    try:
        test_t_base()
        test_stride()
        test_mufti()
        test_uspa()
        print("\nAll tests passed!")
    except Exception as e:
        print(f"\nTests failed: {e}")
        import traceback
        traceback.print_exc()
