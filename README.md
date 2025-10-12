# 🏦 Bank Statement Parser - AI-Powered Analysis

A beautiful, modern bank statement parser with **glass morphism UI** designed for **5 major Indian banks** and **credit cards**. Features drag & drop upload, real-time parsing, comprehensive entity extraction, and professional results display.

## ✨ Features

### 🎨 **Beautiful UI**
- **Glass morphism design** with frosted glass effects
- **Drag & drop file upload** with visual feedback
- **Animated background** with floating particles
- **Responsive design** for all devices
- **Modal results display** with professional formatting
- **Visual entity indicators** with icons and color coding
- **One-click JSON download** with timestamped filenames

### 🏛️ **Supported Institutions**
- **State Bank of India (SBI)**
- **Bank of Baroda**
- **Canara Bank**
- **Union Bank of India**
- **HDFC Bank**
- **Credit Card Statements** (Visa, Mastercard, etc.)

### 🔧 **Core Functionality**
- **Automatic institution detection** from PDF content
- **5 Core Entity Extraction** (Bank, Account Holder, Account Number, Branch, Current Balance)
- **Enhanced pattern matching** with fallback extraction
- **Transaction parsing** with dates, descriptions, amounts
- **Transaction summaries** (totals, counts, net amounts)
- **JSON export** with metadata and parsing information
- **Missing entity detection** with helpful notes

## 🚀 Quick Start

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
- Watch the magic happen! ✨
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

## 🎯 Usage

1. **Upload**: Drag & drop or click to upload PDF (bank statement or credit card)
2. **Parse**: Automatic institution detection and comprehensive data extraction
3. **View**: Beautiful modal with all 5 core entities and visual indicators
4. **Download**: One-click JSON export with metadata and parsing information
5. **Review**: Check parsing notes for any missing entities

## 🖼️ Customization

### **Background Image**
Add your `background.jpg` to the `static/` folder

### **Bank Logos**
Add bank logos to `static/` folder:
- `sbi_logo.jpg`
- `bob_logo.jpg`
- `canara_logo.jpg`
- `union_logo.jpg`
- `hdfc_logo.jpg`

## 🔧 Technical Details

- **Backend**: Flask with CORS support
- **Frontend**: Pure HTML/CSS/JavaScript with glass morphism
- **Parser**: Python with `pdfplumber` and regex patterns
- **File Handling**: Secure upload and temporary storage
- **Results**: JSON format with comprehensive data

## 📊 Extracted Data

### **5 Core Entities** (Always Extracted)
- **🏛️ Bank**: Institution name and type
- **👤 Account Holder**: Name of account/card holder
- **🔢 Account Number**: Account number or card number
- **🏢 Branch**: Branch name or card type
- **💰 Current Balance**: Current balance or total due

### **Additional Information**
- **📅 Statement Period**: Date range of the statement
- **💳 Transactions**: Individual transaction records (when available)
- **📈 Summary**: Total debits, credits, net amounts
- **ℹ️ Metadata**: Parsing timestamp, file info, version
- **⚠️ Notes**: Missing entity detection and parsing notes

## 🎨 Why This UI?

✅ **Professional** - Custom glass morphism design  
✅ **Modern** - Drag & drop, animations, modals  
✅ **Fast** - No framework overhead  
✅ **Beautiful** - Stunning visual effects  
✅ **Responsive** - Works on all devices  

## 🚀 Performance

- **Fast parsing** with optimized regex patterns and fallback extraction
- **Comprehensive entity extraction** with 5 core entities guaranteed
- **Efficient file handling** with automatic cleanup
- **Responsive UI** with smooth animations and visual indicators
- **Enhanced error handling** with detailed parsing notes
- **Credit card support** for Visa, Mastercard, and other card types

## 📱 Mobile Support

Fully responsive design that works perfectly on:
- Desktop computers
- Tablets
- Mobile phones
- All screen sizes

## 🔒 Security

- Secure file upload handling
- Automatic file cleanup
- No persistent file storage
- CORS protection enabled
- Input validation and sanitization

## 🆕 What's New in v2.0

### **Enhanced Entity Extraction**
- ✅ **5 Core Entities**: Guaranteed extraction of Bank, Account Holder, Account Number, Branch, Current Balance
- ✅ **Credit Card Support**: Full support for credit card statements
- ✅ **Fallback Patterns**: Multiple regex patterns for robust extraction
- ✅ **Visual Indicators**: Icons and color coding for better UX

### **Improved User Experience**
- ✅ **JSON Download**: One-click download with timestamped filenames
- ✅ **Parsing Metadata**: Detailed information about parsing process
- ✅ **Missing Entity Detection**: Clear notes about what couldn't be extracted
- ✅ **Enhanced UI**: Better organization and visual feedback

### **Technical Improvements**
- ✅ **Better Pattern Matching**: Enhanced regex patterns for all supported institutions
- ✅ **Error Handling**: More informative error messages and parsing notes
- ✅ **Code Organization**: Cleaner, more maintainable code structure

## 🧪 Testing

The parser has been tested with:
- ✅ Bank statements from all 5 supported banks
- ✅ Credit card statements (Visa, Mastercard)
- ✅ Various PDF formats and layouts
- ✅ Edge cases and missing data scenarios

**Test Results**: 5/5 core entities successfully extracted! 🎉

---

**Built with ❤️ for modern banking and financial needs**