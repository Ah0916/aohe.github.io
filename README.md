# Ao He

This repository contains my personal website: [ao-he.github.io](https://ao-he.github.io/).

I am a Ph.D. student at the University of Florida. My research focuses on computer vision, cycling behavior, sensing, and the built environment. The site brings together my research, publications, education, teaching experience, and CV.

## Site structure

| File | Contents |
| --- | --- |
| `index.html` | Introduction and profile links |
| `research.html` | Research projects and papers organized by topic |
| `publications.html` | Publication list |
| `about.html` | Education, teaching experience, skills, and awards |
| `contact.html` | Contact information and academic profiles |
| `cv.pdf` | My CV |
| `assets/` | Portrait and icons |
| `theme.css` | Colors |
| `typography.css` | Type sizes and spacing |
| `styles.css`, `welcome.css`, `contact.css`, `experience.css` | Page layouts |
| `social-icons.css` | Profile buttons and icons |
| `research-topics.css`, `research-topics.js` | Research topic filters |
| `robots.txt`, `sitemap.xml` | Search indexing files |
| `editor/` | Local content editor |

## Local editing

The site uses static HTML, CSS, and JavaScript. Files can be edited directly, or through the included local editor. The editor requires Python 3 and has no additional Python dependencies.

From the website directory, run:

```sh
python3 editor/server.py
```

On macOS, `editor/Start.command` also launches the editor. On Windows, use `python` if `python3` is unavailable.

Open [localhost:8766/editor/](http://127.0.0.1:8766/editor/) and leave the terminal running while editing. If the port is in use, choose another one:

```sh
python3 editor/server.py --port 8767
```

The editor must run through this server; opening `editor/ui.html` directly will not work.

### Updating content

- Select a page in the sidebar, then click text or a link to edit it. Double-click paragraphs containing links to preserve their formatting.
- Select an entry to duplicate, remove, or reorder it. This works for publications, education, teaching experience, and skills.
- Update research entries with the topic codes `vision`, `ml`, `sensing`, `transport`, `forecasting`, `seismic`, or `sustainability`.
- Upload a PNG, JPG, or WebP portrait, then save the homepage. The circular crop is retained.
- Upload a new PDF to replace `cv.pdf`. This change is saved immediately, with a backup of the previous file.
- Edit page titles and descriptions in the inspector. More detailed metadata, including JSON-LD, can be changed in the HTML.
- Save each page separately. The editor keeps backups and checks for conflicting file changes before saving.

Backups are stored beside the website directory in `.ao-he.github.io-editor-backups`. Keep that folder local.

The editor disables page scripts in its preview. Open the local page separately to check research filters and other interactions. Publications appearing on both the Research and Publications pages need to be updated in both places. Navigation and footers are also maintained separately on each page. Layout changes are made in CSS.

## Publishing updates

The repository root should contain `index.html` alongside the other pages, stylesheets, and asset folders. When uploading a downloaded copy, upload the contents of the website folder, not the enclosing folder or ZIP archive.

Commit updates to `main`. The GitHub Pages configuration is:

- Source: Deploy from a branch
- Branch: `main`
- Folder: `/(root)`

Keep `.nojekyll` in the repository root. On macOS, Command+Shift+. shows hidden files in Finder.

Saving in the local editor does not publish changes. Upload the changed files to GitHub or commit and push them using Git. Include new assets when changing the portrait, and include `cv.pdf` when updating the CV. The editor runs locally and does not provide an online administration page.

If the site address changes, update the canonical URLs, Open Graph URLs, JSON-LD, `robots.txt`, and `sitemap.xml` together.

## Credits

Icons are from [Font Awesome](https://fontawesome.com/) and are included as local SVG files. Attribution is retained in the SVGs, with license details in `assets/icons/LICENSE.txt`.
