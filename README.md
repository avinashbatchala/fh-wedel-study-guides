# FH Wedel Study Guides

Exam prep, chapter guides and question banks for the WS 2026 semester at
FH Wedel. The published site is:

**https://avinashbatchala.github.io/fh-wedel-study-guides/**

The repository is deliberately small: it contains only the Markdown guides,
the images those guides embed, and the MkDocs configuration needed to publish
them. Lecture slides, exercise PDFs, lab projects and other source material are
not included.

## Courses

| Course | Exam | Start here |
| --- | --- | --- |
| Artificial Intelligence | 09 Feb 2026, 16:00 | [Exam Prep](docs/artificial-intelligence/exam-prep.md) |
| Medical Engineering | 04 Feb 2026, 16:00 | [Exam Prep](docs/medical-engineering/exam-prep.md) |
| Distributed Systems | 12 Feb 2026, 13:00 | [Exam Prep](docs/distributed-systems/exam-prep.md) |

## Local preview

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve
```

Then open <http://127.0.0.1:8000>. To check the exact production build:

```bash
mkdocs build --strict
```

## Repository layout

```
docs/                       generated site content (committed)
  index.md                  landing page
  exam-schedule.md          the three published exam slots
  about.md                  scope, accuracy and reuse
  artificial-intelligence/  one folder per course
  medical-engineering/
  distributed-systems/
  assets/                   only the images the notes embed
mkdocs.yml                  site and navigation configuration
requirements.txt            pinned build dependencies
tools/build_site.py         converter from the private Obsidian vault
.github/workflows/          GitHub Pages deployment
```

## How the guides are built

The notes are written in Obsidian and live in a separate, private vault. The
converter copies only the notes reachable from each course's `Exam Prep.md`,
then rewrites Obsidian syntax for MkDocs Material:

- `[[Note]]`, `[[Note|label]]` and `[[Note#Heading]]` become relative links;
- `[[Note#^block]]` becomes an explicit HTML anchor, so question-bank links
  still land on the right question;
- `![[image.png]]` becomes a Markdown image, and only referenced images are
  copied;
- callouts (`> [!info]`) become Material admonitions;
- `$$...$$` blocks are separated so display math renders correctly.

The generated `docs/` and `mkdocs.yml` are committed so the site can be built
from this repository alone. To regenerate them from the vault:

```bash
python3 tools/build_site.py --source ../WS26
mkdocs build --strict
```

## Adding a course

1. Finish the course notes in the vault, starting from `Exam Prep.md`.
2. Add the course to `COURSES` in `tools/build_site.py`.
3. Regenerate and review the site.
4. Commit `docs/`, `mkdocs.yml` and the script change.

## Content notes

These are student-made guides, not official FH Wedel material. Answers that are
derived rather than taken from an official solution are marked as derived in
the notes. Always check anything exam-critical against the official course
material. See [About](docs/about.md) for the accuracy caveats per course.

## License

The study-guide content is shared under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Exam
questions and quoted slide material remain the property of their respective
owners. The build scripts in `tools/` are MIT-licensed.
