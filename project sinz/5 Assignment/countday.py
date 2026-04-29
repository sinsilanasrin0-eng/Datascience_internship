from datetime import datetime

d1 = input("Enter first date (YYYY-MM-DD): ")
d2 = input("Enter second date (YYYY-MM-DD): ")

date1 = datetime.strptime(d1, "%Y-%m-%d")
date2 = datetime.strptime(d2, "%Y-%m-%d")

print("Days between:", abs((date2 - date1).days))