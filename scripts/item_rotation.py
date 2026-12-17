from datetime import date, timedelta
from pathlib import Path
import tomllib

BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_PATH = BASE_DIR / "user" / "item_rotation.toml"


def get_item(start_date: date, target_date: date, values: list[str]) -> str:
    """按轮转周期取目标日期对应的特征值。"""
    interval = (target_date - start_date).days
    return values[interval % len(values)]


def load_config(path: Path) -> dict:
    with path.open("rb") as f:          # tomllib 必须用二进制模式
        return tomllib.load(f)


def main() -> None:
    config = load_config(CONFIG_PATH)
    items = config["items"]              # 脚本自动获取物品数量

    today = date.today()
    tomorrow = today + timedelta(days=1)

    for label, target in (("今日", today), ("明日", tomorrow)):
        for item in items:
            start = date.fromisoformat(item["start_date"])
            value = get_item(start, target, item["values"])
            print(f"{label}{item['name']}{item['feature']}：{value}")
        print()   # 今日、明日之间空一行


if __name__ == "__main__":
    main()