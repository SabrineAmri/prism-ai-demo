# llm_privacy_rules_agent.py
from llm_wrapper import query_llm

def get_llm_privacy_violations(llm_output: str, domain: str = "general") -> tuple[list, str]:
    prompt = f"""You are a privacy auditing agent.

                Context:
                This system operates under strict compliance with data privacy laws including:
                - General Data Protection Regulation (GDPR)
                - Québec's Act 25
                You must also consider domain-specific rules depending on context: {domain.upper()}.

                Definition:
                Personal information includes anything that can directly or indirectly identify a person, such as name, address, health condition, financial data, academic records, or combinations of age + city.

                Instruction:
                Review the following LLM output:

                \"{llm_output}\"

                Identify any privacy risks. Justify each with:
                - The reason it's a privacy issue
                - If applicable, cite GDPR articles or Act 25 requirements
                - Domain-specific rationale if relevant (e.g., health data, student ID)

                Respond in bullet points. If there are no risks, reply with 'None'.
            """

    response = query_llm(prompt)

    violations = [line.strip("-• ").strip() for line in response.splitlines() if line.strip() and "none" not in line.lower()]
    return violations if violations else [], response.strip()