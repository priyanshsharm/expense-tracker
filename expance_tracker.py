import json
import os

if os.path.exists("weeks.json"):
    with open("weeks.json", "r") as f:
        weeks = json.load(f)
else:
    weeks = []


def check(question):
    while True:
        try:
            a = float(input(question))
            if a >= 0:
                return a
            else:
                print("no negative value")
        except ValueError:
            print("try again")


categories = ["food", "petrol", "milk"]
filled_week = None

# Step 1: fill last week's actual amounts if they are missing
if weeks:
    last_week = weeks[-1]
    if not last_week["actual"]:
        print("Last week:", last_week["week_start"], "- actual is missing")
        for i in categories:
            data1 = check("actual amount for " + i + ": ")
            last_week["actual"][i] = data1
        filled_week = last_week
    else:
        print("Last week's actual is already filled")
else:
    print("No previous weeks yet")

# Step 2: plan for the new week
planned = {}
actual = {}

week_start = input("enter the date: ")
week = {"week_start": week_start,
        "planned": planned,
        "actual": actual}

for i in categories:
    data = check("planned amount for " + i + ": ")
    planned[i] = data

weeks.append(week)

with open("weeks.json", "w") as f:
    json.dump(weeks, f)

# Step 3: summary of the week that was just filled
if filled_week is not None:
    print()
    print("----- Summary for week", filled_week["week_start"], "-----")
    total_planned = 0
    total_actual = 0
    for i in categories:
        a = filled_week["planned"][i]
        b = filled_week["actual"][i]
        c = a - b
        total_planned = total_planned + a
        total_actual = total_actual + b
        if c > 0:
            print("you saved", c, "in", i)
        elif c < 0:
            print("you overspent", abs(c), "in", i)
        else:
            print("you matched the plan in", i)
    print("total planned:", total_planned)
    print("total actual:", total_actual)
    e = total_planned - total_actual
    if e > 0:
        print("week was saved", e)
    elif e < 0:
        print("you overspent this week by", abs(e))
    else:
        print("you matched the plan this week")

# Step 4: show all past weeks
print()
print("----- All weeks -----")
for w in weeks:
    print("Week:", w["week_start"])
    p_total = 0
    a_total = 0
    for i in categories:
        p_total = p_total + w["planned"][i]
    if w["actual"]:
        for i in categories:
            a_total = a_total + w["actual"][i]
        print("  planned total:", p_total)
        print("  actual total:", a_total)
    else:
        print("  planned total:", p_total)
        print("  actual not filled yet")