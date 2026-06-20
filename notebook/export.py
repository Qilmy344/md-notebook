import json
import frontmatter
from pathlib import Path

def export_notes(store, fmt: str, output_dir: Path) -> int:
    output_dir.mkdir(parents=True, exist_ok=True)
    notes = store.get_all()
    if fmt == "json":
        data = []
        for f in notes:
            post = frontmatter.loads(f.read_text())
            data.append({"title": post.get("title"), "body": post.content,
                         "tags": post.get("tags", []), "created": post.get("created")})
        (output_dir / "notes.json").write_text(json.dumps(data, indent=2))
        return len(data)
    exported = 0
    for f in notes:
        post = frontmatter.loads(f.read_text())
        html = f"<html><body><h1>{post.get('title')}</h1><p>{post.content}</p></body></html>"
        (output_dir / f"{f.stem}.html").write_text(html)
        exported += 1
    return exported
