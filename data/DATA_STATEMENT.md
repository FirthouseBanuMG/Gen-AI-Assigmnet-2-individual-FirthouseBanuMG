# Data Handling Statement

## Project
Versioned Prompt Registry for IT Incident Analysis and Root Cause Analysis

## Data Source
This project uses a synthetic Golden Set containing 24 IT incident records.
The records were created for academic evaluation and do not contain actual
production incident tickets or confidential organisational information.

## Reason for Using Synthetic Data
Real organisational incident tickets may contain confidential information,
including customer details, system configurations, internal infrastructure
information and security-related details. Therefore, synthetic records were
used instead of exporting actual company data.

## Business Relevance
The synthetic records are designed to reflect realistic IT services and
data engineering support scenarios, including:
- Database availability and connectivity issues
- ETL and data pipeline failures
- Cloud migration issues
- Application errors
- Network and authentication problems
- Security-related and adversarial incident descriptions

## Data Structure
The Golden Set follows an IT incident ticket structure containing fields
such as incident ID, application, environment, source system, target system,
incident description and business impact.

Expected category, severity, root cause, resolution and routing team are
maintained as ground-truth fields for evaluation. These expected fields
must not be provided to the model as input during evaluation.

## Privacy and Security
No real customer names, employee personal information, passwords, API keys,
production credentials or confidential financial information are included.

## Evaluation
The dataset contains 24 cases:
- 20 normal incident cases
- 4 edge/adversarial cases

The expected outputs were manually curated for this academic project and
used as ground truth for evaluating model predictions.

## Limitations
The dataset is synthetic and relatively small. Evaluation results may not
represent performance on a full-scale production incident management system.
Further validation using appropriately anonymised organisational data would
be required before production deployment.