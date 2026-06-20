import click
from pathlib import Path
from notebook.store import NoteStore
from notebook.search import SearchEngine
from notebook.export import export_notes
from rich.console import Console

console = Console()

@click.group()
@click.option("--dir", default="~/notes", help="Notes directory")
@click.pass_context
def cli(ctx, dir):
    """MD Notebook - Your personal knowledge base"""
    ctx.ensure_object(dict)
    ctx.obj["store"] = NoteStore(Path(dir).expanduser())

@cli.command()
@click.argument("title")
@click.option("-t", "--tags", default="", help="Comma-separated tags")
@click.option("-b", "--body", default="", help="Note body text")
@click.pass_context
def new(ctx, title, tags, body):
    """Create a new note"""
    store = ctx.obj["store"]
    tag_list = [t.strip() for t in tags.split(",") if t.strip()]
    note = store.create(title, body, tag_list)
    console.print(f"[green]\u2705 Created:[/] {note['filename']}")

@cli.command("list")
@click.option("-t", "--tag", default=None, help="Filter by tag")
@click.option("-l", "--limit", default=20, type=int)
@click.pass_context
def list_notes(ctx, tag, limit):
    """List notes"""
    store = ctx.obj["store"]
    notes = store.list_notes(tag=tag, limit=limit)
    for n in notes:
        tags = ", ".join(n.get("tags", []))
        console.print(f"  [{n['id']}] [bold]{n['title']}[/] ({tags})")

@cli.command()
@click.argument("query")
@click.pass_context
def search(ctx, query):
    """Full-text search notes"""
    store = ctx.obj["store"]
    engine = SearchEngine(store.notes_dir)
    results = engine.search(query)
    if not results:
        console.print("[yellow]No results found.[/]")
    for r in results:
        console.print(f"  \U0001f4c4 {r['title']} (score: {r['score']:.2f})")

@cli.command()
@click.option("--format", "fmt", type=click.Choice(["html", "json"]), default="html")
@click.option("--output", default="./export")
@click.pass_context
def export(ctx, fmt, output):
    """Export all notes"""
    store = ctx.obj["store"]
    count = export_notes(store, fmt, Path(output))
    console.print(f"[green]\U0001f4e6 Exported {count} notes to {output}/[/]")

if __name__ == "__main__":
    cli()
