import sys
import os
import pandas as pd
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from flask import Flask, render_template, request, redirect, url_for
from utils.preprocess import preprocess_sales_data   # use your corrected process.py

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        file = request.files['file']
        if file:
            if not file.filename.endswith('.csv'):
                return "Invalid file type. Please upload a CSV file."

            filepath = os.path.join(app.config['UPLOAD_FOLDER'], 'sales_data.csv')
            file.save(filepath)

            # Run pipeline on the uploaded file
            preprocess_sales_data('sales_data.csv')

            return redirect(url_for('recommend'))
    return render_template('upload.html')

@app.route('/recommend')
def recommend():
    # Load the processed file
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    processed_path = os.path.join(base_dir, 'data', 'processed', 'processed_sales.csv')
    df = pd.read_csv(processed_path)

    # Render the full table
    return render_template('recommend.html', tables=[df.to_html(classes='table table-bordered', index=False)])

if __name__ == '__main__':
    app.run(debug=True)
