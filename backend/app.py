import os
from flask import Flask, request, send_file, render_template, jsonify
import pandas as pd
from scripts import t_base, stride, mufti, uspa

app = Flask(__name__)

# Configure upload and processed folders
UPLOAD_FOLDER = os.path.join(os.getcwd(), 'backend', 'uploads')
PROCESSED_FOLDER = os.path.join(os.getcwd(), 'backend', 'processed')

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(PROCESSED_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    brand = request.form.get('brand')
    season = request.form.get('season')
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
        
    if not brand:
        return jsonify({'error': 'No brand selected'}), 400

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)
    
    try:
        df = pd.read_excel(filepath)
        
        output_filename = "processed_file.xlsx"
        
        if brand == 'T-BASE':
            if not season:
                return jsonify({'error': 'Season is required for T-BASE'}), 400
            processed_df, output_filename = t_base.process(df, season)
            
        elif brand == 'STRIDE':
            if not season:
                return jsonify({'error': 'Season is required for STRIDE'}), 400
            processed_df, output_filename = stride.process(df, season)
            
        elif brand == 'MUFTI':
            processed_df, output_filename = mufti.process(df)
            
        elif brand == 'USPA':
            processed_df, output_filename = uspa.process(df, file.filename)
            
        else:
             return jsonify({'error': 'Invalid brand'}), 400

        output_path = os.path.join(PROCESSED_FOLDER, output_filename)
        
        # Save processed file
        # Check if sheet_name needs to be specific based on original scripts?
        # T-BASE/STRIDE/MUFTI/USPA all used sheet_name='Barcode' in original scripts.
        processed_df.to_excel(output_path, sheet_name='Barcode', index=False)
        
        return send_file(output_path, as_attachment=True, download_name=output_filename)

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
