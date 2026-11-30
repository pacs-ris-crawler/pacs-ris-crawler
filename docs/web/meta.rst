Web app source map
==================

The web app replaces the package formerly documented as ``meta``.

Search and filters
------------------

``query.py`` builds the Solr request from the form's search terms and filters,
and ``solr.py`` builds the endpoint URLs.

Routes and exports
------------------

``app.py`` loads configuration and defines template filters. ``views.py``
handles search and export requests and sends download or transfer requests to
the receiver when those features are configured.

`Browse the web package <https://github.com/pacs-ris-crawler/pacs-ris-crawler/tree/HEAD/web/web>`__
