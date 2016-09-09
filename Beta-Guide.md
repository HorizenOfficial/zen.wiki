# Zcash Beta Guide

Welcome! This guide is intended to get you running on the Zcash Beta testnet, including build, test, and RPC instructions for sending/receiving testnet currency, aka "TAZ".

If you run into snags, please let us know. There's plenty of work needed to make this usable and your input will help us prioritize the worst sharpest edges earlier. For user help, we recommend using our forum:

https://forum.z.cash/

## A quick note on terminology

**Currency:** Zcash testnet currency is called `TAZ`. It has no value. The testnet is frequently reset, so you'll lose any TAZ each time.

**Addresses:** Zcash has two kinds of address: a `z-addr` is a fully private address that uses the zeroknowledge proving system to protect transaction and balance privacy. A `t-addr` (aka "transparent address") is equivalent to a Bitcoin address.

## Requirements

Zcash currently only works on Linux. It is also recommended that your hardware has at least 4GB of memory (or up to 8GB for the test suite) and a few GB of free storage space.

The interfaces are a commandline client, `zcash-cli` and a Remote Procedure Call (RPC) interface, which is documented here:

https://github.com/zcash/zcash/blob/v1.0.0-beta1/doc/payment-api.md


## Get Started

First install the dependencies. On Debian/Ubuntu-based systems:

```bash
sudo apt-get install \
    build-essential pkg-config libc6-dev m4 g++-multilib \
    autoconf libtool ncurses-dev unzip git python \
    zlib1g-dev wget bsdmainutils automake
```

On Fedora-based systems:

```bash
sudo dnf install \
    git pkgconfig automake autoconf ncurses-devel python wget \
    gtest-devel gcc gcc-c++ libtool patch
```

Fetch our repository with git and run `fetch-params.sh` like so:

```bash
git clone https://github.com/zcash/zcash.git
cd zcash/
git checkout v1.0.0-beta1
./zcutil/fetch-params.sh
```

This will fetch our Beta 1 proving and verifying keys and place them into `~/.zcash-params/`. These keys are just under 911MB in size, so it may take some time to download them. The keys still use "z9" filenames since they have not changed for the Beta 1 release.

### Upgrading?

If you're upgrading from a previous release, try these commands instead:

```bash
make clean
git fetch origin
git checkout v1.0.0-beta1
./zcutil/fetch-params.sh
```

Since Beta 1 resets the testnet block chain, you will also need to recursively delete your testnet3 directory.

## Compiling

Ensure you have successfully installed all system package dependencies as described above. Then run the build, e.g.:

```bash
./zcutil/build.sh -j$(nproc)
```

This should compile our dependencies and build ``zcashd``. (Note: if you don't have ``nproc``, then substitute the number of your processors.)

## Testing

The tests take a while to run and may require up to 8GB of RAM. If you would rather get started right away, you can skip to the next section. If you want to run the tests to make sure Zcash is working, run:

```bash
./qa/zcash/full-test-suite.sh
```

You can also run the RPC tests, which take much longer:

```
./qa/pull-tester/rpc-tests.sh
```

The tests need a lot of memory to run successfully. An out-of-memory error will usually cause a FAIL or ERROR outcome with "``std::bad_alloc``" somewhere in the output.

## Running

Create the ``~/.zcash`` directory using ``mkdir -p ~/.zcash``. Then place a configuration file at `~/.zcash/zcash.conf` with the following contents (you don't need to modify anything):

```
testnet=1
addnode=betatestnet.z.cash
rpcuser=username
rpcpassword=password
```

Now, run the daemon!

```bash
./src/zcashd -daemon
```

You should be able to use the RPC after it finishes loading. Here's a quick way to test:

```bash
./src/zcash-cli getinfo
```

**NOTE**: If you are familiar with bitcoind's RPC interface, you can use many of those calls to send testcoins between "transparent" (Bitcoin-style) addresses, but we do not support and do not recommend you use the 'Accounts' feature which has been deprecated in bitcoind.

## Getting Testcoins

You need some test currency! You can mine it, but you'd probably be better off just asking us for some or getting it from the faucet (see below). Testcoins don't have any value. Be prepared for the testnet to be reset which will cause you to lose your testcoins (informal currency symbol "TAZ").

Generate a new "transparent" (Bitcoin-style) address like so:

```bash
./src/zcash-cli getnewaddress
mojH91FkurYJzQyYEVFRBYxTNbsUpPkJEQ
```

Then visit http://faucet.zeropond.com to get some testcoins, then come back here for the remaining instructions.


## Protecting your Testcoins

Your testcoins are currently "transparent," so let's *protect* them by sending them to a Zcash test address.

First, generate an address.

```bash
./src/zcash-cli z_getnewaddress
tndBnD6TeWGLhWUEEJKmC412NATRdnjUsrS8WqcxwUTp2vLtnXXPrbggrkp9DQbZYCYNdvPpBbz4HC2X71uDVQJMnCsSGXZ
```

`zcaddress` is the public address you can give to others to receive protected Zcash. Your wallet stores this address its corresponding `zcsecretkey`, that is the private address used to spend value which is sent to the `zcaddress`.  The address is pretty large right now, and not encoded or compressed, so it's easy to make mistakes with them. Let's put it in an environment variable to avoid mistakes:

```bash
ZCADDRESS=tndBnD6TeWGLhWUEEJKmC412NATRdnjUsrS8WqcxwUTp2vLtnXXPrbggrkp9DQbZYCYNdvPpBbz4HC2X71uDVQJMnCsSGXZ
```

To get a list of all addresses in your wallet for which you have a spending key, run this command:

```bash
./src/zcash-cli z_listaddresses
```

You should see something like:
```
[
    "tnbT7pegqpFDaM7hjgiUepBTEdj2BpDEc9kNrTC1zG49h4FcZAESQJSfBdfkxndv5WTew3J2dps43w3kMdiVc6gsToUURAb",
    "tndBnD6TeWGLhWUEEJKmC412NATRdnjUsrS8WqcxwUTp2vLtnXXPrbggrkp9DQbZYCYNdvPpBbz4HC2X71uDVQJMnCsSGXZ"
]
```

(Testnet z-addresses all begin with "tn".)

In order to send your "transparent" testcoins to your Zcash test address, a process we sometimes call "protecting", we'll use the ``z_sendmany`` command.

First run this command to see your unspent testcoins:

```bash
./src/zcash-cli listunspent
```

You should see something like:

```
[
    {
        "txid" : "2f977b5d7c85e38b280acdfbdd294bf535d581e9847467148bd8320702448efa",
        "vout" : 0,
        "address" : "myQxo2AbjYvhLE6LhRcCwJMRVzxAKdUoGm",
        "account" : "",
        "scriptPubKey" : "2102e4d695cb3426d1251f6d0c885c6fd49bf7c6e37204287b954ba8af8622f6b638ac",
        "amount" : 10.00000000,
        "confirmations" : 113,
        "spendable" : true
    }
]
```

Notice that this particular "UTXO" has a value of 10 TAZ -- yours may be different.  You can see the transparent address which you received (or mined) testcoins at.  In this example, it is `myQxo2AbjYvhLE6LhRcCwJMRVzxAKdUoGm`.

Let's send this testcoin to your Zcash address.

```
./zcash-cli z_sendmany myQxo2AbjYvhLE6LhRcCwJMRVzxAKdUoGm
[
   {
      "address" : "tndBnD6TeWGLhWUEEJKmC412NATRdnjUsrS8WqcxwUTp2vLtnXXPrbggrkp9DQbZYCYNdvPpBbz4HC2X71uDVQJMnCsSGXZ",
      "memo" : "f6010203",
      "amount" : 1.23
   }
]
```

In this case, I'm sending 1.23 TAZ from my UTXO, to my zcaddress.  I'm also sending a memo, which can be any kind of message or raw data you want to include as part of the transaction. Currently in the beta, there is also an extra fee of 0.0001 TAZ for the transaction.

When creating a transaction involving private Zcash addresses, the operation involves complex calculations (called a **JoinSplit**) which might take a minute or two depending on your hardware. It is producing a zero-knowledge proof.

When you submit the command, you'll see an operation id:
```
opid-ee858277-870b-4168-bcca-1efe2ceab248
```

To check if the operation has finished, enter this:
```
./zcash-cli z_getoperationstatus
[
    {
        "id" : "opid-ee858277-870b-4168-bcca-1efe2ceab248",
        "status" : "executing",
        "creation_time" : 1473438276
    }
]
```

When the operation has finished, you'll see something like this:

```
./zcash-cli z_getoperationstatus
[
    {
        "id" : "opid-ee858277-870b-4168-bcca-1efe2ceab248",
        "status" : "success",
        "creation_time" : 1473438276,
        "result" : {
            "txid" : "d91a6e9c0b7a7aebd22dd07f09a5f3009bd654169a7d771115933d1b06799ad4"
        },
        "execution_secs" : 51.94780444
    }
]
```

If you run many operations, you can use the command `z_listoperationids` to get a list of ids, and you can run `z_getoperationresult` which will return the status of completed operations just like above, and remove them from the result of future calls.

Congratulations!  The `txid` is the identifier for the transaction you just created and which has been signed and sent to the network.

Once the network has included the transaction in a block (at least one confirmation) you can check your balances and address to check that the value has been transferred.

To see the transaction which your Zcash address just received:
```
./zcash-cli z_listreceivedbyaddress tndBnD6TeWGLhWUEEJKmC412NATRdnjUsrS8WqcxwUTp2vLtnXXPrbggrkp9DQbZYCYNdvPpBbz4HC2X71uDVQJMnCsSGXZ
[
    {
        "txid" : "af1665b317abe538148114a45322f28151925501c081949cc7a5207ef21cb750",
        "amount" : 1.23,
        "memo" : "f601020300000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000"
    }
]
```

To check the balance of the Zcash address:
```
./zcash-cli z_getbalance tndBnD6TeWGLhWUEEJKmC412NATRdnjUsrS8WqcxwUTp2vLtnXXPrbggrkp9DQbZYCYNdvPpBbz4HC2X71uDVQJMnCsSGXZ
10.00000000
```

To check the balance of the transparent address, which started out with 100 TAZ.
```
./zcash-cli z_getbalance myQxo2AbjYvhLE6LhRcCwJMRVzxAKdUoGm
98.7690000
```

If you are a miner and all your mined testcoins reside at address `myQxo2AbjYvhLE6LhRcCwJMRVzxAKdUoGm` you would have a different balance result for the transparent address.  Currently, in the Beta, when sending testcoins involving coinbase transactions, you can only send to a single Zcash address and any change is also sent to that address.  If the `z_sendmany` command  picked the UTXO shown above with 10 TAZ, it would consume the entire UTXO sending both the amount 1.23 and change of 8.77 to the Zcash address.  So if the transparent address had started with a balance of 100 TAZ, it would be reduced by 10 TAZ and then a further 0.001 TAZ for the transaction fee.
```
./zcash-cli z_getbalance myQxo2AbjYvhLE6LhRcCwJMRVzxAKdUoGm
89.9990000
```



# Sending Protected Value

Once you've "protected" your testcoins -- you have a `note` representing value stored at your `zcaddress`.

Let's say you want to spend these notes and it just so happens you owe your friend for pizza.

Your friend's Zcash address is: `tndZvAiqN1f86P5fBGx97kpimmJi7FeETnd5vQQDYMQ6ZS6TmvzGGFDfmEm6Ndmx1nwsDS3wDAeT8kypqDU6goqABbfy8dg`.

Let's send 1 TAZ to your friend:

```
./zcash-cli z_sendmany tndBnD6TeWGLhWUEEJKmC412NATRdnjUsrS8WqcxwUTp2vLtnXXPrbggrkp9DQbZYCYNdvPpBbz4HC2X71uDVQJMnCsSGXZ
[
   {
      "amount" : 1,
      "address" : "tndZvAiqN1f86P5fBGx97kpimmJi7FeETnd5vQQDYMQ6ZS6TmvzGGFDfmEm6Ndmx1nwsDS3wDAeT8kypqDU6goqABbfy8dg"
   }
]
opid-4eafcaf3-b028-40e0-9c29-137da5612f63
```

Tip: To enable logging of the z_sendmany command so you can better understand what it's doing, launch zcash with this command `./zcashd -debug="asyncrpc"` and check `~/.zcash/testnet3/debug.log` for output beginning with the operation id

After waiting about a minute, you can check to see if the operation has finished and produced a result:
```
./zcash-cli z_getoperationresult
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

Congratulations, you've sent your friend 1 TAZ.  If your friend checks their balance, they should see the testcoins:
```
./zcash-cli z_getbalance tndZvAiqN1f86P5fBGx97kpimmJi7FeETnd5vQQDYMQ6ZS6TmvzGGFDfmEm6Ndmx1nwsDS3wDAeT8kypqDU6goqABbfy8dg
1.00000000
```

Send the first encrypted note to your friend. They should be able to `zcrawreceive` it with their `zcsecretkey` like you did earlier. The second encrypted note is the "change output" which you should keep so that you can spend it!

# Sending to multiple recipients

What if you want to send protected funds to several people at the same?  You can use `z_sendmany` to do this, and if the recipient has a transparent address, they will receive their funds unprotected.

For example, let's say you want to send 1 TAZ to your friend at this address:
`tndZvAiqN1f86P5fBGx97kpimmJi7FeETnd5vQQDYMQ6ZS6TmvzGGFDfmEm6Ndmx1nwsDS3wDAeT8kypqDU6goqABbfy8dg`

You have another friend who is owed 0.5 TAZ at this address:
`tnsxrNSa1kU67Rq4ay5uCkUpJasXnauLUpWpxjpnfYCHi1gg5rKB7bCG1rwE1T7VR8JDRq9KaySaQVQs7GiFRe8KSBoghFz`

Finally, you want to tip 0.02 TAZ to the baristas at your local coffee shop, whom use this transparent address:
mpFU23ZrUUAbwtPgQfKKmmuTcju9thcJKi

You would run this command:
```
./zcash-cli z_sendmany
[
   {
      "amount" : 1,
      "address" : "tndZvAiqN1f86P5fBGx97kpimmJi7FeETnd5vQQDYMQ6ZS6TmvzGGFDfmEm6Ndmx1nwsDS3wDAeT8kypqDU6goqABbfy8dg"
   },
   {
      "amount" : 0.5,
      "memo" : "f60a0b0c0d",
      "address" : "tnsxrNSa1kU67Rq4ay5uCkUpJasXnauLUpWpxjpnfYCHi1gg5rKB7bCG1rwE1T7VR8JDRq9KaySaQVQs7GiFRe8KSBoghFz"
   },
   {
      "amount" : 0.02,
      "address" : "mpFU23ZrUUAbwtPgQfKKmmuTcju9thcJKi"
   }
]
```
