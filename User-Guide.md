NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET | NOT VALID YET

# Zcash 1.0 "Sprout" Guide

Welcome! This guide is intended to get you running on the official Zcash network. Zcash currently has some limitations: it only officially supports Linux, requires 64-bit, and in some situations requires heavy memory and CPU consumption to create transactions.

Please let us know if you run into snags. We plan to make it less memory/CPU intensive and support more architectures and operating systems in the future.

## Upgrading?

If you were playing with our alpha/beta/rc testnets, ensure that your `~/.zcash/zcash.conf` does not contain `testnet=1`. If you're on a Debian-based distribution, you can follow the [Debian instructions](https://github.com/zcash/zcash/wiki/Debian-binary-packages) to install zcash on your system. Otherwise, you can update your local snapshot of our code:

```
git checkout v1.0.0
./zcutil/fetch-params.sh
./zcutil/build.sh -j$(nproc)
```

Also make sure that your ``~/.zcash`` directory contains only ``zcash.conf`` to start with.

## A quick note about terminology

Zcash supports two different kinds of addresses, a _z-addr_ (which begins with a **z**) is an address that uses zero-knowledge proofs and other cryptography to protect user privacy. There are also _t-addrs_ (which begin with a **t**) that are similar to Bitcoin's addresses.

## Requirements

Currently, you will need:

* Linux (easiest with a Debian-based distribution)
* 64-bit
* 4GB of free memory

The interfaces are a commandline client (`zcash-cli`) and a Remote Procedure Call (RPC) interface, which is documented here:

https://github.com/zcash/zcash/blob/v1.0.0/doc/payment-api.md

## Security

Before installing, upgrading, or running zcash, ensure you have checked
for any security issues. Please See *Security Resources* below.

## Get started

### Debian-based operating systems

Follow the instructions here: https://github.com/zcash/zcash/wiki/Debian-binary-packages

### Compile it yourself

Ubuntu/Debian based systems:

```bash
$ sudo apt-get install \
      build-essential pkg-config libc6-dev m4 g++-multilib \
      autoconf libtool ncurses-dev unzip git python \
      zlib1g-dev wget bsdmainutils automake
```

On Fedora-based systems:

```bash
$ sudo dnf install \
      git pkgconfig automake autoconf ncurses-devel python wget \
      gtest-devel gcc gcc-c++ libtool patch
```

Fetch our repository with git and run `fetch-params.sh` like so:

```bash
$ git clone https://github.com/zcash/zcash.git
$ cd zcash/
$ git checkout v1.0.0
$ ./zcutil/fetch-params.sh
```

This will fetch our Sprout proving and verifying keys (the final ones created in the [Parameter Generation Ceremony](https://github.com/zcash/mpc)), and place them into `~/.zcash-params/`. These keys are just under 911MB in size, so it may take some time to download them.

The message printed by ``git checkout`` about a "detached head" is normal and does not indicate a problem.

#### Build

Ensure you have successfully installed all system package dependencies as described above. Then run the build, e.g.:

```bash
$ ./zcutil/build.sh -j$(nproc)
```

This should compile our dependencies and build ``zcashd``. (Note: if you don't have ``nproc``, then substitute the number of your processors.)

## Running

Create the ``~/.zcash`` directory using ``mkdir -p ~/.zcash``. Then place a configuration file at `~/.zcash/zcash.conf` with the following contents (you don't need to modify anything):

```ini
rpcuser=username
rpcpassword=password
```

Now, run zcashd!

```bash
$ ./src/zcashd
```

To run it in the background (without the node metrics screen that is normally displayed) use ``./src/zcashd --daemon``.

You should be able to use the RPC after it finishes loading. Here's a quick way to test:

```bash
$ ./src/zcash-cli getinfo
```

**NOTE**: If you are familiar with bitcoind's RPC interface, you can use many of those calls to send TAZ testcoins between `t-addr` addresses. We do not support the 'Accounts' feature (which has also been deprecated in ``bitcoind``) — only the empty string ``""`` can be used as an account name.

**NOTE**: The main network node at mainnet.z.cash is also accessible via Tor hidden service at zcmaintvsivr7pcn.onion.

## Using Zcash

First, you want to obtain Zcash. You can purchase them from an exchange, from other users, or sell goods and services for them! Exactly how to obtain Zcash (safely) is not in scope for this document, but you should be careful. Avoid scams!

### Receiving Zcash with a z-addr

Let's generate a z-addr first.

```bash
$ ./src/zcash-cli z_getnewaddress
ztbqWB8VDjVER7uLKb4oHp2v54v2a1jKd9o4FY7mdgQ3gDfG8MiZLvdQga8JK3t58yjXGjQHzMzkGUxSguSs6ZzqpgTNiZG
```

This creates a private address and stores its key in your local wallet file. Give this address to the sender!

A z-addr is pretty large, so it's easy to make mistakes with them. Let's put it in an environment variable to avoid mistakes:

```bash
$ ZADDR='ztbqWB8VDjVER7uLKb4oHp2v54v2a1jKd9o4FY7mdgQ3gDfG8MiZLvdQga8JK3t58yjXGjQHzMzkGUxSguSs6ZzqpgTNiZG'
```

To get a list of all addresses in your wallet for which you have a spending key, run this command:

```bash
$ ./src/zcash-cli z_listaddresses
```

You should see something like:
```json
[
    "zta6qngiR3U7HxYopyTWkaDLwYBd83D5MT7Jb9gpgTzPLMZytzRbtdPP1Syv4RvRgHeoZrJWSask3DyfwXG9DGPMWMvX7aC",
    "ztbqWB8VDjVER7uLKb4oHp2v54v2a1jKd9o4FY7mdgQ3gDfG8MiZLvdQga8JK3t58yjXGjQHzMzkGUxSguSs6ZzqpgTNiZG"
]
```

Great! Now, send your z-addr to the sender. You should eventually see their transaction when checking:

```bash
$ ./src/zcash-cli z_listreceivedbyaddress "$ZADDR"
```
```json
[
    {
        "txid" : "af1665b317abe538148114a45322f28151925501c081949cc7a5207ef21cb750",
        "amount" : 1.23,
        "memo" : "48656c6c6f20ceb2210000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000"
    }
]
```

### Sending coins with your z-addr

If someone gives you their z-addr...

```bash
$ FRIEND='ztcDe8krwEt1ozWmGZhBDWrcUfmK3Ue5D5z1f6u2EZLLCjQq7mBRkaAPb45FUH4Tca91rF4R1vf983ukR71kHyXeED4quGV'
```

You can send 0.8 ZEC by doing...

```bash
$ ./src/zcash-cli z_sendmany "$ZADDR" "[{\"amount\": 0.8, \"address\": \"$FRIEND\"}]"
```

After waiting about a minute, you can check to see if the operation has finished and produced a result:
```bash
$ ./src/zcash-cli z_getoperationresult
```
```json
[
    {
        "id" : "opid-4eafcaf3-b028-40e0-9c29-137da5612f63",
        "status" : "success",
        "creation_time" : 1473439760,
        "result" : {
            "txid" : "3b85cab48629713cc0caae99a49557d7b906c52a4ade97b944f57b81d9b0852d"
        },
        "execution_secs" : 51.64785629
    }
]
```


## Known Security Issues

Each release contains a `./doc/security-warnings.md` document describing
security issues known to affect that release. You can find the most
recent version of this document here:

https://github.com/zcash/zcash/blob/master/doc/security-warnings.md

Note that this link points to the "in development" version of the file,
so it may have more recent findings than the version released with
your software. (It *might* also have issues that are *only* relevant
for the upcoming release which don't affect the current release or
older software.)

## What if Zcash Company gets hacked?

In the event the Zcash Company website is down or hacked, please also
check these twitter handles: [@ZcashCo](https://twitter.com/ZcashCo),
[@zooko](https://twitter.com/zooko), and
[@least_nathan](https://twitter.com/least_nathan).

The Zcash protocol has an _alert system_ and currently a small set
of people working for the Zcash Company control the keys to issue
alerts. These will be sent to all nodes.

## What if Zcash Company turns evil?

Is we are sufficiently hacked, or we collectively turn evil, the above
resources will not be sufficient to protect you. Please also check other
community resources unrelated to the Zcash Company.
