import json
from pathlib import Path

CONFIG = Path("01-python\\w-03-函数与模块\\config.json")

def load_config():
    if CONFIG.exists():
        return json.loads(CONFIG.read_text(encoding="utf-8"))
    return {"theme":"light", "lang":"zh"}

def save_config(cfg):
    CONFIG.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf=8")

cfg = load_config()
cfg["theme"] = "dark"
save_config(cfg)
print("已保存：",cfg)