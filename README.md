# GitHub Repository Analyzer

A Python automation tool that searches GitHub repositories by topic and generates a formatted Excel report.

## Features

- Search repositories by topic and location
- Generate formatted Excel report with 3 sheets:
  - **Summary** — search overview and statistics
  - **Repositories** — detailed list sorted by stars
  - **Languages** — language breakdown

## Requirements

- Python 3.8+
- Dependencies listed in `requirements.txt`

## Installation

1. Clone the repository:
```bash
   git clone https://github.com/Ahmed-Sewilam86/github-analyzer.git
   cd github-analyzer
```

2. Create and activate virtual environment:
```bash
   python -m venv venv
   venv\Scripts\activate
```

3. Install dependencies:
```bash
   pip install -r requirements.txt
```

4. Configure settings:
```bash
   cp config.example.py config.py
```

5. Edit `config.py` and set your search preferences:
```python
   SEARCH_QUERY = "python automation"
   SEARCH_LOCATION = "worldwide"
   MAX_RESULTS = 10
```

## Usage
```bash
python main.py
```

## Output

The tool generates `github_report.xlsx` with the following sheets:

| Sheet | Description |
|-------|-------------|
| Summary | Search query, location, total results |
| Repositories | Name, owner, stars, forks, language, URL |
| Languages | Language usage breakdown |

## License

MIT License