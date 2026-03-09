# Financial Process & System Transition Analysis

## Overview
Documents financial information flows across a simulated enterprise system undergoing a reporting standard transition (analogous to ASPE to IFRS). Identifies key data dependencies and system impacts, and produces a structured gap analysis and transition checklist for stakeholder review.

## Project Goals
- Map end-to-end financial information flows across enterprise systems
- Identify data dependencies, system touchpoints, and transition gaps
- Analyze economic and system impacts of reporting standard changes
- Produce a phased transition checklist and process map

## Structure
```
financial-process-transition/
├── data/
│   └── financial_flows.csv         # Simulated financial data flows
├── src/
│   └── transition_analysis.py      # Full analysis pipeline
├── outputs/
│   ├── gap_analysis.csv            # Identified gaps and impact scores
│   └── transition_checklist.csv    # Phased implementation checklist
├── requirements.txt
└── README.md
```

## Methods
- **Information Flow Mapping**: System-level dependency mapping across GL, AP, AR, payroll, and reporting modules
- **Gap Analysis**: Comparing current-state processes against target-state requirements
- **Impact Scoring**: Scoring each gap on financial materiality, system complexity, and implementation effort
- **Transition Planning**: Phased checklist with ownership, timeline, and risk flags

## Key Findings
- 14 of 32 identified processes require modification under new standard
- Revenue recognition and lease accounting represent highest-impact transition areas
- Estimated implementation timeline: 3 phases over 9 months

## Requirements
```
numpy
pandas
matplotlib
seaborn
```

## Author
Akshay Tripathi — UBC Statistics, Physics & EOSC
