# Versioned Prompt Registry for IT Incident Analysis and Root Cause Analysis

## 1. Project Overview

This project implements a versioned Prompt Registry for an IT Services
Incident Analysis and Root Cause Analysis use case.

The system demonstrates how structured prompts, Pydantic validation,
Golden Set evaluation and model comparison can support reliable
LLM-assisted incident management.

## 2. Business Use Case

The project simulates IT support scenarios involving:

- Database availability and connectivity issues
- ETL and data pipeline failures
- Cloud migration issues
- Application errors
- Network and authentication problems
- Security-related incidents

## 3. Prompt Registry

Four distinct prompts are implemented:

| Prompt ID | Description |
|---|---|
| PROMPT_001 | Incident Information Extractor |
| PROMPT_002 | Incident Classifier |
| PROMPT_003 | Incident Resolution Advisor |
| PROMPT_004 | Root Cause Analysis Report Generator |

PROMPT_002 has two versions (1.0 and 2.0).

The registry stores prompt metadata and supports retrieval through
the Python API in registry/registry.py.

## 4. Structured Validation

Pydantic v2 schemas define input and output structures.

Business rules include:
- Severity-to-priority mapping.
- Root cause status validation.
- RCA finalisation requirements.
- Confidence range validation.

## 5. Golden Set

The project uses 24 synthetic IT incident records:
- 20 normal cases.
- 4 edge/adversarial cases.

Expected outputs are maintained as ground truth for evaluation.

See data/DATA_STATEMENT.md for the data handling declaration.

## 6. Model Evaluation

Three permitted model families were evaluated:

| Model | Provider |
|---|---|
| Qwen2.5-1.5B-Instruct | Hugging Face Transformers |
| DeepSeek-R1-Distill-Qwen-1.5B | Hugging Face Transformers |
| gpt-oss-20b | Groq |

The evaluation focused on incident category, severity, priority and
routing-team classification.

See eval/results/three_model_comparison.csv for the consolidated
comparison.

IMPORTANT: Original per-incident evaluation records are retained in the results directory for all three evaluated models. These files contain model responses, first-pass validation results, repair/retry outcomes and evaluation metrics. The consolidated comparison is available in three_model_comparison.csv. Repair and retry strategies differed between models and should be considered when interpreting the results.

The evaluation script and metrics module are available under eval/.
The evaluation script was functionally tested using four ground-truth
test records. This functional test is not a model-performance result.

## 7. Token counts

| Prompt | Token count |
|---|---:|
| PROMPT_001 v1.0 | 893 |
| PROMPT_002 v1.0 | 948 |
| PROMPT_003 v1.0 | 1,306 |
| PROMPT_004 v1.0 | 1,241 |
| **Total** | **4,388** |

The counts were measured using the Qwen2.5-0.5B-Instruct tokenizer.

## 8. Model Migration Recommendation

Based on the recorded comparison, gpt-oss-20b is the recommended
candidate for the simulated incident-classification use case.

It achieved the highest recorded average accuracy and weighted F1
among the three evaluated models.

Qwen is a potential alternative. DeepSeek requires further evaluation
before selection.

This recommendation is limited to the synthetic Golden Set and
does not establish production readiness.

## 9. Reproducibility

The evaluation script can calculate metrics from a JSON prediction file:

    python eval/evaluate.py --model MODEL_NAME --prompt-version 1.0 --predictions PATH_TO_PREDICTIONS.json

Install the required Python packages:

    pip install pydantic pandas scikit-learn

Model inference requires the corresponding model libraries or hosted
provider access and appropriate configuration.

## 10. Limitations
Model comparison is based on PROMPT_002, the incident classifier, rather than all four prompts.
- The Golden Set contains only 24 synthetic records.
- Repair and retry procedures differed between models.
- Production validation with appropriately anonymised real-world
  incident tickets is required.
- Latency and token usage were not included in the reported comparison.
- Hosted inference cost was not measured.
- Model hardware and quantisation details should be reported where available.
- Schema validity after repair does not necessarily mean the model's classification was correct.

## 11. AI Assistant Declaration

AI assistance was used to support coding, debugging, documentation
and explanation during project development.

The project scenario, business rules, prompt design, Golden Set
curation, interpretation of evaluation results and final academic
submission should be reviewed and owned by the student.

## 12. ## 11. Project Structure

```text
IT_Incident_Analysis_RCA/
│
├── data/
│   ├── DATA_STATEMENT.md
│   └── golden_set.json
│
├── eval/
│   ├── results/
│   │   ├── deepseek_reconstructed_summary.json
│   │   ├── evaluation_script_test.json
│   │   ├── gptoss20b_reconstructed_summary.json
│   │   ├── qwen_reconstructed_summary.json
│   │   ├── three_model_comparison.csv
│   │   ├── three_model_comparison.json
│   │   └── token_count_evidence.json
│   │
│   ├── evaluate.py
│   └── metrics.py
│
├── evaluation/
│   └── classification_ground_truth.csv
│
├── models/
│   └── config.yaml
│
├── prompts/
│   ├── PROMPT_001_v1.json
│   ├── PROMPT_002_v1.json
│   ├── PROMPT_002_v2.json
│   ├── PROMPT_003_v1.json
│   └── PROMPT_004_v1.json
│
├── registry/
│   ├── prompt_registry.json
│   └── registry.py
│
├── results/
│   ├── deepseek_formal_evaluation.json
│   ├── deepseek_reconstructed_summary.json
│   ├── gptoss20b_formal_evaluation.json
│   ├── gptoss20b_reconstructed_summary.json
│   ├── qwen_formal_evaluation.json
│   ├── qwen_inc001_evaluation.json
│   ├── qwen_reconstructed_summary.json
│   ├── test_predictions.json
│   ├── three_model_comparison.csv
│   ├── three_model_comparison.json
│   └── token_count_evidence.json
│
├── schemas/
│   └── pydantic_schemas.py
│
├── .gitignore
├── README.md
└── report.pdf
├── IT_Incident_Analysis_RCA.ipynb
```
