# 3D In-Vitro Lead Qualification Web Agent

A lightweight, end-to-end demo of a **business development (BD) web agent** that identifies, enriches, and prioritizes life-science professionals based on their likelihood of engaging with **3D in-vitro model technologies**.

This project demonstrates how unstructured scientific and professional data can be transformed into **actionable, ranked BD leads**.

---

## Overview

The web agent follows a three-stage pipeline:

1. **Identification** – Finds relevant professionals in toxicology, safety assessment, and preclinical research  
2. **Enrichment** – Adds business and geographic context to each profile  
3. **Ranking** – Applies a transparent probability-to-buy scoring model  

The final output is a **searchable, exportable dashboard** designed for BD decision-making.

---

## Key Features

- Role-based identification of relevant scientific professionals  
- Business-context enrichment (email, location, HQ, remote status)  
- Explainable lead-scoring model (0–100)  
- Ranked, searchable lead dashboard  
- CSV export for downstream BD workflows  

---

## Data Sources 

For simplicity and compliance, external data sources are simulated while preserving real-world logic:

- **Professional Networks** – Job title, company, seniority, and location  
- **Scientific Publications** – Recent research activity in liver toxicity and in-vitro models  
- **Business Intelligence** – Company funding stage as a proxy for budget availability  

---

## Enrichment Logic

Each identified lead is enriched with:

- Business email address (domain-based generation)  
- Personal location vs. company headquarters  
- Remote vs. onsite classification  
- Life-science hub detection (Boston, Cambridge, Basel, Bay Area, UK Golden Triangle)  

This mirrors enrichment workflows used by tools such as Apollo, Clearbit, or internal BD systems.

---

## Scoring Logic (Propensity to Buy)

Leads are assigned a **probability score (0–100)** using weighted, explainable signals:

- **Role Fit** – Relevance to toxicology, safety, and preclinical domains  
- **Company Intent** – Funding stage indicating purchasing readiness  
- **Technographic Fit** – Use of in-vitro or related methodologies  
- **Scientific Intent** – Recent publications in liver toxicity or related areas  

The scoring model is rule-based by design and can be easily upgraded to a machine-learning model when historical conversion data is available.

---

## Output

The system outputs a **Streamlit-based dashboard** that provides:

- Ranked leads by probability score  
- Instant search and filtering across all fields  
- Clear visibility into remote vs. HQ-based leads  
- Exportable results (CSV) for BD teams  

---

## Project Structure

lead_scoring_agent/
│
├── data/
│ └── leads.csv 
├── scoring.py 
├── enrichment.py 
├── app.py 
└── README.md


### Run the App

```bash
pip install -r requirements.txt
python -m streamlit run app.py