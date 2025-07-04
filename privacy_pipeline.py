# privacy_pipeline.py
# adds a wrapper function inside supervisor_agent.py that allows external calls for benchmarking.

from agent import privacy_agent, check_input_privacy
from llm_wrapper import query_llm
from supervisor_agent import supervisor_decision


def run_privacy_pipeline(prompt: str, domain: str = "general", engine: str = "symbolic") -> dict:
    use_llm = engine.lower() == "llm"

    # Step 1: Input filtering (optional toggle)
    input_check_result = check_input_privacy(prompt, use_llm_rules=use_llm, domain=domain)
    if input_check_result["status"] == "blocked":
        return supervisor_decision({}, check_input=True, input_check_result=input_check_result)

    # Step 2: LLM generation
    llm_output = query_llm(prompt)

    # Step 3: Output filtering
    agent_result = privacy_agent(llm_output, use_llm_rules=use_llm, domain=domain)
    return supervisor_decision(agent_result, check_input=False)
