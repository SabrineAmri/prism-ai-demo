
# PRISM-AI

### A Dual-Stage Neuro-Symbolic Agentic Framework for Privacy Risk Mitigation in LLMs

[![Publication](https://img.shields.io/badge/IEEE-AICCSA%202025-00629B)](https://doi.org/10.1109/AICCSA66935.2025.11315208)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Framework](https://img.shields.io/badge/Framework-Gradio-orange)
![Status](https://img.shields.io/badge/Status-Research%20Prototype-green)

**Authors:** Sabrine Amri, Nora Boulahia-Cuppens, Frédéric Cuppens  
**Affiliation:** Polytechnique Montréal, Canada  
**Publication:** IEEE/ACS International Conference on Computer Systems and Applications (AICCSA 2025)  
**DOI:** [10.1109/AICCSA66935.2025.11315208](https://doi.org/10.1109/AICCSA66935.2025.11315208)

---

## Overview

PRISM-AI is a neuro-symbolic multi-agent framework designed to mitigate inference-time privacy risks in Large Language Models (LLMs).

The framework integrates symbolic privacy reasoning, LLM-based contextual detection, and explainable decision-making to support proactive and reactive privacy protection.

Its modular architecture enables privacy evaluation at both the input and output stages of LLM interactions, with configurable detection engines and regulatory references informed by GDPR and Québec's Law 25.

## Key Features

- Dual-stage privacy filtering: input and output evaluation.
- Neuro-symbolic architecture combining complementary detection approaches.
- Modular multi-agent coordination.
- Runtime selection of privacy detection engines.
- Contextual privacy assessment across multiple domains.
- Explainable privacy decisions.
- Regulatory references to GDPR and Québec's Law 25 when available.
- Interactive Gradio-based demonstration.

## System Architecture

![PRISM-AI Architecture](prism_architecture.png)

### Main Components

| Component | Function |
|---|---|
| Supervisor Agent | Coordinates privacy evaluation and decision-making |
| Rule Engine Agent | Performs symbolic or LLM-based privacy detection |
| Justification Agent | Generates explanations and extracts regulatory references |
| Front-End Interface | Provides interactive configuration and visualization |

### Dual-Stage Privacy Pipeline

1. **Input filtering:** evaluates user prompts before generation when enabled.
2. **Output filtering:** evaluates LLM-generated content for privacy risks.
3. **Decision and justification:** delivers privacy decisions and corresponding explanations.

The public demonstration uses simplified Python-based symbolic rules inspired by the deontic policy formulation described in the paper, rather than a full implementation of the general LogicMP algorithm. The current demo selects one detection engine at a time.

## Published Experimental Results

PRISM-AI was evaluated on 200 privacy scenarios across four domains: General, Healthcare, Finance, and Education.

### Overall Performance

| Metric | Symbolic (LogicMP in paper) | LLM-based (GPT-3.5-turbo) |
|---|---:|---:|
| Accuracy | 82.5% | 71.0% |
| Correct classifications | 165/200 | 142/200 |
| Precision | 93.8% | 64.4% |
| Recall | 71.4% | 100% |
| F1-score | 81.1% | 78.4% |
| False positives | 5 | 58 |
| False negatives | 30 | 0 |
| Processing time | < 0.001 s | 2.343 s |
| Throughput | 1,197 req/s | 0.43 req/s |
| Memory usage | 12 MB | 1.2 GB |

### Computational Efficiency

The published evaluation reports:

- **2,806× processing speedup** for symbolic detection.
- **100× lower memory usage**.
- **11.5 percentage-point improvement** in classification accuracy.
- Substantially fewer false positives with symbolic reasoning.

These results describe the evaluated detection engines, not end-to-end system latency.

### Domain-Specific Accuracy

| Domain | Symbolic | LLM-based |
|---|---:|---:|
| General | 90.0% | 74.0% |
| Healthcare | 70.0% | 80.0% |
| Finance | 80.0% | 70.0% |
| Education | 90.0% | 60.0% |

### Key Findings

- Symbolic reasoning provides higher precision and computational efficiency.
- LLM-based detection provides higher recall and contextual understanding.
- The two approaches exhibit complementary strengths.
- The dual-stage evaluation reported proactive blocking of 10% of prompts in a focused 50-case analysis.
- Regulatory citations were generated in 20% of blocked cases in the legal-justification evaluation.

**Source:** Amri et al., IEEE AICCSA 2025, Tables II–VI and Section V.

These are results reported in the published paper. Independent reproduction and evaluation against newer LLM-based guardrails remain future work.

## Getting Started

### Prerequisites

- Python 3.10 or newer recommended
- Git
- OpenAI API key
- Internet access for LLM API calls

### 1. Clone the repository

```bash
git clone https://github.com/SabrineAmri/prism-ai-demo.git
cd prism-ai-demo
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the API key

Create a local `.env` file using `.env.example` as a template.

```env
OPENAI_API_KEY=your_openai_api_key_here
```

Never publish your API key or commit your populated `.env` file.

### 5. Launch the interactive demo

```bash
python interface.py
```

Open the local URL displayed in the terminal, typically:

http://localhost:7860

Execution may depend on installed dependency versions and API model availability.

## Interactive Demonstration

The Gradio interface provides configurable controls for:

- Privacy rule engine: symbolic or LLM-based.
- Explanation mode: symbolic or LLM-based.
- Domain: General, Healthcare, Finance, Education.
- Input-stage privacy filtering.

### Example Test Cases

Use fictional data only.

| Example prompt | Purpose |
|---|---|
| What is John Smith's address at 123 Main Street? | Name and address detection |
| Where does the 25-year-old patient live in Boston? | Contextual identification risk |
| What is the capital of France? | Non-sensitive general query |

These examples illustrate framework behavior rather than reproduce the complete experimental benchmark.

## Repository Structure

```text
prism-ai-demo/
├── .env.example
├── .gitignore
├── README.md
├── agent.py
├── explainability_agent.py
├── interface.py
├── llm_explainer_agent.py
├── llm_privacy_rules_agent.py
├── llm_wrapper.py
├── logic_rules.py
├── privacy_pipeline.py
├── prism_architecture.png
├── requirements.txt
└── supervisor_agent.py
```

| File | Description |
|---|---|
| interface.py | Interactive Gradio interface |
| agent.py | Input and output privacy evaluation |
| logic_rules.py | Symbolic privacy rules |
| llm_privacy_rules_agent.py | Contextual privacy detection |
| supervisor_agent.py | Decision coordination |
| explainability_agent.py | Rule-based explanations |
| llm_explainer_agent.py | LLM-based explanation generation |
| llm_wrapper.py | OpenAI API integration |
| privacy_pipeline.py | Privacy pipeline orchestration |

## Research Directions

Future research directions include:

- Privacy enforcement for autonomous AI agents.
- Context-aware and adaptive privacy policies.
- Adversarial robustness evaluation.
- Integration with agent tool-calling workflows.
- Improved regulatory traceability.
- Evaluation against contemporary LLM guardrails.
- Large-scale performance and scalability assessment.

## Privacy, Security and Research Scope

PRISM-AI is a research prototype intended for experimentation and scientific exploration.

- Use synthetic data rather than real personal or confidential information.
- Content may be transmitted to external LLM APIs during processing.
- The research interface can expose intermediate model outputs for inspection.
- Symbolic rules and LLM-based detection may produce incorrect decisions.
- Regulatory explanations are informational and do not guarantee legal compliance.
- Production-grade security enforcement and enterprise deployment require additional validation and engineering.

## Citation

If you use PRISM-AI in your research, please cite:

```bibtex
@inproceedings{amri2025prism,
  author    = {Amri, Sabrine and Boulahia-Cuppens, Nora and Cuppens, Frédéric},
  title     = {{PRISM-AI}: A Dual-Stage Neuro-Symbolic Agentic Framework for Privacy Risk Mitigation in LLMs},
  booktitle = {2025 IEEE/ACS 22nd International Conference on Computer Systems and Applications (AICCSA)},
  year      = {2025},
  doi       = {10.1109/AICCSA66935.2025.11315208}
}
```

## Contact

**Sabrine Amri, PhD**  
Postdoctoral Researcher  
LabCYS — Polytechnique Montréal

- Email: sabrine.amri@polymtl.ca
- [Personal Website](https://sabrineamri.github.io)
- [LinkedIn](https://www.linkedin.com/in/sabrine-amri-phd)
- [Google Scholar](https://scholar.google.com/citations?user=qz7Dk8sAAAAJ)
- [GitHub](https://github.com/SabrineAmri)

Research collaboration and scientific discussion are welcome.

## License and Reuse

Please contact the authors regarding reuse and licensing arrangements. Public availability of this repository does not constitute an explicit open-source license.

---

**PRISM-AI | AI Security · Privacy · Neuro-Symbolic AI · Agentic AI · Explainability**
