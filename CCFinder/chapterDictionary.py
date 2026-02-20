import json
from pathlib import Path

json_files = list(Path("data/chapters").glob("*.json"))[:10]

def returnDictionary():
    chapter_dict = {}

    chapter_files = Path("chapters").glob("*.json")

    for file_path in chapter_files:
        with open(file_path, "r", encoding="utf-8") as f:
            chapter_data = json.load(f)   # ← NOW it's a dict

        chapter_dict[chapter_data["chapter"]] = chapter_data["chapter_name"]

    return chapter_dict

#print(chapter_dict)
