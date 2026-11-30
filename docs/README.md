# Build the documentation

Run these commands from the repository root. The docs build does not need
application dependencies or access to PACS, RIS, Solr, or Redis.

```sh
uv run --no-project --python 3.12 --with-requirements docs/requirements.txt sphinx-build -W -b html docs docs/_build/html
uv run --no-project --python 3.12 python -m http.server --bind 127.0.0.1 --directory docs/_build/html 8000
```

Open <http://127.0.0.1:8000/> to preview the site.

## Publish the site

The public site is served from the separate
[`pacs-ris-crawler.github.io` repository](https://github.com/pacs-ris-crawler/pacs-ris-crawler.github.io).
After reviewing a clean build, copy the contents of `docs/_build/html/` to
the Pages publishing source in that repository, including the hidden
`.nojekyll` file. Review the diff before committing and pushing the Pages
update. The build does not publish automatically.

The article metadata on the homepage and **Publication** page should match
the preferred citation in the repository's `CITATION.cff`.
