import csv
import json
import os
import re
from collections import defaultdict, Counter

# Create CSV dataset
customers = [
    ["C101", "Rahul", 26, "Gold"],
    ["C102", "Priya", 27, "Gold"],
    ["C103", "Anil", 28, "Gold"],
    ["C104", "Sneha", 25, "Silver"],
    ["C105", "Kiran", 28, "Silver"],
    ["C106", "Arun", 35, "Bronze"]
]

with open("customers.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["customer_id", "name", "age", "membership"])
    writer.writerows(customers)

# Create JSON dataset
transactions = [
    {"transaction_id": "T5001", "amount": 3798, "payment": {"status": "success", "mode": "UPI"}},
    {"transaction_id": "T5002", "amount": 3998, "payment": {"status": "success", "mode": "Credit Card"}},
    {"transaction_id": "T5003", "amount": 2499, "payment": {"status": "success", "mode": "UPI"}, "coupon": "SAVE10"},
    {"transaction_id": "T5004", "amount": 1999, "payment": {"status": "failed", "mode": "Net Banking"}}
]

with open("transactions.json", "w") as f:
    json.dump(transactions, f, indent=2)

# Create TXT dataset
reviews = [
    "Excellent product and very good quality",
    "Amazing service and fast delivery",
    "Very happy with this product",
    "Good quality and excellent performance",
    "Defective smart watch and poor quality"
]

with open("reviews.txt", "w") as f:
    f.write("\n".join(reviews))

print("=" * 55)
print("ONLINE SHOPPING WEBSITE DATA ANALYSIS")
print("=" * 55)

# Structured data - CSV
membership_data = defaultdict(list)

with open("customers.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        membership_data[row["membership"]].append(int(row["age"]))

print("\n1. STRUCTURED DATA (CSV)")
for level, ages in membership_data.items():
    print(f"{level}: {len(ages)} customers, Average Age: {sum(ages)/len(ages):.1f}")

# Semi-structured data - JSON
with open("transactions.json") as f:
    data = json.load(f)

successful = [t for t in data if t["payment"]["status"] == "success"]
revenue = sum(t["amount"] for t in successful)
coupons = [t["transaction_id"] for t in data if "coupon" in t]

print("\n2. SEMI-STRUCTURED DATA (JSON)")
print("Total Transactions:", len(data))
print("Successful Transactions:", len(successful))
print("Total Revenue: Rs.", revenue)
print("Transactions with Coupon:", coupons)

payment_modes = Counter(t["payment"]["mode"] for t in data)
print("Payment Modes:", dict(payment_modes))

# Unstructured data - TXT
with open("reviews.txt") as f:
    reviews = f.read().splitlines()

positive = ["excellent", "good", "amazing", "happy", "fast"]
negative = ["defective", "poor", "bad"]

positive_count = 0
negative_count = 0

for review in reviews:
    words = re.findall(r"\b\w+\b", review.lower())
    if any(word in positive for word in words):
        positive_count += 1
    if any(word in negative for word in words):
        negative_count += 1

print("\n3. UNSTRUCTURED DATA (TXT)")
print("Total Reviews:", len(reviews))
print("Positive Reviews:", positive_count)
print("Negative Reviews:", negative_count)

# File size comparison
print("\n4. STORAGE REQUIREMENTS")
for filename in ["customers.csv", "reviews.txt", "transactions.json"]:
    print(filename, ":", os.path.getsize(filename), "bytes")

print("\n5. FINAL CLASSIFICATION")
print("CSV  : Structured Data")
print("JSON : Semi-Structured Data")
print("TXT  : Unstructured Data")

print("\nAnalysis Completed Successfully!")
print("=" * 55)
