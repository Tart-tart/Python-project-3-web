# Half-Baked Tartart Lab

A Django personal blog for the Project 3 assignment, with a vintage tea-party page design as a Part 4 extension.

This is a personal site with one editor. Only the site owner (superuser) can publish or edit posts and add/edit/delete projects. Other registered users can read and leave Guestbook messages (deleting only their own). Guests can read all public pages.

## Features

- `BlogPost(title, text, date_added, owner)`, ordered by newest first, shown on a public Notes page with the author introduction.
- New post form and edit post form expose only `title` and `text`; `owner` is set automatically; editing updates the same record.
- Server-side permission checks on all write views: login required, then `request.user.is_superuser` checked. Non-owners get a message and are redirected back; edit buttons are shown only to the superuser.
- Projects wall: everyone can view; only the superuser can add, edit or delete a project (with optional cover image and link).
- Guestbook: everyone can read; logged-in users can post and delete their own notes; the superuser can delete any note.
- Part 4 design: landing page with a clickable egg tart, a four-slice menu (Notes & Posts, Projects, Guestbook, Still baking), striped tablecloth background, paper cards, and a fixed teapot link back to home.

## Project structure

```text
project3_github/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── Blog/                    # project settings and root urls
├── blogs/                   # main app: models, forms, views, urls, admin
│   ├── migrations/
│   └── static/blogs/        # style.css and illustrations (plate, tart, teapot)
└── templates/               # base, landing, tart, notes, forms, projects, guestbook, login
```

## Run locally

Requires Python 3.12+.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ and http://127.0.0.1:8000/admin/.

The database is not committed. On first run, create the site owner and test accounts:

```bash
python manage.py createsuperuser
```

Then in the admin site add `mina` and `kai` as ordinary users, and create a couple of initial posts as the superuser. Log in as each account to test:
- guest: can read, redirected to login on write actions;
- `mina`: can read and post guestbook notes, but cannot publish/edit posts or manage projects;
- superuser: can do everything.

## Notes

- `DEBUG = True` and the included `SECRET_KEY` are development settings for the course demo only.
- Uploaded project covers are saved under `media/projects/`; that folder is created automatically on upload and is not committed.