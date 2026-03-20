# Knowledge Graph Personal Planner

A personal productivity app built with Django that combines note-taking, scheduling, and an interactive knowledge graph to visualize connections between your notes.

## Features

- **Notes** — Create, edit, and delete notes with rich text content
- **Knowledge Graph** — Visualize connections between notes as an interactive graph
- **Note Linking** — Link related notes together to build your knowledge network
- **Schedule** — Manage upcoming and past events with date and time tracking
- **User Authentication** — Secure login, registration, and per-user data isolation

## Tech Stack

- Python 3 / Django 5
- SQLite
- Vanilla JS (knowledge graph visualization)

## Getting Started

### Prerequisites

- Python 3.10+

### Installation

```bash
git clone https://github.com/Abdelrhman-Rayis/knowledge-graph-personal-planner.git
cd knowledge-graph-personal-planner

python3 -m venv venv
source venv/bin/activate

pip install django

python3 manage.py migrate
python3 manage.py createsuperuser  # optional, for admin access
python3 manage.py runserver
```

Then open [http://127.0.0.1:8000](http://127.0.0.1:8000) and register an account.

## Usage

| URL | Description |
|-----|-------------|
| `/` | Notes list |
| `/new/` | Create a note |
| `/graph/` | Knowledge graph view |
| `/schedule/` | Schedule / events |
| `/accounts/login/` | Sign in |
| `/register/` | Create account |
