
# Clara Answers Automation Pipeline

This project implements an automated pipeline that converts demo and onboarding call transcripts into a structured configuration for a Retell AI voice agent.

The system extracts operational information from conversations, generates an initial agent configuration (v1), and updates the configuration after onboarding (v2).

---

# Architecture

The pipeline converts conversational data into a structured AI agent configuration.

Demo Call Transcript
        ↓
Information Extraction
        ↓
Account Memo JSON
        ↓
Agent Prompt Generator
        ↓
Store Outputs (v1)
        ↓
Onboarding Transcript
        ↓
Update / Patch Existing Account Data
        ↓
Generate Updated Agent Configuration (v2)
        ↓
Generate Change Log

---

# Features

- Demo call transcript extraction
- Structured account memo generation
- Retell agent prompt generation
- Onboarding update pipeline
- Versioning (v1 → v2)
- Automatic diff / changelog generation
- Batch processing of multiple accounts
- Simple HTML dashboard

---

# Project Structure
clara-automation-pro
│
├ dataset
│   ├ demo_calls
│   └ onboarding_calls
│
├ scripts
│   ├ extract_demo.py
│   ├ agent_generator.py
│   ├ process_onboarding.py
│   ├ diff.py
│   └ utils.py
│
├ workflows
│   └ run_pipeline.sh  (or run_pipeline.py)
│
├ outputs
│   └ accounts
│       └ demo_001
│           ├ v1
│           └ v2
│
├ changelog
│
├ dashboard
│   └ index.html
│
└ README.md


---

# Dataset

The pipeline expects transcripts placed in:

dataset/demo_calls
dataset/onboarding_calls

Demo calls generate the **initial configuration (v1)**.

Onboarding calls update the configuration to **v2**.

---

# Running the Pipeline

## 1 Install Python

Python 3.8+ recommended.

---

## 2 Navigate to Project
cd clara-automation-pro


---

## 3 Run Pipeline


bash workflows/run_pipeline.sh


The pipeline will:

1. Extract data from demo transcripts
2. Generate account memo JSON
3. Generate Retell agent prompt configuration
4. Process onboarding transcripts
5. Update the configuration
6. Generate changelog files

---

# Outputs

Outputs are stored under:
outputs/accounts/<account_id>


Example:


outputs/accounts/demo_001/v1
outputs/accounts/demo_001/v2


v1 = configuration generated from demo call  
v2 = updated configuration after onboarding.

---

# Change Log

Changes between v1 and v2 are recorded in:
changelog/<account_id>.md


Example:


business_hours changed from 9am-5pm → 8am-6pm

emergency_definition updated


---

# Dashboard

A simple HTML dashboard is provided.

Open:


dashboard/index.html


to view the project overview.

---

# Limitations

- Extraction uses rule-based parsing and assumes reasonably structured transcripts.
- Complex or highly unstructured transcripts may require improved NLP extraction.
- Retell agent creation is represented as a JSON specification rather than direct API integration due to free-tier constraints.

---

# Future Improvements

With production access the following could be added:

- direct Retell API integration
- LLM-based extraction for better accuracy
- automated speech-to-text transcription
- web UI for agent configuration review