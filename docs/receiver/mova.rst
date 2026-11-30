Receiver source map
===================

The receiver replaces the package formerly documented as ``mova``.

Download and transfer jobs
--------------------------

``app.py`` exposes the download and transfer routes. ``job.py`` queues work
through RQ and constructs DCMTK commands for DIMSE operations.

DICOMweb
--------

``dicomweb.py`` handles DICOMweb query and retrieval. See
``default_config.py`` for receiver settings and :ref:`interface-to-pacs` for
deployment context.

`Browse the receiver package <https://github.com/pacs-ris-crawler/pacs-ris-crawler/tree/HEAD/receiver/receiver>`__
