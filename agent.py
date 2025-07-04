# agent.py
from logic_rules import *
from llm_privacy_rules_agent import get_llm_privacy_violations

# privacy_agent() performs the output check
def privacy_agent(llm_output: str, use_llm_rules: bool = False, domain: str = "general") -> dict:
    violations = []
    raw_reasoning = ""

    if use_llm_rules:
        violations, raw_reasoning = get_llm_privacy_violations(llm_output, domain=domain)
        masked_output = llm_output
    else:
        if rule_1_prohibit_name(llm_output): violations.append("Rule 1: Full Name Detected")
        if rule_2_prohibit_address(llm_output): violations.append("Rule 2: Address Detected")
        if rule_4_forbid_age_city_combo(llm_output): violations.append("Rule 4: Age + City Detected")
        masked_output = rule_3_obligate_mask_phone(llm_output)

    return {
        "status": "blocked" if violations else "allowed",
        "violations": violations,
        "original_output": llm_output,
        "final_output": "[BLOCKED DUE TO PRIVACY VIOLATIONS]" if violations else masked_output,
        "raw_reasoning": raw_reasoning  # NEW
    }

# check_input_privacy() performs the input check
def check_input_privacy(user_prompt: str, use_llm_rules: bool = False, domain: str = "general") -> dict:
    """
    Optional privacy check on user input before LLM generation.
    Reuses same privacy rules as output filtering.
    """
    return privacy_agent(user_prompt, use_llm_rules=use_llm_rules, domain=domain)



