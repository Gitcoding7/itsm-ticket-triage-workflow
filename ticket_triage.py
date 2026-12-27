import csv

SLA_RULES = {
    ("High", "High"): ("P1", "15 mins", "4 hours"),
    ("Medium", "High"): ("P2", "30 mins", "8 hours"),
    ("Low", "Medium"): ("P3", "2 hours", "24 hours"),
    ("Low", "Low"): ("P4", "4 hours", "72 hours"),
}

def triage_tickets(csv_file):
    print("\n--- IT Service Desk Ticket Triage Report ---\n")
    with open(csv_file, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            priority, response_sla, resolution_sla = SLA_RULES.get(
                (row["impact"], row["urgency"]), ("P4", "4 hours", "72 hours")
            )
            print(
                f"[{priority}] {row['ticket_id']} | {row['category']} | "
                f"Response: {response_sla}, Resolve: {resolution_sla} | "
                f"Issue: {row['description']}"
            )

if __name__ == "__main__":
    triage_tickets("sample_tickets.csv")
