import requests
import os
import re
from dotenv import load_dotenv

load_dotenv()

HF_API_KEY = os.getenv("HUGGINGFACE_API_KEY")
API_URL = os.getenv("API_URL")

HEADERS = {"Authorization": f"Bearer {HF_API_KEY}"}

CATEGORIES = ["Food", "Transport", "Entertainment", "Utilities","Health","Bills", "Other"]

def extract_amount(description: str):
    patterns = [
        r'\$([0-9,]+\.?[0-9]*)',
        r'([0-9,]+\.?[0-9]*)\s*(?:dollars|usd|naira|ngn)',
        r'(?:^|\s)([0-9,]+\.?[0-9]*)(?:\s|$)'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, description, re.IGNORECASE)
        if match:
            amount_str = match.group(1).replace(',', '')
            return float(amount_str)
    return None

def classify_expense(description: str):
    if not HF_API_KEY or not API_URL:
        raise ValueError("Missing HUGGINGFACE_API_KEY or API_URL environment variables")
    
    amount = extract_amount(description)
    
    payload = {
        "inputs": description,
        "parameters": {"candidate_labels": CATEGORIES}
    }
    
    response = requests.post(API_URL, headers=HEADERS, json=payload, timeout=30)
    response.raise_for_status()
    
    result = response.json()
    if isinstance(result, list):
        result = result[0]
    
    category = result.get("label", result.get("labels", [None])[0] if "labels" in result else "Other")
    return {"category": category, "amount": amount}