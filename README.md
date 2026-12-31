# banikaz.online

Personal portfolio, CV, and technical writing site built with Jekyll and hosted on GitHub Pages. Styled in a light-first **Indie Plaintext** layout with zero external CSS/font frameworks.

## Structure

```text
_data/
  site.yml        # Title, title-alt, domain, default theme, nav, footer, home section order
  profile.yml     # Bio, contact info, socials, GitHub activity settings, schedule, contact form
  experience.yml  # Work history (inline stack arrays)
  education.yml   # Degrees & achievements
  projects.yml    # Portfolio projects (inline stack arrays)
  techstack.yml   # CV skills & hobbies
_posts/           # Markdown blog posts
_layouts/         # v2.html (home/pages), v2-post.html (articles), v2-default.html
_includes/        # site-footer.html, image-lightbox.html
res/              # style.css, script.js, icon.svg, me.jpg
404.html          # Custom 404 page
new-post.ps1      # Post generator (Windows)
new-post.sh       # Post generator (macOS / Linux)
```

## Editing Content

Everything on the site is driven by `_data/*.yml`:

- **Titles, nav, footer, or home section order**: `_data/site.yml`
- **Bio, email/phone, socials, GitHub username, schedule**: `_data/profile.yml`
- **Experience / Education / Projects / Skills**: `_data/experience.yml`, `_data/education.yml`, `_data/projects.yml`, `_data/techstack.yml`

## Writing a New Blog Post

New posts only need a `title` in frontmatter — layout (`v2-post`), date (from filename), and default `og:image` are applied automatically by `_config.yml`.

**Windows (PowerShell):**
```powershell
.\new-post.ps1 "My Post Title"
.\new-post.ps1 "My Post Title" -Category Tech
```

**macOS / Linux:**
```bash
./new-post.sh "My Post Title"
./new-post.sh "My Post Title" --category Tech
```

Both scripts generate `_posts/YYYY-MM-DD-my-post-title.md` and open it in your default text editor (`$VISUAL`, `$EDITOR`, or OS default). Pass `-NoOpen` / `--no-open` to skip opening.

Mermaid diagrams (` ```mermaid `) are supported automatically and only load `mermaid.min.js` on posts that use them.

## Local Preview

```bash
bundle install
bundle exec jekyll serve
```

Open `http://127.0.0.1:4000/`.
