"""
Flask backend for Bank Statement Parser
Connects the beautiful HTML frontend with the Python parser
"""

from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
import os
import json
from datetime import datetime
from parser import extract_fields_from_pdf
import tempfile

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend-backend communication

# Configure upload folder
UPLOAD_FOLDER = 'uploads'
RESULTS_FOLDER = 'results'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULTS_FOLDER, exist_ok=True)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

@app.route('/')
def index():
    """Serve the main HTML page"""
    return render_template('index.html')

@app.route('/api/upload', methods=['POST'])
def upload_file():
    """Handle file upload and parsing"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if file and file.filename.lower().endswith('.pdf'):
            # Save uploaded file
            filename = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{file.filename}"
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Read file bytes for parsing
            with open(filepath, 'rb') as f:
                file_bytes = f.read()
            
            # Parse the PDF
            results = extract_fields_from_pdf(file_bytes)
            
            # Add metadata
            results["Parsing Metadata"] = {
                "Parsed At": datetime.now().isoformat(),
                "Original Filename": file.filename,
                "File Size": f"{len(file_bytes)} bytes",
                "Parser Version": "2.0"
            }
            
            # Ensure we have the 5 core entities
            core_entities = ["Bank", "Account Holder", "Account Number", "Branch", "Current Balance"]
            missing_entities = [entity for entity in core_entities if entity not in results]
            if missing_entities:
                results["Parsing Notes"] = f"Missing entities: {', '.join(missing_entities)}"
            
            # Save results
            results_filename = f"results_{filename.replace('.pdf', '.json')}"
            results_path = os.path.join(RESULTS_FOLDER, results_filename)
            
            with open(results_path, 'w', encoding='utf-8') as f:
                json.dump(results, f, indent=2, ensure_ascii=False, default=str)
            
            # Clean up uploaded file
            os.remove(filepath)
            
            return jsonify({
                'success': True,
                'results': results,
                'message': f'Successfully parsed {results.get("Bank", "Unknown Bank")} statement!'
            })
        
        else:
            return jsonify({'error': 'Please upload a PDF file'}), 400
            
    except Exception as e:
        return jsonify({'error': f'Parsing failed: {str(e)}'}), 500

@app.route('/api/download/<filename>')
def download_results(filename):
    """Download parsed results as JSON"""
    try:
        filepath = os.path.join(RESULTS_FOLDER, filename)
        if os.path.exists(filepath):
            return send_file(filepath, as_attachment=True)
        else:
            return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/banks')
def get_supported_banks():
    """Get list of supported banks"""
    banks = [
        {'name': 'State Bank of India', 'code': 'SBI', 'icon': '🏛️'},
        {'name': 'Bank of Baroda', 'code': 'BOB', 'icon': '🏦'},
        {'name': 'Canara Bank', 'code': 'Canara', 'icon': '🏛️'},
        {'name': 'Union Bank of India', 'code': 'Union', 'icon': '🏦'},
        {'name': 'HDFC Bank', 'code': 'HDFC', 'icon': '🏛️'}
    ]
    return jsonify({'banks': banks})

@app.route('/api/health')
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

if __name__ == '__main__':
    print(" Starting Bank Parser Backend...")
    print(" will be available at: http://localhost:5000")
    print("API endpoints:")
    print("   - POST /api/upload - Upload and parse PDF")
    print("   - GET /api/banks - Get supported banks")
    print("   - GET /api/download/<filename> - Download results")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
