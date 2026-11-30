Systems overview
================

PACS-RIS Crawler uses three Flask services: the crawler builds the search index,
the web app queries it, and the optional receiver handles image retrieval and
transfer.

Data collection
---------------

1. The crawler queries PACS for study and series metadata using DICOM C-FIND.
2. It joins imaging metadata with the corresponding RIS report by accession
   number.
3. It writes the merged records to Apache Solr. Studies are indexed as parent
   documents, with series indexed as nested child documents.

Indexing and prefetch tasks can be queued with Redis and RQ.

User interface
--------------

The web app queries Solr. Researchers can combine metadata filters with report
text search, review matching studies and series, and export results as a
spreadsheet. Download and transfer controls are shown only when those options
are enabled in the deployment.

Receiving images
----------------

The receiver queues image jobs separately from indexing. Depending on the
deployment, it can retrieve DICOM objects from PACS using C-MOVE (via DCMTK) or
DICOMweb. Users can also request transfers to configured DICOM destinations.

.. important::

   The Solr index, exports, and DICOM files can contain identifiable patient
   data. Restrict access to the services and their storage and follow your
   institution's approval and data-handling requirements.
