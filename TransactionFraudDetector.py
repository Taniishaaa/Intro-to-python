transactions = [
    {"id": 1, "user": "A", "amount": 500, "location": "Chennai"},
    {"id": 2, "user": "A", "amount": 45000, "location": "Delhi"},
    {"id": 3, "user": "A", "amount": 52000, "location": "Chennai"},
    {"id": 4, "user": "B", "amount": 200, "location": "Coimbatore"}
]

suspicious = []
user_locations = {}

for txn in transactions:
    user = txn["user"]

    # Rule 1: Amount > 50,000
    if txn["amount"] > 50000:
        suspicious.append(txn)
        continue

    # Rule 2: Same user, different locations (simulated)
    if user in user_locations and user_locations[user] != txn["location"]:
        suspicious.append(txn)
    else:
        user_locations[user] = txn["location"]

print("Suspicious Transactions:")
for txn in suspicious:
    print(txn)
