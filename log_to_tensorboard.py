import time
import re
import os
from tensorboardX import SummaryWriter

# === Настройки ===
LOG_PATH = "llm-checkpoints/main.log"
RUN_DIR = "runs/llm_train"

writer = SummaryWriter(RUN_DIR)

pattern = re.compile(
    r"s:(?P<step>\d+)"
    r"(?:\s+trl:(?P<train_loss>[0-9.]+))?"
    r"(?:\s+tel:(?P<val_loss>[0-9.]+))?"
    r"(?:\s+lr:(?P<lr>[0-9.eE+-]+))?"
    r"(?:\s+norm:(?P<norm>[0-9.]+))?"
)

def follow(file):
    """Следит за файлом и выдаёт новые строки"""
    file.seek(0, os.SEEK_END)
    while True:
        line = file.readline()
        if not line:
            time.sleep(0.5)
            continue
        yield line.strip()

def main():
    print("[INFO] Logging to TensorBoard (runs/llm_train)...")
    with open(LOG_PATH, "r") as f:
        for line in follow(f):
            match = pattern.search(line)
            if not match:
                continue
            data = {k: float(v) for k, v in match.groupdict().items() if v is not None}
            step = int(data.pop("step", 0))
            for key, value in data.items():
                writer.add_scalar(key, value, step)
            print(f"[Step {step}] Logged: {data}")

if __name__ == "__main__":
    main()

