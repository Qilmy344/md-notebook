import frontmatter
import json
from datetime import datetime
from pathlib import Path

class NoteStore:
    def __init__(self, notes_dir: Path):
        self.notes_dir = notes_dir
        self.notes_dir.mkdir(parents=True, exist_ok=True)
        self._counter_file = notes_dir / ".counter.json"
        self._load_counter()

    def _load_counter(self):
        if self._counter_file.exists():
            self._counter = json.loads(self._counter_file.read_text())
        else:
            self._counter = {"next_id": 1}

    def _save_counter(self):
        self._counter_file.write_text(json.dumps(self._counter))

    def create(self, title: str, body: str = "", tags: list = None) -> dict:
        nid = self._counter["next_id"]
        self._counter["next_id"] = nid + 1
        self._save_counter()
        slug = title.lower().replace(" ", "-")[:50]
        filename = f"{nid:04d}-{slug}.md"
        filepath = self.notes_dir / filename
        post = frontmatter.Post(body or f"# {title}\n\nStart writing here...")
        post["title"] = title
        post["tags"] = tags or []
        post["created"] = datetime.now().isoformat()
        post["id"] = nid
        filepath.write_text(frontmatter.dumps(post))
        return {"id": nid, "filename": filename, "title": title, "tags": tags or []}

    def list_notes(self, tag=None, limit=20):
        notes = []
        for f in sorted(self.notes_dir.glob("*.md"), reverse=True):
            if f.name.startswith("."):
                continue
            post = frontmatter.loads(f.read_text())
            note = {"id": post.get("id", 0), "title": post.get("title", f.stem),
                    "tags": post.get("tags", []), "filename": f.name}
            if tag and tag not in note["tags"]:
                continue
            notes.append(note)
            if len(notes) >= limit:
                break
        return notes

    def get_all(self):
        return [f for f in self.notes_dir.glob("*.md") if not f.name.startswith(".")]
