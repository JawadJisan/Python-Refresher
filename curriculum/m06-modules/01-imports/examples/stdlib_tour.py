import json
import math
import statistics
from datetime import date, datetime, timedelta

print(math.ceil(4.6), math.floor(4.6), math.sqrt(16), round(math.pi, 4))
print(statistics.mean([3, 4, 8]), statistics.median([3, 4, 8, 10]))

today = date.today()
print("in 30 days:", today + timedelta(days=30))
print("now:", datetime.now().strftime("%Y-%m-%d %H:%M"))

data = {"name": "Ada", "langs": ["python", "c"]}
text = json.dumps(data)              # dict -> JSON string
print(text, json.loads(text) == data)
