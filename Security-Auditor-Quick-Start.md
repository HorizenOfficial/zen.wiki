This page provides information for security auditors who want to get started looking for bugs in Zcash but are faced with the task of figuring out which designs and code are most critical to review.

## General Description

The protocol began with [Zerocoin](http://zerocoin.org/) which evolved into [Zerocash](http://zerocash-project.org/). Zerocash is specified in an [56-page extended paper](http://zerocash-project.org/media/pdf/zerocash-extended-20140518.pdf). The Zcash protocol, which differs from Zerocash in important ways, is specified in the [Zcash Protocol Specification](https://github.com/zcash/zips/blob/master/protocol/protocol.pdf).

Zcash is a fork of [Bitcoin Core](https://github.com/bitcoin/bitcoin) which descends from Satoshi's original implementation of Bitcoin, and is the most popular full node client. We are forked off of a release tag, `v0.11.2`. Our development happens on the `zc.v0.11.2.latest` branch.

The code is C++ (compiled with C++11 support), networking, multi-threaded. Various BOOST library features are used throughout the code.

## Past and Currently-Open Security Issues

If you like to take inspiration from previously-discovered security issues, or look at our ever-growing list of "there might be a problem here" tickets, look at our SECURITY label:

https://github.com/zcash/zcash/labels/SECURITY

Also see libsnark's issue tracker:

https://github.com/scipr-lab/libsnark/issues

## List of Consensus Changes

Here's a (currently incomplete) list of the changes we've made to upstream Bitcoin's consensus rules:

- Implemented the Zcash protocol (requiring zero-knowledge proofs to enforce balance properties, extending the functionality of CTransaction, etc.).
- We've switched the Proof of Work to Equihash.
- We've collapsed all of the blockheight- and time-triggered soft forking rules to apply to all blocks.
- Changed the difficulty adjustment algorithm to DigiSheild V3.
- Mining slow start.
- Founder's reward.
- Added a reserved field to the block header.
- Network protocol magic numbers changed to separate it from the bitcoin network.
- Planned: Increase the block size to 2MB.
- Planned: Decrease the block interval to 2.5 minutes.

## List of Dependencies

All of our dependencies are specified by files in `depends/packages`. See those files to get a complete and current list of dependencies and their versions.

Some dependencies of special note to security auditors are:

- libsnark, which implements the zkSNARK zero-knowledge proving system.
- libsodium, which we use for BLAKE2, a random number generator, and elliptic-curve encryption for some parts of the Zcash protocol.
- openssl

### libsnark

Zcash only touches part of libsnark, as libsnark includes multiple implementations of the same things, and extra circuit gadgets that we don't use.

**(Note that libsnark itself has dependencies).**

**TODO: Get Sean to double-check this list.**

The parts we certainly DO use are the following:

- **TODO: Be more specific.**
- `src/gadgetlib1`.
- `src/common`.
- `src/algebra`.
- `zk_proof_systems/ppzksnark/r1cs_ppzksnark`
- `libsnark/gadgetlib1/gadgets/hashes/sha256`
- `gadgetlib1/gadgets/merkle_tree`

The parts we certainly DO NOT use are the following:

- **TODO: Add more.**
- `src/gadgetlib2`.
- `src/gadgetlib1/gadgets/{cpu_checkers, delegated_ra_memory, hashes/knapsack}`.