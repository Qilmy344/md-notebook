from notebook.store import NoteStore
from pathlib import Path

def test_create_note(tmp_path):
    store = NoteStore(tmp_path)
    note = store.create("Test Note", "Hello world", ["test"])
    assert note["title"] == "Test Note"
    assert note["id"] == 1

def test_list_notes(tmp_path):
    store = NoteStore(tmp_path)
    store.create("Note A", "", ["tag1"])
    store.create("Note B", "", ["tag2"])
    assert len(store.list_notes()) == 2
    assert len(store.list_notes(tag="tag1")) == 1

def test_search(tmp_path):
    from notebook.search import SearchEngine
    store = NoteStore(tmp_path)
    store.create("Python Tips", "Learn about list comprehensions and decorators")
    engine = SearchEngine(tmp_path)
    results = engine.search("python decorators")
    assert len(results) >= 1
    assert "Python Tips" in results[0]["title"]
