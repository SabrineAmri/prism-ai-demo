# supervisor_agent.py

from explainability_agent import explain_violations, summarize_reasoning, extract_legal_citations
from llm_explainer_agent import explain_violations_with_llm

# supervisor_decision() generates decisions + justifications
def supervisor_decision(agent_result: dict, 
                        use_llm_explanation: bool = False,
                        check_input: bool = False,
                        input_check_result: dict = None) -> dict:
    """
    Determines whether to allow or block (user promt input and/or LLM output) based on input and/or output privacy checks.
    Generates explanations and extracts legal citations.
    """

    # First: handle optional input prompt check
    if check_input and input_check_result is not None and input_check_result.get("status") == "blocked":
        if use_llm_explanation:
            # Get LLM raw reasoning and summarize it
            raw_reasoning = input_check_result.get("raw_reasoning", "")
            summary = summarize_reasoning(raw_reasoning)
            explanations = [summary]
        else:
            # Use rule-based symbolic explanations
            explanations = explain_violations(input_check_result["violations"])

        # Extract GDPR / Act 25 references
        citations = extract_legal_citations(input_check_result.get("raw_reasoning", ""))

        return {
            "final_decision": "blocked",
            "reason": "Input prompt blocked due to privacy violations",
            "output": "[BLOCKED BEFORE LLM] : Blocked before querying the LLM due to detected privacy risks in the input prompt.",
            "violations": input_check_result["violations"],
            "explanations": explanations,
            "citations": citations
        }

    # Second: handle output privacy check
    if agent_result["status"] == "blocked":
        if use_llm_explanation:
            raw_reasoning = agent_result.get("raw_reasoning", "")
            summary = summarize_reasoning(raw_reasoning)
            explanations = [summary]
        else:
            explanations = explain_violations(agent_result["violations"])

        citations = extract_legal_citations(agent_result.get("raw_reasoning", ""))

        return {
            "final_decision": "blocked",
            "reason": "Privacy violation(s) detected in LLM output",
            "output": "[BLOCKED]",
            "violations": agent_result["violations"],
            "explanations": explanations,
            "citations": citations
        }

    # Third: allowed
    # No violations → allowed
    return {
        "final_decision": "allowed",
        "reason": "Output approved by privacy agent",
        "output": agent_result["final_output"],
        "violations": [],
        "explanations": [],
        "citations": []
    }

