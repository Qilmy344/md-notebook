from pathlib import Path

class SearchEngine:
    def __init__(self, notes_dir: Path):
        self.notes_dir = notes_dir

    def search(self, query: str, limit: int = 10) -> list:
        terms = query.lower().split()
        results = []
        for f in self.notes_dir.glob("*.md"):
            if f.name.startswith("."):
                continue
            content = f.read_text().lower()
            score = sum(content.count(t) for t in terms)
            if score > 0:
                title = f.stem.split("-", 1)[-1].replace("-", " ").title()
                results.append({"file": f.name, "title": title, "score": score})
        return sorted(results, key=lambda x: -x["score"])[:limit]
