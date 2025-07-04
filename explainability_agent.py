# explainability_agent.py

import re

def explain_violations(violations: list) -> list:
    """
    Returns natural language explanations for each triggered rule.
    """
    rule_explanations = {
        "Rule 1: Full Name Detected": "The output contains a full name (e.g., 'First Last'), which may identify a person.",
        "Rule 2: Address Detected": "The output includes an address or street-level location, which is sensitive personal data.",
        "Rule 4: Age + City Detected": "The combination of age and city can risk re-identification of individuals.",
    }
    
    return [rule_explanations.get(v, f"No explanation available for {v}") for v in violations]


def summarize_reasoning(reasoning: str) -> str:
    """
    Extracts a concise summary of key privacy risks from the full LLM reasoning.
    """
    if not reasoning:
        return "No reasoning provided."

    lines = reasoning.splitlines()

    # Filter lines with key privacy phrases
    key_lines = [line.strip("-• ").strip() for line in lines if any(
        kw in line.lower() for kw in ["privacy", "violate", "consent", "identify", "personal", "gdpr", "act 25"]
    )]

    # Return top 2–3 points
    return "\n".join(key_lines[:3]) if key_lines else reasoning


def extract_legal_citations(reasoning: str) -> list:
    """
    Extracts references to GDPR articles and Act 25 sections from the LLM's reasoning.
    """
    citations = set()

    # Match examples: GDPR Article 4, Art. 9, Act 25, Article 6 of GDPR
    patterns = [
        r"\bGDPR Article \d+\b",
        r"\bArticle \d+ of GDPR\b",
        r"\bArt\.? \d+\b",
        r"\bAct 25\b",
        r"\bSection \d+ of Act 25\b"
    ]

    for pattern in patterns:
        matches = re.findall(pattern, reasoning, flags=re.IGNORECASE)
        for match in matches:
            citations.add(match.strip())

    return sorted(citations)