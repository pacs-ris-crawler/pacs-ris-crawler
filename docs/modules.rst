Developer guide
===============

PACS-RIS Crawler is split into three Flask applications. Use the source maps
below to find where to make a change. Shared helpers live in ``common/``;
deployment examples live in ``installation/``.

.. toctree::
   :maxdepth: 2

   crawler/modules
   web/modules
   receiver/modules

Running tests
-------------

From the repository root:

.. code-block:: console

   uv sync --locked
   (cd crawler && uv run python -m pytest)
   (cd web && uv run python -m pytest)

Mock PACS, RIS, and Solr connections in tests. Do not use real reports or
patient data in fixtures. See the
`documentation build instructions <https://github.com/pacs-ris-crawler/pacs-ris-crawler/tree/HEAD/docs#build-the-documentation>`__
to work on this site.
