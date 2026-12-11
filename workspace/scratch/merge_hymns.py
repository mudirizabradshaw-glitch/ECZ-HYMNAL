import json
import os
import subprocess

# Run the generators
print("Running generate_hymns.py...")
subprocess.run(["python3", "workspace/scratch/generate_hymns.py"], check=True)

print("Running generate_hymns_part2.py...")
subprocess.run(["python3", "workspace/scratch/generate_hymns_part2.py"], check=True)

print("Running generate_hymns_part3.py...")
subprocess.run(["python3", "workspace/scratch/generate_hymns_part3.py"], check=True)

# Merge
print("Merging hymn partitions...")
with open("app/src/main/assets/hymns.json", "r", encoding="utf-8") as f:
    part1 = json.load(f)

with open("app/src/main/assets/hymns_part2.json", "r", encoding="utf-8") as f:
    part2 = json.load(f)

with open("app/src/main/assets/hymns_part3.json", "r", encoding="utf-8") as f:
    part3 = json.load(f)

total_hymns = part1 + part2 + part3

# Sort by id to make sure everything is perfect
total_hymns.sort(key=lambda x: x["id"])

# Write final combined hymns
os.makedirs("app/src/main/assets", exist_ok=True)
with open("app/src/main/assets/hymns.json", "w", encoding="utf-8") as f:
    json.dump(total_hymns, f, indent=2, ensure_ascii=False)

# Clean up part files
if os.path.exists("app/src/main/assets/hymns_part2.json"):
    os.remove("app/src/main/assets/hymns_part2.json")
if os.path.exists("app/src/main/assets/hymns_part3.json"):
    os.remove("app/src/main/assets/hymns_part3.json")

print(f"Successfully compiled, merged, and cleaned up {len(total_hymns)} hymns!")
