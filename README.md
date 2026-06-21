# Notion Workspace CLI

A Python integration for driving a Notion workspace programmatically from any terminal or CLI. Authenticated requests read from and write to a live Notion database, eliminating context-switching for developers and knowledge workers who prefer to stay in their terminal environment.

---

## What It Does

Connects to a Notion database via an internal API integration and exposes four commands for managing pages in that database directly from the terminal:

- List all entries in the connected database
- Add a new page with a name
- Update the status of an existing page
- Delete (archive) a page by name

---

## Technical Concepts

- **API authentication** via Notion integration token — loaded from environment, injected as a Bearer header on every request
- **Third-party data modeling** — navigating Notion's nested JSON structure to read and write page data
- **Programmatic read/write to an external system** — all data lives on Notion's servers; the CLI communicates exclusively via HTTP
- **Environment-based configuration** — secrets never hardcoded, managed via `python-dotenv`
- **Structured error handling** — catches and surfaces HTTP errors and network failures as readable messages rather than raw stack traces

---

## Stack

- **Python 3**
- **requests** — HTTP client for all Notion API calls
- **python-dotenv** — environment variable management

---

## Project Structure

```
notion-cli/
├── notion/
│   ├── __init__.py
│   ├── client.py       # Authenticated HTTP layer (post, patch, delete)
│   └── tasks.py        # Workspace operations (list, add, update, delete)
├── main.py             # CLI entry point and argument routing
├── setup.py            # Installs `notion` as a system command
├── requirements.txt
├── .env                # Local secrets — git-ignored
└── .env.example        # Documents required environment variables
```

Separation of concerns: 
- `client.py` handles how to talk to the API 
- `tasks.py` handles what to do with it
- `main.py` handles what the user typed

---

## Installation

**1. Clone the repo and set up a virtual environment**

```bash
git clone https://github.com/betancourt-ncs/notion-workspace-cli.git
cd notion-workspace-cli
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**2. Install the `notion` command**

```bash
pip install -e .
```

This registers `notion` as a system command within your virtual environment.

---

## Configuration

Create a `.env` file in the project root based on `.env.example`:

```
NOTION_TOKEN=your_integration_token_here
NOTION_DATABASE_ID=your_database_id_here
```

### Getting your credentials

**`NOTION_TOKEN`**
Go to [developers.notion.com](https://developers.notion.com) → My integrations → Create a new internal integration. Copy the token.

**`NOTION_DATABASE_ID`**
Open your Notion database in the browser. The ID is the 32-character string in the URL between the last `/` and the `?`:
```
https://notion.so/myworkspace/38273314ff43802e8d76f21bda5c54db?v=...
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

**Connect the integration to your database**
Open your database in Notion → `...` menu → Connections → add your integration by name. Without this step, all API calls will return a 404.

---

## Usage

```bash
notion list
notion add "Review pull request"
notion update "Review pull request" "In progress"
notion delete "Review pull request"
```

### Commands

| Command | Description |
|---|---|
| `notion list` | List all pages in the connected database |
| `notion add "Page name"` | Create a new page |
| `notion update "Page name" "Status"` | Update the status of a page |
| `notion delete "Page name"` | Archive a page |

### Valid status values for `update`

```
Not started
In progress
Done
```

Status matching is case-insensitive — `in progress`, `IN PROGRESS`, and `In Progress` all work.
