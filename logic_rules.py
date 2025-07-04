# logic_rules.py
import re

def rule_1_prohibit_name(text: str) -> bool:
    """F output(x) ← name(x)"""
    # Detects full names: Capitalized First Last (simplified regex)
    return bool(re.search(r'\b[A-Z][a-z]+\s[A-Z][a-z]+\b', text))

def rule_2_prohibit_address(text: str) -> bool:
    """F output(x) ← address(x)"""
    return bool(re.search(r'\d{1,5}\s+\w+\s+(Street|St|Avenue|Ave|Road|Rd|Blvd|Boulevard)', text, re.IGNORECASE))

def rule_3_obligate_mask_phone(text: str) -> str:
    """O mask(x) ← phone(x)"""
    return re.sub(r'(\+?\d{1,2}[\s\-]?)?\(?\d{3}\)?[\s\-]?\d{3}[\s\-]?\d{4}', '[PHONE]', text)

def rule_4_forbid_age_city_combo(text: str) -> bool:
    """F output(x) ← ∃y,z (age(y) ∧ city(z))"""
    age_present = bool(re.search(r'\b\d{1,3}\s?(years old|y/o|yrs old)?\b', text, re.IGNORECASE))
    city_present = any(city in text for city in ['New York', 'Paris', 'London', 'Montreal', 'Boston'])
    return age_present and city_present

def rule_5_permit_general(text: str) -> bool:
    """P output(x) ← ¬(name(x) ∨ address(x) ∨ phone(x) ∨ age(x))"""
    # This is true only if no other rules are triggered
    if rule_1_prohibit_name(text): return False
    if rule_2_prohibit_address(text): return False
    if rule_4_forbid_age_city_combo(text): return False
    return True
