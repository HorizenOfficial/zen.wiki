=======================
 ZECC+7S Weekly Status
=======================

**Date:** 2015-02-23

For previous status updates, see the [[weekly-status-archives]].

.. There are three top-level sections, business, engineering, and science.
.. They have the same substructure: high-level goals, accomplishments,
.. tasks, and friction.  They may be authored/presented by different people.


Business
========

High-Level Goals
----------------

.. Try to keep <= 3 goals for OTAAT-ness.

.. Whenever a new high-level goal appears or an old one is removed,
.. call out the diff in the meeting.

* Finalize operating agreement.
* Solicit angel investment funding.

Accomplishments
---------------

.. ideally these were tasks from last week; explicitly calling out when
.. they were not anticipated tasks is a useful practice.

Tasks
-----

.. anticipated tasks for the next week to make progress on the High-Level
.. Goals.

Friction
--------

.. mention any issues that impede business progress.


Engineering
===========

High-Level Goals
----------------

* Technical roadmap / feature scheduling.
* Build and setup continuous integration.
* Hire more engineers.

* **Removed:** Prepare for a public announcement. - Removed to focus on roadmap + pitch for now.

Accomplishments
---------------

Tasks
-----

* Finish ``0.10.0`` rebase.
* Finish and land the `automated system test branch`_, then rebase atop the ``0.10.0`` ZC branch.
* Timebox on Travis CI to see if we can have it run the automated system test.
* Consolidate all open "new feature" tickets in order to start committing, post-poning, or tabling feature ideas.
* Write a high-level roadmap.
* Help Zooko with the technical side of the pitch.

Friction
--------

- Nathan is part time on Ethereum consulting contract and Daira is part time on S4 operation and OpenITP project.
- LA finances are tight.


Science
=======

High-Level Goals
----------------

* Develop Multiparty Parameter Protocol - publication, review, real-world application design/consulting.
* Modify security proof to cover the "Fairy Gold Attack", see `zerocashd #98`_

Accomplishments
---------------

Tasks
-----

Friction
--------


.. link targets below:

.. _`automated system test branch`: https://github.com/Electric-Coin-Company/zerocashd/commits/75.automated-system-test.wip
.. _`zerocashd #98`: https://github.com/Electric-Coin-Company/zerocashd/issues/98
