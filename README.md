# Anu Alli — Credential Record

Static site — no build step needed to host. Upload the contents of this folder
to any web server root (or subfolder); the entry point is `index.html`.
All links are relative, so it works at a domain root or under any path.

## Structure

- `index.html` — credential record page (12 credentials, filterable)
- `badges/<uuid>/` — Credly badge pages (replicates the credly.com `/badges/<uuid>` path)
- `account/accomplishments/...` — Coursera pages (replicates the coursera.org path)
- `en-us/users/...` — Microsoft Learn pages (replicates the learn.microsoft.com path)
- `certs/<slug>.html` — redirects from the earlier short paths to the canonical paths
- `assets/` — badge artwork, issuer logos, certificate reference images

## Rebuilding (optional)

- `python3 build.py` — regenerates `index.html` from the credential data
- `python3 build_details.py` — regenerates the 12 credential pages + redirects (imports `build.py`)
- `occupations.json` — occupation text used by the Credly pages

Requires only Python 3 (standard library).
