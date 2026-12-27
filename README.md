# ITSM Ticket Triage & SLA Escalation Workflow

An automated L1/L2 IT Service Desk ticket triage utility and workflow guide that reads incoming incident tickets from a CSV file, classifies them into **P1–P4 priorities** based on Impact and Urgency, and assigns corresponding SLA response and resolution targets.

## Repository Files
- `ticket_triage.py` — Python script that parses incoming tickets and outputs prioritized SLA reports.
- `sample_tickets.csv` — Sample dataset containing incident tickets (VPN, Password, Software, Access).

## Priority & SLA Matrix
| Priority | Impact | Urgency | Response SLA | Resolution Target |
| :--- | :--- | :--- | :--- | :--- |
| **P1 (Critical)** | High | High | 15 mins | 4 hours |
| **P2 (High)** | Medium | High | 30 mins | 8 hours |
| **P3 (Moderate)** | Low | Medium | 2 hours | 24 hours |
| **P4 (Low)** | Low | Low | 4 hours | 72 hours |

## How to Run
```bash
python ticket_triage.py
