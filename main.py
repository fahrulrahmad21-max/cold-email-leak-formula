LINE = "Formula: [Name], your [specific leak] is costing [team] [number] \u2014 fix in [time]? Example: Maya, your checkout leak is costing support 40 tickets a week \u2014 fix in 10 minutes?"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
