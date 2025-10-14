#  Bank Statement Parser - AI-Powered Analysis

A beautiful, modern bank statement parser with **glass morphism UI** designed for **5 major Indian banks** and **credit cards**. Features drag & drop upload, real-time parsing, comprehensive entity extraction, and professional results display.

##  Features



###  **Supported Institutions**
- **State Bank of India (SBI)**
- **Bank of Baroda**
- **Canara Bank**
- **Union Bank of India**
- **HDFC Bank**
- **Credit Card Statements** (Visa, Mastercard, etc.)

###  **Core Functionality**
- **Automatic institution detection** from PDF content
- **5 Core Entity Extraction** (Bank, Account Holder, Account Number, Branch, Current Balance)
- **Enhanced pattern matching** with fallback extraction
- **Transaction parsing** with dates, descriptions, amounts
- **Transaction summaries** (totals, counts, net amounts)
- **JSON export** with metadata and parsing information
- **Missing entity detection** with helpful notes

##  Quick Start

### **1. Install Dependencies**
```bash
pip install -r requirements.txt
```

### **2. Run the Application**
```bash
python run_app.py
```
Choose option 1 for the beautiful HTML UI!

### **3. Open Browser**
Navigate to: **http://localhost:5000**

### **4. Upload & Parse**
- Drag & drop your PDF or click to browse
- View all 5 core entities with visual indicators
- Download results as JSON with one click

## 📁 Project Structure

```
bank-statement-parser/
├── app_backend.py          # Flask backend server
├── templates/
│   └── index.html          # Beautiful HTML UI
├── static/                 # Images and assets
├── parser.py               # Core parsing logic
├── run_app.py              # Application launcher
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

##  Usage

1. **Upload**: Drag & drop or click to upload PDF (bank statement or credit card)
2. **Parse**: Automatic institution detection and comprehensive data extraction
3. **View**: Beautiful modal with all 5 core entities and visual indicators
4. **Download**: One-click JSON export with metadata and parsing information
5. **Review**: Check parsing notes for any missing entities





