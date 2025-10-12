"""
parser.py

Enhanced PDF statement parser for Indian banks.

- Uses pdfplumber to extract text (recommended).
- Supports 5 major Indian banks: SBI, Bank of Baroda, Canara Bank, Union Bank of India, HDFC Bank
- Extracts account details, transaction data, and balance information
- Bank-specific pattern matching for accurate field extraction

Adapt and extend patterns per bank statement formats.
"""

import re
import io
import json
from datetime import datetime

def extract_text_from_pdf_bytes(pdf_bytes):
    try:
        import pdfplumber
    except Exception as e:
        # pdfplumber not available; fallback: try to extract plain text by naive approach
        # This fallback will likely not work for real PDFs — install pdfplumber for robust extraction.
        return ""
    text = ""
    with io.BytesIO(pdf_bytes) as bs:
        try:
            with pdfplumber.open(bs) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text(x_tolerance=2)
                    if page_text:
                        text += page_text + "\n"
        except Exception as e:
            return ""
    return text

# Bank detection patterns
BANK_PATTERNS = {
    "SBI": [
        r"State Bank of India",
        r"SBI",
        r"With you - all the way"
    ],
    "Bank of Baroda": [
        r"Bank of Baroda",
        r"बैंक ऑफ बरोदा",
        r"BOB"
    ],
    "Canara Bank": [
        r"Canara Bank",
        r"केनरा बैंक",
        r"A new way of understanding you"
    ],
    "Union Bank of India": [
        r"Union Bank of India",
        r"यूनियन बैंक",
        r"UBI"
    ],
    "HDFC Bank": [
        r"HDFC Bank",
        r"We understand your world",
        r"HDFC"
    ],
    "Credit Card": [
        r"Cardmember Name",
        r"Card Type",
        r"Card No",
        r"Total Due",
        r"Statement Period"
    ]
}

# Bank-specific field extraction patterns
BANK_SPECIFIC_PATTERNS = {
    "SBI": {
        "account_holder": [
            r"Account Name[:\s]*([A-Z][A-Za-z .]{2,})",
            r"Mr\. ([A-Z][A-Za-z .]{2,})",
            r"Mrs\. ([A-Z][A-Za-z .]{2,})"
        ],
        "account_number": [
            r"Account Number[:\s]*(\d+)",
            r"Account No[:\s]*(\d+)"
        ],
        "branch": [
            r"Branch[:\s]*([A-Za-z0-9\s]+)",
            r"Branch Name[:\s]*([A-Za-z0-9\s]+)"
        ],
        "balance": [
            r"Balance as on[:\s]*\d+[:\s]*([0-9,]+\.\d{2})",
            r"MOD Balance[:\s]*([0-9,]+\.\d{2})",
            r"Balance[:\s]*([0-9,]+\.\d{2})"
        ],
        "statement_period": [
            r"Statement Period[:\s]*([A-Za-z0-9 ,\-]+)",
            r"From[:\s]*([A-Za-z0-9 ,\-]+)\s*to\s*([A-Za-z0-9 ,\-]+)"
        ]
    },
    "Bank of Baroda": {
        "account_holder": [
            r"Name[:\s]*([A-Z][A-Za-z .]{2,})",
            r"Mr\. ([A-Z][A-Za-z .]{2,})",
            r"Mrs\. ([A-Z][A-Za-z .]{2,})"
        ],
        "account_number": [
            r"Account Number[:\s]*(\d+)",
            r"Account No[:\s]*(\d+)"
        ],
        "branch": [
            r"Branch[:\s]*([A-Za-z0-9\s]+)",
            r"Branch Code[:\s]*(\d+)"
        ],
        "balance": [
            r"Cleared Balance[:\s]*([0-9,]+\.\d{2})",
            r"Balance[:\s]*([0-9,]+\.\d{2})"
        ],
        "statement_period": [
            r"Statement Period[:\s]*From\s*([A-Za-z0-9 ,\-]+)\s*to\s*([A-Za-z0-9 ,\-]+)",
            r"From[:\s]*([A-Za-z0-9 ,\-]+)\s*to\s*([A-Za-z0-9 ,\-]+)"
        ]
    },
    "Canara Bank": {
        "account_holder": [
            r"Account Holders Name[:\s]*([A-Z][A-Za-z .]{2,})",
            r"Name[:\s]*([A-Z][A-Za-z .]{2,})"
        ],
        "account_number": [
            r"Account Number[:\s]*(\d+)",
            r"Account No[:\s]*(\d+)"
        ],
        "branch": [
            r"Branch Name[:\s]*([A-Za-z0-9\s]+)",
            r"Branch[:\s]*([A-Za-z0-9\s]+)"
        ],
        "balance": [
            r"Opening Balance[:\s]*Rs\.\s*([0-9,]+\.\d{2})",
            r"Closing Balance[:\s]*Rs\.\s*([0-9,]+\.\d{2})",
            r"Balance[:\s]*Rs\.\s*([0-9,]+\.\d{2})"
        ],
        "statement_period": [
            r"Searched By[:\s]*From\s*([A-Za-z0-9 ,\-]+)\s*To\s*([A-Za-z0-9 ,\-]+)",
            r"From[:\s]*([A-Za-z0-9 ,\-]+)\s*To\s*([A-Za-z0-9 ,\-]+)"
        ]
    },
    "Union Bank of India": {
        "account_holder": [
            r"Name[:\s]*([A-Z][A-Za-z .]{2,})",
            r"Account Holder[:\s]*([A-Z][A-Za-z .]{2,})"
        ],
        "account_number": [
            r"Account Number[:\s]*(\d+)",
            r"Account No[:\s]*(\d+)"
        ],
        "branch": [
            r"Home Branch[:\s]*([A-Za-z0-9\s]+)",
            r"Branch[:\s]*([A-Za-z0-9\s]+)"
        ],
        "balance": [
            r"Balance[:\s]*Rs\.\s*([0-9,]+\.\d{2})",
            r"Closing Balance[:\s]*Rs\.\s*([0-9,]+\.\d{2})"
        ],
        "statement_period": [
            r"Statement Period From[:\s]*([A-Za-z0-9 ,\-]+)",
            r"Statement Period To[:\s]*([A-Za-z0-9 ,\-]+)",
            r"From[:\s]*([A-Za-z0-9 ,\-]+)\s*To\s*([A-Za-z0-9 ,\-]+)"
        ]
    },
    "HDFC Bank": {
        "account_holder": [
            r"Name[:\s]*([A-Z][A-Za-z .]{2,})",
            r"MR\. ([A-Z][A-Za-z .]{2,})",
            r"MRS\. ([A-Z][A-Za-z .]{2,})"
        ],
        "account_number": [
            r"Account No[:\s]*(\d+)",
            r"Account Number[:\s]*(\d+)"
        ],
        "branch": [
            r"Account Branch[:\s]*([A-Za-z0-9\s\-]+)",
            r"Branch[:\s]*([A-Za-z0-9\s\-]+)"
        ],
        "balance": [
            r"Closing Balance[:\s]*([0-9,]+\.\d{2})",
            r"Balance[:\s]*([0-9,]+\.\d{2})"
        ],
        "statement_period": [
            r"From[:\s]*([A-Za-z0-9 ,\-]+)\s*To[:\s]*([A-Za-z0-9 ,\-]+)",
            r"Statement Period[:\s]*([A-Za-z0-9 ,\-]+)"
        ]
    },
    "Credit Card": {
        "account_holder": [
            r"Cardmember Name[:\s]*([A-Z][A-Za-z .]{2,})",
            r"Name[:\s]*([A-Z][A-Za-z .]{2,})"
        ],
        "account_number": [
            r"Card No[:\s]*([x\d\-]+)",
            r"Card Number[:\s]*([x\d\-]+)"
        ],
        "branch": [
            r"Card Type[:\s]*([A-Za-z0-9\s\-]+)",
            r"Type[:\s]*([A-Za-z0-9\s\-]+)"
        ],
        "balance": [
            r"Total Due[:\s]*₹?([0-9,]+\.\d{2})",
            r"Balance[:\s]*₹?([0-9,]+\.\d{2})"
        ],
        "statement_period": [
            r"Statement Period[:\s]*([A-Za-z0-9 ,\-]+)",
            r"Period[:\s]*([A-Za-z0-9 ,\-]+)"
        ]
    }
}

# Transaction patterns for different banks
TRANSACTION_PATTERNS = {
    "SBI": {
        "transaction_line": r"(\d{1,2}\s+\w+\s+\d{4})\s+(\d{1,2}\s+\w+\s+\d{4})\s+(.+?)\s+([A-Z0-9\s]+)\s+([0-9,]+\.\d{2})?\s+([0-9,]+\.\d{2})?\s+([0-9,]+\.\d{2})",
        "columns": ["txn_date", "value_date", "description", "ref_no", "debit", "credit", "balance"]
    },
    "Bank of Baroda": {
        "transaction_line": r"(\d{1,2}/\d{1,2}/\d{2,4})\s+(\d{1,2}/\d{1,2}/\d{2,4})\s+(.+?)\s+([A-Z0-9\s]*)\s+([0-9,]+\.\d{2})?\s+([0-9,]+\.\d{2})?\s+([0-9,]+\.\d{2})",
        "columns": ["value_date", "post_date", "details", "chq_no", "debit", "credit", "balance"]
    },
    "Canara Bank": {
        "transaction_line": r"(\d{1,2}-\d{1,2}-\d{4}\s+\d{1,2}:\d{2}:\d{2})\s+(\d{1,2}\s+\w+\s+\d{4})\s+([A-Z0-9\s]*)\s+(.+?)\s+(\d{4})\s+([0-9,]+\.\d{2})?\s+([0-9,]+\.\d{2})?\s+([0-9,]+\.\d{2})",
        "columns": ["txn_date", "value_date", "cheque_no", "description", "branch_code", "debit", "credit", "balance"]
    },
    "Union Bank of India": {
        "transaction_line": r"([A-Z]\d+)\s+(\d{1,2}/\d{1,2}/\d{2,4})\s+(.+?)\s+([0-9,]+\.\d{2})\s+([0-9,]+\.\d{2})",
        "columns": ["tran_id", "tran_date", "remarks", "amount", "balance"]
    },
    "HDFC Bank": {
        "transaction_line": r"(\d{1,2}/\d{1,2}/\d{2,4})\s+(.+?)\s+([A-Z0-9\s]+)\s+(\d{1,2}/\d{1,2}/\d{2,4})\s+([0-9,]+\.\d{2})?\s+([0-9,]+\.\d{2})?\s+([0-9,]+\.\d{2})",
        "columns": ["date", "narration", "chq_ref_no", "value_dt", "withdrawal", "deposit", "closing_balance"]
    }
}

def detect_bank(text):
    """Detect which bank the statement belongs to based on text content."""
    for bank_name, patterns in BANK_PATTERNS.items():
        for pattern in patterns:
            if re.search(pattern, text, re.IGNORECASE):
                return bank_name
    return "Unknown Bank"

def search_patterns(text, pattern_list):
    """Search for patterns in text and return the first match."""
    for pat in pattern_list:
        m = re.search(pat, text, re.IGNORECASE | re.MULTILINE)
        if m:
            return m.group(1).strip()
    return None

def extract_bank_specific_fields(text, bank_name):
    """Extract fields specific to the detected bank."""
    if bank_name not in BANK_SPECIFIC_PATTERNS:
        return {}
    
    patterns = BANK_SPECIFIC_PATTERNS[bank_name]
    fields = {}
    
    for field_name, pattern_list in patterns.items():
        value = search_patterns(text, pattern_list)
        if value:
            fields[field_name.replace('_', ' ').title()] = value
    
    return fields

def parse_transactions(text, bank_name):
    """Parse transactions based on bank-specific patterns."""
    if bank_name not in TRANSACTION_PATTERNS:
        return []
    
    pattern_info = TRANSACTION_PATTERNS[bank_name]
    pattern = pattern_info["transaction_line"]
    columns = pattern_info["columns"]
    
    transactions = []
    lines = text.split('\n')
    
    for line in lines:
        match = re.search(pattern, line, re.IGNORECASE)
        if match:
            transaction = {}
            for i, column in enumerate(columns):
                if i < len(match.groups()):
                    transaction[column] = match.group(i + 1).strip()
            transactions.append(transaction)
    
    return transactions

def extract_transaction_summary(transactions):
    """Extract summary information from transactions."""
    if not transactions:
        return {}
    
    total_debits = 0
    total_credits = 0
    transaction_count = len(transactions)
    
    for txn in transactions:
        # Handle different bank formats
        debit_fields = ['debit', 'withdrawal']
        credit_fields = ['credit', 'deposit']
        
        # Check for debit amounts
        for field in debit_fields:
            if field in txn and txn[field] and txn[field].strip():
                try:
                    amount = float(txn[field].replace(',', '').replace('₹', '').strip())
                    total_debits += amount
                except:
                    pass
        
        # Check for credit amounts
        for field in credit_fields:
            if field in txn and txn[field] and txn[field].strip():
                try:
                    amount = float(txn[field].replace(',', '').replace('₹', '').strip())
                    total_credits += amount
                except:
                    pass
        
        # Special handling for Union Bank format (amount field with Dr/Cr indicators)
        if 'amount' in txn and txn['amount'] and txn['amount'].strip():
            try:
                amount_str = txn['amount'].replace(',', '').replace('₹', '').strip()
                # Check if it's a debit (Dr) or credit (Cr)
                if 'Dr' in amount_str:
                    amount = float(amount_str.replace('Dr', '').strip())
                    total_debits += amount
                elif 'Cr' in amount_str:
                    amount = float(amount_str.replace('Cr', '').strip())
                    total_credits += amount
                else:
                    # If no indicator, assume it's a debit (negative amount)
                    amount = float(amount_str)
                    if amount < 0:
                        total_debits += abs(amount)
                    else:
                        total_credits += amount
            except:
                pass
    
    return {
        "Total Transactions": transaction_count,
        "Total Debits": f"₹{total_debits:,.2f}",
        "Total Credits": f"₹{total_credits:,.2f}",
        "Net Amount": f"₹{total_credits - total_debits:,.2f}"
    }

def extract_fields_from_pdf(pdf_bytes):
    """Main function to extract all fields from PDF bank statement."""
    text = extract_text_from_pdf_bytes(pdf_bytes)
   
    if not text:
        try:
            text = pdf_bytes.decode('utf-8', errors='ignore')
        except:
            text = ""

    if not text:
        return {"Error": "Could not extract text from PDF"}

    # Detect bank
    bank_name = detect_bank(text)
    results = {"Bank": bank_name}
    
    # Extract bank-specific fields
    bank_fields = extract_bank_specific_fields(text, bank_name)
    results.update(bank_fields)
    
    # Parse transactions
    transactions = parse_transactions(text, bank_name)
    if transactions:
        results["Transactions"] = transactions
        # Add transaction summary
        summary = extract_transaction_summary(transactions)
        results.update(summary)
    
    # Ensure all 5 core entities are extracted with fallback patterns
    core_entities = {
        "Account Holder": [
            r"Cardmember Name[:\s]*([A-Z][A-Za-z .]{2,})",
            r"Name[:\s]*([A-Z][A-Za-z .]{2,})",
            r"Account Holder[:\s]*([A-Z][A-Za-z .]{2,})",
            r"Account Holders Name[:\s]*([A-Z][A-Za-z .]{2,})",
            r"Mr\. ([A-Z][A-Za-z .]{2,})",
            r"Mrs\. ([A-Z][A-Za-z .]{2,})",
            r"MR\. ([A-Z][A-Za-z .]{2,})",
            r"MRS\. ([A-Z][A-Za-z .]{2,})"
        ],
        "Account Number": [
            r"Card No[:\s]*([x\d\-]+)",
            r"Card Number[:\s]*([x\d\-]+)",
            r"Account Number[:\s]*(\d+)",
            r"Account No[:\s]*(\d+)",
            r"A/c No[:\s]*(\d+)",
            r"A/c Number[:\s]*(\d+)"
        ],
        "Branch": [
            r"Card Type[:\s]*([A-Za-z0-9\s\-]+)",
            r"Type[:\s]*([A-Za-z0-9\s\-]+)",
            r"Branch[:\s]*([A-Za-z0-9\s\-]+)",
            r"Branch Name[:\s]*([A-Za-z0-9\s\-]+)",
            r"Home Branch[:\s]*([A-Za-z0-9\s\-]+)",
            r"Account Branch[:\s]*([A-Za-z0-9\s\-]+)"
        ],
        "Current Balance": [
            r"Total Due[:\s]*₹?([0-9,]+\.\d{2})",
            r"Balance[:\s]*₹?([0-9,]+\.\d{2})",
            r"Closing Balance[:\s]*₹?([0-9,]+\.\d{2})",
            r"Cleared Balance[:\s]*₹?([0-9,]+\.\d{2})",
            r"MOD Balance[:\s]*₹?([0-9,]+\.\d{2})",
            r"Balance as on[:\s]*\d+[:\s]*₹?([0-9,]+\.\d{2})"
        ],
        "Statement Period": [
            r"Statement Period[:\s]*([A-Za-z0-9 ,\-]+)",
            r"Period[:\s]*([A-Za-z0-9 ,\-]+)",
            r"From[:\s]*([A-Za-z0-9 ,\-]+)\s*to\s*([A-Za-z0-9 ,\-]+)",
            r"From[:\s]*([A-Za-z0-9 ,\-]+)\s*To\s*([A-Za-z0-9 ,\-]+)",
            r"Searched By[:\s]*From\s*([A-Za-z0-9 ,\-]+)\s*To\s*([A-Za-z0-9 ,\-]+)"
        ]
    }
    
    # Extract missing core entities
    for entity_name, patterns in core_entities.items():
        if entity_name not in results:
            value = search_patterns(text, patterns)
            if value:
                if entity_name == "Current Balance":
                    results[entity_name] = f"₹{value}"
                elif entity_name == "Statement Period":
                    # Handle date range patterns
                    if "to" in value.lower() or "To" in value:
                        results[entity_name] = value
                    else:
                        # Try to find the "to" part in the text
                        range_pattern = r"From[:\s]*([A-Za-z0-9 ,\-]+)\s*[Tt]o\s*([A-Za-z0-9 ,\-]+)"
                        range_match = re.search(range_pattern, text, re.IGNORECASE)
                        if range_match:
                            results[entity_name] = f"{range_match.group(1)} to {range_match.group(2)}"
                        else:
                            results[entity_name] = value
                else:
                    results[entity_name] = value

    # Ensure Bank is always present
    if "Bank" not in results:
        results["Bank"] = "Unknown Bank"

    return results