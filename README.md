# 📋 Agile Sprint Performance Tracker

> Real-time visibility into sprint health, velocity, blockers and team 
> performance — simulating real Jira workflows with Python and Streamlit.

[![Python](https://img.shields.io/badge/Python-3.11-blue)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-Live_Demo-red)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)

## Overview

This project simulates an Agile sprint management dashboard — the kind 
used daily by Business Analysts, Scrum Masters and Product Owners in 
tech teams worldwide.

**Business problem:** Without real-time sprint visibility, teams miss 
blockers, underestimate velocity, and fail sprint goals. This dashboard 
gives instant clarity on team performance and delivery risk.

## Features

- 🔥 Burndown chart — actual vs ideal progress per sprint
- ⚡ Velocity tracking — story points completed across 8 sprints  
- 👥 Team workload — story point distribution per team member
- 🚨 Priority breakdown — High/Medium/Low ticket status split
- 🗺️ Epic progress — completion % per epic
- 🎫 Live backlog — filterable ticket table by sprint and assignee

## Dataset

Synthetically generated using Python Faker — 156 realistic tickets 
across 8 sprints with burndown data, mimicking real Jira exports.

## Key Metrics Tracked

| Metric | Description |
|--------|-------------|
| Velocity | Story points completed per sprint |
| Completion Rate | % of planned points delivered |
| Burndown | Daily remaining points vs ideal |
| Blockers | Count of blocked tickets per sprint |
| Epic Progress | Completion % per business epic |

## Project Structure
agile-sprint-tracker/
├── data/
│   ├── tickets.csv       ← 156 simulated Jira tickets
│   ├── sprints.csv       ← 8 sprint definitions
│   └── burndown.csv      ← Daily burndown per sprint
├── src/
│   └── generate_data.py  ← Synthetic data generator
├── dashboard/
│   └── app.py            ← Streamlit dashboard
└── README.md

## How to Run

```bash
git clone https://github.com/yourusername/agile-sprint-tracker
cd agile-sprint-tracker
pip install -r requirements.txt
streamlit run dashboard/app.py
```

## Skills Demonstrated

`Python` `Streamlit` `Plotly` `Pandas` `Agile` `Scrum` `Sprint Planning`
`Velocity Tracking` `Burndown Charts` `KPI Design` `Data Visualisation`
`Business Analysis` `User Stories`

## Author

Mohit Mandloi — MSc Business Analytics, TUS 2025  
[LinkedIn]