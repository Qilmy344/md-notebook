# MD Notebook 📝

A CLI-powered Markdown notebook with full-text search, tags, and export.

## Features
- Create, edit, list notes from CLI
- YAML frontmatter for metadata (tags, dates)
- Full-text search across all notes
- Export to HTML or JSON
- Organize by tags

## Installation
```bash
pip install -r requirements.txt
```

## Usage
```bash
python -m notebook new "My Note" --tags "python,ideas"
python -m notebook list --tag python
python -m notebook search "API design"
python -m notebook export --format html --output ./export
```

## License
MIT
