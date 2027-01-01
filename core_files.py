"""Count top-level functional Python files at selected Bitcoin Core tags."""
import json
from urllib.request import urlopen


def count(tag):
    url = f"https://api.github.com/repos/bitcoin/bitcoin/contents/test/functional?ref={tag}"
    with urlopen(url, timeout=30) as response:
        files = json.load(response)
    if len(files) >= 1000:
        raise ValueError("Check the GitHub directory limit")
    return sum(f["type"] == "file" and f["name"].endswith(".py") for f in files)


if __name__ == "__main__":
    for tag in ("v0.17.0", "v0.19.0.1", "v22.0", "v24.0.1", "v26.0", "v28.0", "v30.0", "v32.0"):
        print(tag, count(tag), flush=True)
