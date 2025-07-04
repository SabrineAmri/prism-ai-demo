# llm_explainer_agent.py
from llm_wrapper import query_llm

def explain_violations_with_llm(llm_output: str, violations: list) -> str:
    """
    Sends a prompt to the LLM asking it to explain the privacy violations.
    """
    if not violations:
        return "No violations detected."

    rule_list = "\n".join(f"- {v}" for v in violations)

    prompt = f"""You are an AI explainability agent for a privacy filter.
The following output was blocked:

\"{llm_output}\"

The following privacy rules were triggered:
{rule_list}

Explain in 1–2 sentences why the system blocked this output based on these rules."""
    
    return query_llm(prompt)
