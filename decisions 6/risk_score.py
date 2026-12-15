# Login Risk Score

score = 0

failed = int(input("Failed attempts: "))
hour = int(input("Login hour (0-23): "))
device = input("New device (yes/no): ")

if failed >= 3:
    score += 40

if hour < 6:
    score += 30

if device == "yes":
    score += 30

if score >= 70:
    level = "HIGH"
elif score >= 30:
    level = "MEDIUM"
else:
    level = "LOW"

print("Risk score:", score, "(" + level + ")")