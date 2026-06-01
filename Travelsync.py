class TravelerAgent:
    def __init__(self, name, budget, preferences):
        self.name = name
        self.budget = budget
        self.preferences = preferences

    def score_activity(self, activity):
        return self.preferences.get(activity, 0)


activities = {
    "Beach": 1000,
    "Water Sports": 3000,
    "Museum": 800,
    "Food Tour": 1500,
    "Fort Visit": 1200,
    "Shopping": 2000
}


traveler1 = TravelerAgent(
    "Rohit",
    10000,
    {
        "Beach": 10,
        "Water Sports": 9,
        "Museum": 2,
        "Food Tour": 4,
        "Fort Visit": 3,
        "Shopping": 5
    }
)

traveler2 = TravelerAgent(
    "Sneha",
    10000,
    {
        "Beach": 4,
        "Water Sports": 2,
        "Museum": 10,
        "Food Tour": 5,
        "Fort Visit": 9,
        "Shopping": 3
    }
)

traveler3 = TravelerAgent(
    "Arjun",
    10000,
    {
        "Beach": 5,
        "Water Sports": 3,
        "Museum": 4,
        "Food Tour": 10,
        "Fort Visit": 5,
        "Shopping": 7
    }
)

group = [traveler1, traveler2, traveler3]

activity_scores = {}

for activity in activities:
    total_score = 0

    for traveler in group:
        total_score += traveler.score_activity(activity)

    activity_scores[activity] = total_score


sorted_activities = sorted(
    activity_scores.items(),
    key=lambda x: x[1],
    reverse=True
)

total_budget = min(person.budget for person in group)

selected_plan = []
spent = 0

for activity, score in sorted_activities:
    cost = activities[activity]

    if spent + cost <= total_budget:
        selected_plan.append(activity)
        spent += cost


print("\n------ GROUP TRAVEL PLAN ------")
print("Available Budget:", total_budget)
print("Total Cost:", spent)

print("\nSelected Activities:")
for i, activity in enumerate(selected_plan, start=1):
    print(f"Day {i}: {activity}")

print("\nUtility Scores:")
for activity, score in sorted_activities:
    print(activity, "->", score)