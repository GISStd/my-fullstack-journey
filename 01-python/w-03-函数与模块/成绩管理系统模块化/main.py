# main.py
from score_app import analyzer, storage

data = storage.load()
data.append({"name":"小明", "math": 90})
storage.save(data)

print(analyzer.average(data, "math"))