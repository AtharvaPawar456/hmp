---
name: public-this-project
description: Make a reviewed project publicly accessible on the HMP site. Use when the user says "public this project", "publish this project" or "make this project public" and gives one or more project links (local, live or hidden URL).
---

# Publish a reviewed project

The argument is one or more project links, for example
`http://127.0.0.1:5500/hidden/productinfo/hardware/2-anti-theft-flooring-system/`.
The user has already reviewed the project, so publish without asking again.

## 1. Read the link

Take `<category>` and `<id>` from the path `.../productinfo/<category>/<id>-<slug>/`
(with or without `hidden/`, any host). Categories: software, hardware, electrical, science,
craft, simulation.

Stop and ask for a project page link if the path has no `<id>-<slug>` (it is a list or
section page), or if there is no folder
`templates/hidden/productinfo/<category>/<id>-*/` and no line for it in `published`
(the project does not exist, or is hidden from the whole site).

If it is already in `published`, say so and give its public link. Do not add it twice.

## 2. Add it to `data/catalog.yaml`

Add one line per project under `published`. The first one replaces `published: []`:

```yaml
published:
  - {category: hardware, id: 2}
```

Change nothing else in the file.

## 3. Rebuild

From the repo root:

```bash
PYTHONIOENCODING=utf-8 python ../hmp-tools/build_site.py --src ../mydjtest --out .
```

The two `thumbnail failed` lines for `placehold.co` shop covers are expected. If the build
fails because a file is in use (a running preview server), run it once more. A build that
stops partway leaves the site incomplete, so do not finish until one succeeds.

## 4. Check

For each published project, with `<dir>` = `<category>/<id>-<slug>`:

- `templates/productinfo/<dir>/index.html` is the full page: no `http-equiv="refresh"`
  and no `noindex`.
- `templates/hidden/productinfo/<dir>/` no longer exists.
- `sitemap.xml` contains `/productinfo/<dir>/`.
- `templates/productlist/index.html` no longer says "Coming soon".
- `grep -rl 'href="[./]*hidden/' index.html templates --exclude-dir=hidden` finds nothing.

## 5. Report

Give the public link (`http://127.0.0.1:5500/productinfo/<dir>/`) and the published count
from the build output. Do not commit or push unless the user asks. The live site changes
only after a push.
