# Fix the Stats

events = ["FAILED", "SUCCESS", "FAILED", "SUCCESS", "SUCCESS"]
minutes = [0, 30, 0, 15, 45]

# Error 1: Indentation Error
failed = 0

for event in events:
    if event == "FAILED":
        failed = failed + 1

print("Failed logins:", failed)

total = 0
count = 0

for value in minutes:
    if value > 0:
        total = total + value
        count = count + 1

# Error 2: Division Error
# Error 3: Print Position Error
print("Average session:", total / count, "minutes")

# Error 4: Range Error
for level in range(1, 5):
    print("Level", level)