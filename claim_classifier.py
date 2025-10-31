import re
import io
import json
from datetime import datetime
from collections import Counter

def extract_text_from_pdf_bytes(pdf_bytes):
    """Extract text from PDF bytes using pdfplumber"""
    try:
        import pdfplumber
    except:
        return ""
    text = ""
    with io.BytesIO(pdf_bytes) as bs:
        try:
            with pdfplumber.open(bs) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text(x_tolerance=2)
                    if page_text:
                        text += page_text + "\n"
        except:
            return ""
    return text

# -------------------------------------------------
# CLAIM TYPE DETECTION (Rule-based AI)
# -------------------------------------------------
CLAIM_PATTERNS = {
    "Hospitalization": [
        r"discharge summary", r"admission", r"discharge", r"room rent", r"room charges", 
        r"icu", r"ipd", r"inpatient", r"ip registration", r"ip no", r"operation theatre",
        r"cms-1500", r"hospitalization", r"bed charges"
    ],
    "OPD": [
        r"opd", r"outpatient", r"consultation", r"doctor consultation", r"opd card", 
        r"op visit", r"clinic visit"
    ],
    "Maternity": [
        r"maternity", r"delivery", r"normal delivery", r"caesarean", r"lsc", r"c-section", 
        r"childbirth", r"gravida", r"obstetric"
    ],
    "Dental": [
        r"dental", r"tooth", r"root canal", r"extraction", r"tooth extraction", r"orthodontic"
    ],
    "Day Care": [
        r"day care", r"daycare procedure", r"day care treatment", r"same day"
    ],
    "Critical Illness": [
        r"critical illness", r"cancer", r"heart attack", r"stroke", r"heart bypass"
    ]
}

# -------------------------------------------------
# INSURER DETECTION
# -------------------------------------------------
INSURER_PATTERNS = {
    "Star Health": [r"star health", r"starhealth"],
    "ICICI Lombard": [r"icici lombard", r"icicilombard"],
    "Bajaj Allianz": [r"bajaj allianz"],
    "Niva Bupa": [r"niva bupa", r"max bupa"],
    "HDFC Ergo": [r"hdfc ergo"],
    "Medicare": [r"medicare", r"medicaid"],
    "Blue Cross": [r"blue cross", r"blue shield"]
}

def detect_claim_type(text):
    """Detect claim type with confidence score"""
    scores = {}
    text_lower = text.lower()
    for ctype, patterns in CLAIM_PATTERNS.items():
        matches = sum(1 for p in patterns if re.search(p, text_lower, re.I))
        scores[ctype] = matches / max(len(patterns), 1)
    best_type = max(scores, key=scores.get)
    confidence = scores[best_type]
    return best_type, f"{confidence:.1%}", scores

def detect_insurer(text):
    """Detect insurance provider"""
    text_lower = text.lower()
    for insurer, patterns in INSURER_PATTERNS.items():
        if any(re.search(p, text_lower, re.I) for p in patterns):
            return insurer
    return "Unknown Insurer"

# -------------------------------------------------
# CORE ENTITY EXTRACTION PATTERNS (Enhanced for CMS-1500 + Indian forms)
# -------------------------------------------------
CORE_ENTITIES_PATTERNS = {
    "Patient Name": [
        r"Name of the Patient[:\s]*([A-Z][A-Za-z\s.]{5,})",
        r"Insured Patient Name[:\s]*([A-Z][A-Za-z\s.]{5,})",
        r"Patient Name[:\s]*([A-Z][A-Za-z\s.]{5,})",
        r"PATIENT'S NAME[:\s]*([A-Z][A-Za-z\s]{5,})",
        r"INSURED'S NAME[:\s]*([A-Z][A-Za-z\s]{5,})"
    ],
    "Policy Number": [
        r"Policy Number[:\s]*([A-Z0-9/-]{5,})",
        r"Policy No[:\s]*([A-Z0-9/-]{5,})",
        r"INSURED'S POLICY GROUP[:\s]*([A-Z0-9]{5,})",
        r"POLICY[:\s]*([A-Z0-9\/\-]{5,})"
    ],
    "Hospital": [
        r"Name of Hospital[:\s]*([A-Z][A-Za-z\s]+)",
        r"Hospital Name[:\s]*([A-Z][A-Za-z\s]+)",
        r"SERVICE FACILITY[:\s]*([A-Z][A-Za-z\s]+)",
        r"Admitted to[:\s]*([A-Z][A-Za-z\s]+)"
    ],
    "Admission Date": [
        r"Date of Admission[:\s]*(\d{1,2}[-/]\d{1,2}[-/]\d{2,4})",
        r"Admission Date[:\s]*(\d{1,2}[-/]\d{1,2}[-/]\d{2,4})",
        r"FROM[:\s]*(\d{1,2}[-/]\d{1,2}[-/]\d{2,4})",
        r"HOSPITALIZATION DATES[:\s]*(\d{1,2}[-/]\d{1,2}[-/]\d{2,4})"
    ],
    "Discharge Date": [
        r"Date of Discharge[:\s]*(\d{1,2}[-/]\d{1,2}[-/]\d{2,4})",
        r"Discharge Date[:\s]*(\d{1,2}[-/]\d{1,2}[-/]\d{2,4})",
        r"TO[:\s]*(\d{1,2}[-/]\d{1,2}[-/]\d{2,4})"
    ],
    "Diagnosis": [
        r"Diagnosis[:\s]*([A-Za-z\s]+?)(?:\n|$)",
        r"Primary Diagnosis[:\s]*([A-Za-z\s]+?)(?:\n|$)",
        r"DIAGNOSIS OR NATURE[:\s]*([A-Za-z\s]+?)(?:\n|$)"
    ],
    "Claim Amount": [
        r"Total[:\s]*₹?\$?([0-9,]+\.\d{2})",
        r"Final Bill[:\s]*₹?\$?([0-9,]+\.\d{2})",
        r"Total Amount[:\s]*₹?\$?([0-9,]+\.\d{2})",
        r"TOTAL CHARGE[:\s]*\$?([0-9,]+\.\d{2})"
    ]
}

def search_patterns(text, pattern_list):
    """Search multiple regex patterns and return first match"""
    for pat in pattern_list:
        m = re.search(pat, text, re.IGNORECASE | re.MULTILINE)
        if m:
            return m.group(1).strip()
    return None

# -------------------------------------------------
# MAIN FUNCTION – Called by app_backend.py
# -------------------------------------------------
def extract_fields_from_pdf(pdf_bytes):
    """Main entry point – processes PDF bytes → returns structured results"""
    
    # Extract raw text
    text = extract_text_from_pdf_bytes(pdf_bytes)
    if not text:
        try:
            text = pdf_bytes.decode('utf-8', errors='ignore')
        except:
            text = ""
    
    if not text:
        return {"Error": "Could not extract text from PDF"}

    # 1. CLASSIFY CLAIM TYPE
    claim_type, confidence, all_scores = detect_claim_type(text)
    insurer = detect_insurer(text)

    # 2. BUILD RESULTS STRUCTURE (matches app_backend.py expectations)
    results = {
        "Claim Type": claim_type,
        "Confidence": confidence,
        "Insurer": insurer,
        "All Probabilities": {k: f"{v:.1%}" for k, v in all_scores.items()}
    }

    # 3. EXTRACT CORE ENTITIES
    for entity, patterns in CORE_ENTITIES_PATTERNS.items():
        value = search_patterns(text, patterns)
        if value:
            if "Amount" in entity:
                results[entity] = f"₹{value}"
            else:
                results[entity] = value

    # 4. ADD RAW TEXT FOR DEBUG (app_backend.py expects it)
    results["Raw Text"] = text[:2000] + ("..." if len(text) > 2000 else "")

    # 5. METADATA
    results["Parsing Metadata"] = {
        "Parsed At": datetime.now().isoformat(),
        "Text Length": len(text),
        "Words": len(text.split())
    }

    # 6. PARSING NOTES
    core_check = ["Patient Name", "Policy Number", "Hospital", "Claim Amount"]
    extracted = [e for e in core_check if results.get(e)]
    missing = [e for e in core_check if not results.get(e)]
    
    if missing:
        results["Parsing Notes"] = f"⚠️ Missing: {', '.join(missing)}"
    else:
        results["Parsing Notes"] = "✅ All core entities extracted successfully!"

    return results