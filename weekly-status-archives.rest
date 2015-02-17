================================
 ZECC+7S Weekly Status Archives
================================

These are chronological weekly archives.  For the current status update, see the [[weekly status]].


2014-12-08 ZECC+7S Engineering Update
=====================================

Current High-Level Goals
------------------------

* Create a Roadmap.
* Create a Desired Feature list.

  - Begin distinguishing between features necessary for Minimum Viable
    Product, and definite-future, maybe-future, never, etc...

* Prepare for a public announcement.
* Hire more engineers.

Past Week / Next Week
---------------------

Hurdles
~~~~~~~

* I (Nathan) am running into build problems with `zerocashd`, which I described in `zerocash issue #10`_.

.. _`zerocash issue #10`: https://github.com/Electric-Coin-Company/zerocashd/issues/10#

Accomplishments
~~~~~~~~~~~~~~~

* Created a `zerocashd Public Announcement milestone`_ to distinguish which tickets are prerequisite.
* Got the latest/greatest `libzerocash` branch (now ``master``), built `libzerocash` and dependencies, ran automated tests.  (Thanks to Madars, Ian, and Christina!)
* Started a `proposed glossary`_.  No developer consensus yet.
* Read over the hackfest notes and read the 2014 Zerocash Oakland paper. (Nathan)
* Zooko introduced Nathan to our lawyers (Eric Benisek and Marco Santori).
* Added build instructions for Debian in `libzerocash #11`_ and testing instructions in `libzerocash #12`_.

.. _`zerocashd Public Announcement milestone`: https://github.com/Electric-Coin-Company/zerocashd/milestones/Public%20Announcement

.. _`proposed glossary`: https://github.com/Electric-Coin-Company/zerocashd/blob/nathan-glossary/doc/glossary.md

.. _`libzerocash #11`: https://github.com/Electric-Coin-Company/libzerocash/pull/11

.. _`libzerocash #12`: https://github.com/Electric-Coin-Company/libzerocash/pull/12

Tasks This Week
~~~~~~~~~~~~~~~

* Build `zerocashd` against `libzerocash`; test interactively.
* Find/build/run automated tests in `zerocashd`.
* Deploy a test network.

  - This will be an "experimental / dev" network, not a QA staging network.

* Write a `libzerocash` unit test to expose the colliding sn security issue (and to learn that test framework).

  - It should fail, indicating the security issue exists and should hopfully only pass when the security issue is remediated.

* Learn enough about `zerocashd` automated tests and upstream `bitcoin-core` and automated tests to decide between:

  - Adding thorough test coverage to the existing revision prior to rebasing atop `bitcoin-core`, or:
  - Rebase atop `bitcoin-core` prior to adding more thorough test coverage, or:
  - Not rebase atop `bitcoin-core` and use a different maintenance design.

2014-12-15 ZECC+7S Engineering Update
=====================================

Current High-Level Goals
------------------------

* Create a Roadmap.
* Create a Desired Feature list.

  - Begin distinguishing between features necessary for Minimum Viable
    Product, and definite-future, maybe-future, never, etc...

* Prepare for a public announcement.
* Hire more engineers.

Past Week / Next Week
---------------------

Hurdles
~~~~~~~

* We have high schedule contention:

  - Nathan's moving to a new house and holiday travel starts this week.
  - Daira has been part time on other Least Authority engineering projects.
  - Zooko has had little time for ZECC engineering, being focused on legal/financial/executive stuff.

Accomplishments
~~~~~~~~~~~~~~~

* Daira & Nathan paired to get past the compilation hurdle related to ``C++11``, see `zerocashd #10`_.

  - We took inspiration for an upstream patch which was rejected, so this indicates some fork-maintenance risk if upstream continues to accept non-``C++11``-compliant patches which we must rewrite.
  - We need to adopt a consistent plan for dealing with this cost, see the relevant `zerocashd #10 comment by Nathan`.

.. _`zerocashd #10`: https://github.com/Electric-Coin-Company/zerocashd/issues/10

Tasks This Week
~~~~~~~~~~~~~~~

* Create a milestone for continuous integration, start sorting tickets into it.
* Build `zerocashd` against `libzerocash`; test interactively.

2015-01-05 ZECC+7S Engineering Update
=====================================

Current High-Level Goals
------------------------

* Create a Roadmap.
* Create a Desired Feature list.

  - Begin distinguishing between features necessary for Minimum Viable
    Product, and definite-future, maybe-future, never, etc...

* Prepare for a public announcement.
* Hire more engineers.

Past Two Weeks / Next Week
--------------------------

Friction
~~~~~~~~

Standard holiday schedule contention, along with:

- Nathan had surgery last week and will be dopey for another week (and is in a new incomplete house).
- Daira's engaged in other LeastAuthority engineering tasks.
- Zooko's focused on legal / negotiations.

Accomplishments
~~~~~~~~~~~~~~~

* We've decided to combine all eventually-public issues into a single issue tracker for `zerocashd`_.
* We'd like to combine the `libzerocash`_ source into the `zerocashd`_ repository, unless there are snags we're unaware of or serious objections.  See `zerocashd #33`_.

Tasks This Week
~~~~~~~~~~~~~~~

* Create a milestone for continuous integration, start sorting tickets into it.
* Build `zerocashd` against `libzerocash`; test interactively.

.. _`libzerocash`: https://github.com/Electric-Coin-Company/libzerocash/issues/
.. _`zerocashd`: https://github.com/Electric-Coin-Company/zerocashd/issues/
.. _`zerocashd #33`: https://github.com/Electric-Coin-Company/zerocashd/issues/33

2015-01-12 ZECC+7S Engineering Update
=====================================

Current High-Level Goals
------------------------

* Build and setup continuous integration.
* Create a Roadmap.
* Prepare for a public announcement.
* Hire more engineers.

Past Week / Next Week
--------------------------

Friction
~~~~~~~~

- Nathan is still dopey, should resolve this week.

Accomplishments
~~~~~~~~~~~~~~~

* Combined all eventually-public issues into a single issue tracker for `zerocashd`_.
* While working to build and link ``zerocashd`` we've opened several tickets:

  - `zerocashd #56`_ is the current linking blocker. We try to build `zerocashd`_ with ``-std=c++11`` and `boost` is distributed as a library compiled without that flag, which breaks linking only for certain constructs and certain versions of boost.
  - `zerocashd #57`_ and `zerocashd #58`_ are tickets about making the build system work "out of the box".
  - `zerocashd #59`_ is an assertion warning in a fully linked executable Daira built (against boost 1.57.0).

Tasks This Week
~~~~~~~~~~~~~~~

* Set up another < 7S engineering brainstorm meeting.
* Build `zerocashd` against `libzerocash`; test interactively.
* Create a milestone for continuous integration, start sorting tickets into it.

.. _`zerocashd #56`: https://github.com/Electric-Coin-Company/zerocashd/issues/56
.. _`zerocashd #57`: https://github.com/Electric-Coin-Company/zerocashd/issues/57
.. _`zerocashd #58`: https://github.com/Electric-Coin-Company/zerocashd/issues/58
.. _`zerocashd #59`: https://github.com/Electric-Coin-Company/zerocashd/issues/59

2015-01-19 ZECC+7S Engineering Update
=====================================

Current High-Level Goals
------------------------

* Build and setup continuous integration.
* Create a Roadmap.
* Prepare for a public announcement.
* Hire more engineers.

Past Week / Next Week
---------------------

Friction
~~~~~~~~

- Nathan's follow up procedure went well last week, and now he's back in business.

Accomplishments
~~~~~~~~~~~~~~~

* Both Daira and Nathan can build a binary that hits the same assertion error, thus closing `zerocashd #56`_.  The error is tracked in `zerocashd #59`_.  Automating the build/linking process is tracked in `zerocashd #57`_.
* Nathan has `a branch`_ which incorporates `libzerocash`_ source into `zerocashd`_ as per `zerocashd #33`_.  It's close but not quite there, and it's quite a house of cards.
* Daira rebased the current source on top of bitcoind 0.9.4 (in the `zerocashd branch`_).
* Daira proposed to use ``#ifdef`` blocks in order to more clearly see what code has been changed for Zerocash, and prepared a branch that does that: `zerocashd #24`_

Tasks This Week
~~~~~~~~~~~~~~~

* There's a < 7S meeting for those interested in C++11 and/or build issues.
* Create a milestone for continuous integration, start sorting tickets into it.

.. _`zerocashd #24`: https://github.com/Electric-Coin-Company/zerocashd/issues/24
.. _`a branch`: https://github.com/Electric-Coin-Company/zerocashd/tree/33.incorporate-libzerocash.wip.2
.. _`zerocashd branch`: https://github.com/Electric-Coin-Company/zerocashd/tree/zerocashd

2015-01-26 ZECC+7S Engineering Update
=====================================

Current High-Level Goals
------------------------

* Build and setup continuous integration.
* Create a Roadmap.
* Prepare for a public announcement.
* Hire more engineers.

Past Week / Next Week
---------------------

Friction
~~~~~~~~

- Nathan is part time on Ethereum consulting contract and Daira is part time on S4 operation and OpenITP project.

Accomplishments
~~~~~~~~~~~~~~~

* Nathan, Daira, and Ian stepped through the setup of a testnet and executing a pour transaction.  (Generated some bug tickets such as `zerocashd #70`_.) This was done on the existing ``get_being_strange`` branch.
* Daira rebased onto Bitcoin 0.9.4 (``zerocashd`` branch), then onto a branch which minimizes the delta (``zerocashd-with-ifdefs``).
* Nathan spent more effort on removing ``-std=c++11``.  (At this point Nathan's convinced this is busy work for now, even if it causes pain in the future.)  Tasks included:

  - Nathan spent some time exploring what it would take to remove ``-std=c++11`` from ``zerocashd`` build by modifying ``libzerocash`` and ``libsnark`` headers to fix compilation errors.  (These kind of changes to these code bases should be highly scrutinized.)
  - Nathan started to examine diffs between the old ``libzerocash`` Ian was using and the modern version and the modern ``libsnark``.
  - Nathan examined some of the local changes Ian used in Makefiles to get compilation working.

Tasks This Week
~~~~~~~~~~~~~~~

* Table compilation without ``-std=c++11`` for now. If it becomes a pain later, we will deal with it then.
* Incorporate the "build out of a box" feature atop the new rebased `zerocashd branch`_.
* Improve the "mint and pour" integration test, e.g.:

  - Ensure both Nathan and Daira can build and run the test by hand.
  - Work in a timebox to see if we can automatically parse out the coin commitment hashes for use as pour inputs.


2015-02-02 ZECC+7S Engineering Update
=====================================

Current High-Level Goals
------------------------

* Build and setup continuous integration.
* Create a Roadmap.
* Prepare for a public announcement.
* Hire more engineers.

Past Week / Next Week
---------------------

Friction
~~~~~~~~

- Nathan is part time on Ethereum consulting contract and Daira is part time on S4 operation and OpenITP project.
- LA finances are tight.

Accomplishments
~~~~~~~~~~~~~~~

* While reproducing the manual Mint and Pour procedure, ran into `zerocashd #79`_: ``assertion failure at `pour`_ppzksnark/hashes/`hash`_io.tcc:25 when processing a (real) Pour transaction``
* Began an `automated system test branch`_ which is close to running the above procedure hands-off.

Tasks This Week
~~~~~~~~~~~~~~~

* Investigate `zerocashd #79`_ enough to determine if it's user-error or a bug; may need help from Ian or Madars or someone else?
* Complete the `automated system test branch`_.
* Spend a couple of hours looking into Travis-CI to see if we can hook in the `automated system test branch`_.

.. _`automated system test branch`: https://github.com/Electric-Coin-Company/zerocashd/commits/75.automated-system-test.wip
.. _`zerocashd #79`: https://github.com/Electric-Coin-Company/zerocashd/issues/79

2015-02-09 ZECC+7S Engineering Update
=====================================

Current High-Level Goals
------------------------

* Build and setup continuous integration.
* Create a Roadmap.
* Prepare for a public announcement.
* Hire more engineers.

Past Week / Next Week
---------------------

Friction
~~~~~~~~

- Nathan is part time on Ethereum consulting contract and Daira is part time on S4 operation and OpenITP project.
- LA finances are tight.

Accomplishments
~~~~~~~~~~~~~~~

* Daira and Nathan independently worked around `zerocashd #79`_ (Ian's hypothesis was correct) so we can now repeatably Mint and Pour on a test network.
* The `automated system test branch`_ (see `zerocashd #75`_) now automates the entire process of launching a testnet, mining, Minting, and Pouring. There's still an hour or so of cleanup before it's ready for a PR.
* We've rebased the zerocash changes atop upstream's ``v0.9.4``. We're now ready to start adding test code on top of that.

Tasks This Week
~~~~~~~~~~~~~~~

* Finish and land the `automated system test branch`_.
* Timebox on Travis CI to see if we can have it run the automated system test.
* Code review of the rebase.
* Review all open tickets and milestones.
* Write a high-level roadmap.
* Help Zooko with the technical side of the pitch.

.. _`zerocashd #75`: https://github.com/Electric-Coin-Company/zerocashd/issues/75

2015-02-16 ZECC+7S Engineering Update
=====================================

Current High-Level Goals
------------------------

* Build and setup continuous integration.
* Create a Roadmap.
* Prepare for a public announcement.
* Hire more engineers.

Past Week / Next Week
---------------------

Friction
~~~~~~~~

- Nathan is part time on Ethereum consulting contract and Daira is part time on S4 operation and OpenITP project.
- LA finances are tight.

Accomplishments
~~~~~~~~~~~~~~~

* Completed ~80% (by file) of a code review of the `0.9.4 rebase`_.
* Completed part of a rebase (~1/3 of the commits) onto the ``0.10.0rc4`` branch.

Tasks This Week
~~~~~~~~~~~~~~~

* Finish ``0.10.0`` rebase.
* Finish and land the `automated system test branch`_, then rebase atop the ``0.10.0`` ZC branch.
* Timebox on Travis CI to see if we can have it run the automated system test.
* Consolidate all open "new feature" tickets in order to start committing, post-poning, or tabling feature ideas.
* Write a high-level roadmap.
* Help Zooko with the technical side of the pitch.

.. _`0.9.4 rebase`: https://github.com/Electric-Coin-Company/zerocashd/tree/get_being_strange-0.9.4-1
.. _`zerocashd #70`: https://github.com/Electric-Coin-Company/zerocashd/issues/70
