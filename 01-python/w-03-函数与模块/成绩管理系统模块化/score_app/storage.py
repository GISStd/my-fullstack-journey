# score_app/storage.py
import json
from pathlib import Path

# 定义一个文件 scores.json
PATH = Path("01-python\\w-03-函数与模块\\成绩管理系统模块化\\score_app\\scores.json")

def load():
    if not PATH.exists():
        return []
    return json.loads(PATH.read_text(encoding="utf-8"))

def save(data):
    PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")