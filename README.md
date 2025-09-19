# Task_07_Decision_Making

## Project Overview
This repository contains materials for **Research Task 7: Ethical Implications of Decision Making**.  
The goal is to transform an **LLM-generated narrative** (from NotebookLM) into a **stakeholder-facing decision report**, with emphasis on:
- Actionable recommendations
- Ethical and legal considerations
- Process documentation for audit and reproducibility

---
## Data Provenance
- **Source:** Syracuse University Women’s Basketball 2024–2025 official cumulative statistics (PDF).  
- **Collector:** Syracuse University Athletics Department.  
- **Notes:**  
  - Public dataset, no private/PII information.  
  - Data may be limited (aggregated stats, no play-by-play).  
  - Potential sampling bias (starters vs. bench).  

---

## Reproducibility
- All prompts and outputs are archived in `/prompts/` and `/report/`.  
- All statistics were recomputed using scripts in `/scripts/analysis.ipynb`.  
- Random seeds are logged in the notebook for reproducibility.  

---

## Ethical Notes
- LLM outputs are clearly labeled (see `report/Appendix A.md`).  
- All factual claims were validated against the original dataset.  
- Personnel-related recommendations require human and legal review.  

---

