#!/usr/bin/env python3
"""
Flask backend for Health Insurance Claim Classifier
Uses claim_classifier.py (rule-based AI)
"""

import os
import json
from datetime import datetime
from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
from claim_classifier import extract_fields_from_pdf  # <-- Your AI logic

app = Flask(__name__, template_folder='templates', static_folder='static')
CORS(app)

UPLOAD_FOLDER = 'uploads'
RESULTS_FOLDER = 'results'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULTS_FOLDER, exist_ok=True)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB limit

# -------------------------------------------------
@app.route('/')
def index():
    """Serve the main HTML page"""
    return render_template('index.html')

@app.route('/api/upload', methods=['POST'])
def upload_file():
    """Handle file upload and parsing"""
    try:
        if 'file' not in request.files:
            return jsonify({'success': False, 'error': 'No file uploaded'}), 400

        file = request.files['file']
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No file selected'}), 400

        if not file.filename.lower().endswith('.pdf'):
            return jsonify({'success': False, 'error': 'Please upload a PDF file'}), 400

        # Save file
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"{timestamp}_{file.filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        # Read as bytes
        with open(filepath, 'rb') as f:
            pdf_bytes = f.read()

        # Parse with your AI
        results = extract_fields_from_pdf(pdf_bytes)

        # Add metadata
        results["Parsing Metadata"] = {
            "Parsed At": datetime.now().isoformat(),
            "Original Filename": file.filename,
            "File Size": f"{len(pdf_bytes):,} bytes",
            "Text Length": len(results.get("Raw Text", "")),
            "Parser Version": "2.0"
        }

        # Core entities to check
        core_entities = ["Insurer", "Patient Name", "Policy Number", "Hospital", "Claim Amount"]
        missing = [e for e in core_entities if not results.get(e)]
        if missing:
            results["Parsing Notes"] = f"Missing: {', '.join(missing)}"

        # Save JSON
        json_filename = f"claim_{timestamp}.json"
        json_path = os.path.join(RESULTS_FOLDER, json_filename)
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False, default=str)

        # Clean up uploaded PDF
        try:
            os.remove(filepath)
        except:
            pass

        return jsonify({
            'success': True,
            'results': results,
            'message': f'{results.get("Claim Type", "Claim")} processed successfully!'
        })

    except Exception as e:
        return jsonify({'success': False, 'error': f'Parsing failed: {str(e)}'}), 500

# -------------------------------------------------
@app.route('/api/download/<filename>')
def download_results(filename):
    """Download parsed JSON"""
    try:
        filepath = os.path.join(RESULTS_FOLDER, filename)
        if os.path.exists(filepath):
            return send_file(filepath, as_attachment=True, download_name=f"claim_result_{filename}")
        else:
            return jsonify({'success': False, 'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# -------------------------------------------------
@app.route('/api/claim-types')
def get_claim_types():
    """Return supported claim types"""
    types = [
        {"name": "Hospitalization", "icon": "Hospital"},
        {"name": "OPD", "icon": "Stethoscope"},
        {"name": "Maternity", "icon": "Baby"},
        {"name": "Dental", "icon": "Tooth"},
        {"name": "Day Care", "icon": "Clock"},
        {"name": "Critical Illness", "icon": "Heart"}
    ]
    return jsonify({'claim_types': types})

# -------------------------------------------------
@app.route('/api/health')
def health_check():
    """Health check"""
    return jsonify({
        'status': 'healthy',
        'service': 'Health Insurance Claim Classifier',
        'timestamp': datetime.now().isoformat()
    })

# -------------------------------------------------
if __name__ == '__main__':
    print(" Starting Health Insurance Claim Classifier...")
    print(" Open: http://localhost:5000")
    print(" API Endpoints:")
    print("   POST /api/upload → Classify PDF")
    print("   GET  /api/claim-types → List claim types")
    print("   GET  /api/download/<file> → Download JSON")
    print("   GET  /api/health → Health check")
    print("-" * 60)
    app.run(host='0.0.0.0', port=5000, debug=False)