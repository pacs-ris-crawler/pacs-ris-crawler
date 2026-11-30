Crawler source map
==================

Querying PACS
-------------

``command.py`` builds DCMTK C-FIND commands, ``dicom.py`` parses results, and
``query.py`` looks up studies and series. Accession-based indexing and prefetch
start in ``accession.py`` and ``ris_pacs_merge_upload.py``.

Building the index
------------------

``convert.py`` groups PACS metadata into study documents with nested series and
merges in RIS reports. ``writer.py`` writes intermediate query results.

`Browse the crawler package <https://github.com/pacs-ris-crawler/pacs-ris-crawler/tree/HEAD/crawler/crawler>`__
