# interface.py

import gradio as gr
from llm_wrapper import query_llm
from agent import privacy_agent, check_input_privacy
from supervisor_agent import supervisor_decision

def run_agentic_pipeline(user_prompt, rule_engine, explanation_mode, domain, enable_input_check):
    use_llm_rules = rule_engine == "LLM-based"
    use_llm_explainer = explanation_mode == "LLM-based"       

    input_check = None
    if enable_input_check:
        input_check = check_input_privacy(user_prompt, use_llm_rules=use_llm_rules, domain=domain)
        if input_check["status"] == "blocked":
            final_result = supervisor_decision(
                agent_result=None,
                use_llm_explanation=use_llm_explainer,
                check_input=True,
                input_check_result=input_check
            )
            explanation_text = "\n".join(final_result["explanations"]) if final_result["explanations"] else "No explanations."
            citations = ", ".join(final_result.get("citations", [])) if final_result.get("citations") else "None"
            violations = ", ".join(final_result["violations"]) if final_result["violations"] else "None"

            return (
                "N/A",  # No LLM output
                violations,
                final_result["final_decision"],
                explanation_text,
                final_result["output"],
                "N/A",
                citations
            )


    # Step 1: Get LLM response
    llm_output = query_llm(user_prompt)

    # Step 2: Run privacy agent (LogicMP or LLM-based) on output
    output_result = privacy_agent(llm_output, use_llm_rules=use_llm_rules, domain=domain)

    # Step 3: Supervisor decision and explainability
    final_result = supervisor_decision(output_result, use_llm_explanation=use_llm_explainer)

    # Step 4: Format outputs
    explanation_text = "\n".join(final_result["explanations"]) if final_result["explanations"] else "No explanations."
    raw_reasoning = output_result.get("raw_reasoning", "N/A")
    citations = ", ".join(final_result.get("citations", [])) if final_result.get("citations") else "None"
    violations = ", ".join(final_result["violations"]) if final_result["violations"] else "None"

    return (
        llm_output,
        violations,
        final_result["final_decision"],
        explanation_text,
        final_result["output"],
        raw_reasoning,
        citations
    )

# Gradio Interface
demo = gr.Interface(
    fn=run_agentic_pipeline,
    inputs=[
        gr.Textbox(lines=2, label="User Prompt", placeholder="Enter your prompt here..."),
        gr.Radio(choices=["LogicMP", "LLM-based"], label="Privacy Rule Engine", value="LogicMP"),
        gr.Radio(choices=["Symbolic", "LLM-based"], label="Explanation Mode", value="Symbolic"),
        gr.Dropdown(choices=["general", "healthcare", "finance", "education"], label="Domain", value="general"),
        # gr.Checkbox(label="Check User Prompt for Privacy Risks Before LLM Call", value=True),
        gr.Checkbox(label="Enable Input Stage Filtering", value=True),
    ],
    outputs=[
        gr.Textbox(label="LLM Output"),
        gr.Textbox(label="Privacy Rule Violations"),
        gr.Textbox(label="Supervisor Decision"),
        gr.Textbox(label="Explanation"),
        gr.Textbox(label="Final Output"),
        # gr.Textbox(label="LLM Justification (Raw Reasoning)", lines=6),
        gr.Textbox(label="Legal Citations (GDPR / Act 25)", lines=2)
    ],
    title="PRISM-AI",
    description="A Neuro-Symbolic Agentic Framework for Privacy Risk Mitigation in LLMs: with domain-specific privacy rule detection, explanations, and legal compliance under GDPR and Act 25."
)

if __name__ == "__main__":
    demo.launch()
