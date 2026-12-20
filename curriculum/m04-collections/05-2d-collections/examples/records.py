users = [
    {"name": "Ada", "age": 36, "langs": ["python", "c"]},
    {"name": "Bo", "age": 17, "langs": ["js"]},
    {"name": "Cy", "age": 25, "langs": ["python", "go"]},
]

adults = [u["name"] for u in users if u["age"] >= 18]
print(adults)

avg = sum(u["age"] for u in users) / len(users)
print(f"average age {avg:.1f}")

pythonistas = [u["name"] for u in users if "python" in u["langs"]]
print(pythonistas)
