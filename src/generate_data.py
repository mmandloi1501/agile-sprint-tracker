import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime, timedelta
import random
import os

fake = Faker()
random.seed(42)
np.random.seed(42)

# ── Configuration ────────────────────────────────────────
TEAM_MEMBERS = [
    "Arjun Patel", "Sarah O'Brien", "James Murphy",
    "Priya Sharma", "Conor Walsh", "Emily Chen"
]

EPICS = [
    "User Authentication", "Dashboard Redesign",
    "API Integration", "Reporting Module",
    "Mobile App", "Data Pipeline"
]

ISSUE_TYPES = ["Story", "Bug", "Task", "Sub-task"]
PRIORITIES   = ["High", "Medium", "Low"]
STATUSES     = ["Done", "In Progress", "To Do", "Blocked"]

NUM_SPRINTS  = 8
START_DATE   = datetime(2024, 1, 1)

# ── Generate Sprints ─────────────────────────────────────
sprints = []
for i in range(1, NUM_SPRINTS + 1):
    start = START_DATE + timedelta(weeks=(i - 1) * 2)
    end   = start + timedelta(weeks=2)
    sprints.append({
        "sprint_id":   i,
        "sprint_name": f"Sprint {i}",
        "start_date":  start.strftime("%Y-%m-%d"),
        "end_date":    end.strftime("%Y-%m-%d"),
        "sprint_goal": fake.sentence(nb_words=8)
    })

sprints_df = pd.DataFrame(sprints)

# ── Generate Tickets ─────────────────────────────────────
tickets = []
ticket_id = 1

for sprint in sprints:
    num_tickets = random.randint(15, 25)
    sprint_capacity = random.randint(40, 60)

    for _ in range(num_tickets):
        issue_type = random.choices(
            ISSUE_TYPES, weights=[50, 20, 25, 5])[0]
        story_points = random.choices(
            [1, 2, 3, 5, 8, 13], weights=[10, 20, 30, 25, 10, 5])[0]
        assignee = random.choice(TEAM_MEMBERS)
        priority = random.choices(
            PRIORITIES, weights=[30, 50, 20])[0]

        # Realistic completion logic
        if sprint["sprint_id"] < NUM_SPRINTS:
            if priority == "High":
                done_prob = 0.85
            elif priority == "Medium":
                done_prob = 0.70
            else:
                done_prob = 0.55
        else:
            done_prob = 0.40  # current sprint less complete

        status = random.choices(
            ["Done", "In Progress", "To Do", "Blocked"],
            weights=[
                done_prob * 100,
                15,
                (1 - done_prob) * 80,
                5
            ]
        )[0]

        # Days to complete
        if status == "Done":
            days_to_complete = random.randint(1, 14)
        else:
            days_to_complete = None

        # Blocker flag
        is_blocked = 1 if status == "Blocked" else random.choices(
            [0, 1], weights=[90, 10])[0]

        tickets.append({
            "ticket_id":       f"PROJ-{ticket_id:03d}",
            "sprint_id":       sprint["sprint_id"],
            "sprint_name":     sprint["sprint_name"],
            "issue_type":      issue_type,
            "priority":        priority,
            "story_points":    story_points,
            "assignee":        assignee,
            "epic":            random.choice(EPICS),
            "status":          status,
            "days_to_complete": days_to_complete,
            "is_blocked":      is_blocked,
            "created_date":    sprint["start_date"]
        })
        ticket_id += 1

tickets_df = pd.DataFrame(tickets)

# ── Generate Daily Burndown ──────────────────────────────
burndown_rows = []

for sprint in sprints:
    sprint_tickets = tickets_df[
        tickets_df["sprint_id"] == sprint["sprint_id"]]
    total_points = sprint_tickets["story_points"].sum()
    days = 10  # 2-week sprint = 10 working days

    remaining = total_points
    ideal_burn = total_points / days

    for day in range(days + 1):
        date = datetime.strptime(
            sprint["start_date"], "%Y-%m-%d") + timedelta(days=day)

        # Ideal line
        ideal = round(total_points - (ideal_burn * day), 1)

        # Actual line — realistic with slow start
        if day == 0:
            actual = total_points
        else:
            if day < 3:
                burn = random.uniform(0, ideal_burn * 0.8)
            elif day < 7:
                burn = random.uniform(
                    ideal_burn * 0.8, ideal_burn * 1.3)
            else:
                burn = random.uniform(
                    ideal_burn * 1.0, ideal_burn * 1.5)
            remaining = max(0, remaining - burn)
            actual = round(remaining, 1)

        burndown_rows.append({
            "sprint_id":   sprint["sprint_id"],
            "sprint_name": sprint["sprint_name"],
            "day":         day,
            "date":        date.strftime("%Y-%m-%d"),
            "ideal":       max(0, ideal),
            "actual":      actual,
            "total_points": total_points
        })

burndown_df = pd.DataFrame(burndown_rows)

# ── Save all data ────────────────────────────────────────
os.makedirs("data", exist_ok=True)
sprints_df.to_csv("data/sprints.csv",  index=False)
tickets_df.to_csv("data/tickets.csv",  index=False)
burndown_df.to_csv("data/burndown.csv", index=False)

print("✅ Data generated successfully!")
print(f"   Sprints:  {len(sprints_df)}")
print(f"   Tickets:  {len(tickets_df)}")
print(f"   Burndown: {len(burndown_df)} daily records")
print(f"\nSample ticket:")
print(tickets_df.head(2).to_string())