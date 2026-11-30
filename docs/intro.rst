Introduction
============

PACS-RIS Crawler is an open-source tool for finding radiology research cohorts.
It joins imaging study and series metadata from a picture archiving and
communication system (PACS) with report text from a radiology information
system (RIS).

Why is this tool necessary?
---------------------------

Clinical imaging systems are usually organized around one patient or exam at
a time. For research, you often need to find many studies that meet the same
criteria. Instead of opening each exam individually, you can filter by imaging
metadata and search report text in the same query. For example, you could
look for wrist radiographs with reports that mention a fracture, then review the
matching studies for eligibility.

How does it work
----------------

The **crawler** queries PACS and joins study metadata with RIS reports in a
Solr index. The **web app** lets users search that index and export results.
When configured, the **receiver** retrieves images or transfers them to an
approved DICOM destination. See the :doc:`systems overview <overview>` for the
full workflow.

How to cite
-----------

If you use PACScrawler in your research, see :doc:`publication` for the article,
DOI, and BibTeX citation.
