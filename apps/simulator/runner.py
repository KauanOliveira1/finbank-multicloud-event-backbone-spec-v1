import sys

import yaml


def main(path: str) -> None:
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    scenario = data.get("scenario", {})
    print(f"scenario={scenario.get('id')} steps={len(data.get('steps', []))}")


if __name__ == "__main__":
    main(sys.argv[1])
