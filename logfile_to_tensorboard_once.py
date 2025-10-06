import re
import os
from tensorboardX import SummaryWriter

# === Настройки ===
LOG_PATH = "llm-checkpoints/main.log"
RUN_DIR = "runs/llm_train"

# === Создаём writer для TensorBoard ===
writer = SummaryWriter(RUN_DIR)

# === Регулярка для разбора строк ===
pattern = re.compile(
    r"s:(?P<step>\d+)"
    r"(?:\s+trl:(?P<train_loss>[0-9.]+))?"
    r"(?:\s+tel:(?P<val_loss>[0-9.]+))?"
    r"(?:\s+lr:(?P<lr>[0-9.eE+-]+))?"
    r"(?:\s+norm:(?P<norm>[0-9.]+))?"
)

def main():
    if not os.path.exists(LOG_PATH):
        print(f"[ERROR] Log file not found: {LOG_PATH}")
        return

    print(f"[INFO] Reading and logging existing data from {LOG_PATH}...")

    count = 0
    with open(LOG_PATH, "r") as f:
        for line in f:
            match = pattern.search(line)
            if not match:
                continue
            data = {k: float(v) for k, v in match.groupdict().items() if v is not None}
            step = int(data.pop("step", 0))
            for key, value in data.items():
                writer.add_scalar(key, value, step)
            count += 1

    writer.close()
    print(f"[INFO] Logged {count} entries to TensorBoard in '{RUN_DIR}'")

if __name__ == "__main__":
    main()
