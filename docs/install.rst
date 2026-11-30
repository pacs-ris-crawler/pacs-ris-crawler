Installation guide
==================

Use this guide to plan a deployment with your PACS, RIS, and infrastructure
administrators. Start in a non-production environment with synthetic or
approved test data.

Requirements
------------

The crawler and web app require access to a Solr core with the project schema.
Redis is needed for queued work. The receiver and its workers are needed only
where image downloads or transfers are enabled.

Hardware
--------

Size Solr storage for the number of studies, series, and reports you need to
index. Reserve separate storage for downloaded images and plan for growth,
retention, and cleanup.

Software
--------

* Python 3.12 or newer and ``uv``.
* Apache Solr. The repository documents setup for Solr 7.7 and a separate
  Solr 10 standalone instance in the
  `Solr setup guide <https://github.com/pacs-ris-crawler/pacs-ris-crawler/blob/HEAD/installation/solr/README.md>`__.
* Redis and RQ for background jobs.
* DCMTK for DICOM queries from the crawler and DIMSE retrieval or transfer
  from the receiver.
* Gunicorn for serving the Flask apps. The repository contains
  `systemd units <https://github.com/pacs-ris-crawler/pacs-ris-crawler/tree/HEAD/installation/systemd>`__
  and `nginx examples <https://github.com/pacs-ris-crawler/pacs-ris-crawler/tree/HEAD/installation/nginx>`__;
  review paths, accounts, and queue settings before using them.

From the repository root, run ``uv sync --locked`` to install Python
dependencies. Review each service's ``default_config.py`` and place
site-specific overrides in that service's ``instance/config.cfg``. Keep
credentials and clinical system details out of source control.

Configure the crawler and web app to use the same Solr core. Start the apps
and the workers for the enabled features, then verify that a known test study
can be queried, indexed, and found in the web UI before enabling retrieval.

.. _interface-to-pacs:

Interface to PACS
-----------------

For DIMSE, arrange for the PACS administrator to register the application
entity (AE) and permit C-FIND queries. Enable C-MOVE and register a reachable
destination AE if retrieval or transfer uses DIMSE. Configure the calling AE
(``AE_TITLE``), PACS AE (``AE_CALLED``), and PACS address and port
(``PEER_ADDRESS``, ``PEER_PORT``). For incoming C-MOVE images, configure
``INCOMING_PORT`` on the receiver.

For DICOMweb retrieval, configure the receiver's QIDO-RS and WADO-RS endpoints
and authentication as required by your PACS.

Interface to RIS
----------------

Configure report lookup for your deployment so the crawler can match reports to
studies by accession number. For HTTP report lookup, configure the report
endpoint and any required authentication in the crawler's instance settings.
