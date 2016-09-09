# Zcash Beta Guide

Welcome! This guide is intended to get you running on the Zcash Beta testnet, including build, test, and RPC instructions for sending/receiving testnet currency, aka "TAZ".

If you run into snags, please let us know. There's plenty of work needed to make this usable and your input will help us prioritize the worst sharpest edges earlier. For user help, we recommend using our forum:

https://forum.z.cash/


## Requirements

Zcash currently only works on Linux. It is also recommended that your hardware has at least 4GB of memory and a few GB of free storage space.

The interfaces are a commandline client, `zcash-cli` and a Remote Procedure Call (RPC) interface, which is documented here:

https://github.com/zcash/zcash/blob/master/doc/payment-api.md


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

This will fetch our beta proving and verifying keys and place them into `~/.zcash-params/`. These keys are just over 910MB in size, so it may take some time to download them. The keys still use "z9" filenames since they have not changed for the beta release.

### Upgrading?

If you're upgrading from a previous release, try these commands instead:

```bash
make clean
git fetch origin
git checkout v1.0.0-beta1
./zcutil/fetch-params.sh
```

Since beta 1 resets the testnet block chain, you will also need to recursively delete your testnet3 directory.

## Compiling

Ensure you have successfully installed all system package dependencies as described above. Then run the build, e.g.:

```bash
./zcutil/build.sh -j4
```

Replace '4' with the number of threads you want to use for compilation.

This should compile our dependencies and build **zcashd**.

## Testing

The tests take a while to run. If you would rather get started right away, you can skip to the next section. If you want to run the tests to make sure Zcash is working, run:

```bash
./qa/zcash/full-test-suite.sh
```

You can also run the RPC tests, which take much longer:

```
./qa/pull-tester/rpc-tests.sh
```

The tests need at least 8 GB of memory, possibly more, to run successfully. An out-of-memory error will usually cause a FAIL or ERROR outcome with "``std::bad_alloc``" somewhere in the output.

## Running

Create the ``~/.zcash`` directory using ``mkdir -p ~/.zcash``. Then place a configuration file at `~/.zcash/zcash.conf` with the following contents (you don't need to modify anything):

```
testnet=1
addnode=alphatestnet.z.cash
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

In order to send your "transparent" testcoins to your Zcash test address, a process we sometimes call "protecting", let's begin by making a raw transaction.

Run this command to see your unspent testcoins:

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
./zcash-cli z_sendmany myQxo2AbjYvhLE6LhRcCwJMRVzxAKdUoGm '[{"address":"tndBnD6TeWGLhWUEEJKmC412NATRdnjUsrS8WqcxwUTp2vLtnXXPrbggrkp9DQbZYCYNdvPpBbz4HC2X71uDVQJMnCsSGXZ", "amount":1.23, "memo":"f6010203"}]'
```

In this case, I'm sending 1.23 TAZ from my UTXO, to my zcaddress.  I'm also sending a memo, which can be any kind of message or raw data you want to include as part of the transaction. Currently in the beta, there is also an extra fee of 0.0001 fee for the transaction.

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
You can also use the command `z_getoperationresult` which will return the status just like above, but remove it from the result of future calls, handy if you are creating many operations.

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

If you are a miner and all your mined testcoins reside at address `myQxo2AbjYvhLE6LhRcCwJMRVzxAKdUoGm` you would have a different balance result for the transparent address.  Currently, in the Beta, when sending testcoins involving coinbase transactions, you can only send to a single Zcash address and any change is also sent to that address.  If the `z_sendmany` command  picked the UTXO shown above with 10 TAZ, it would consume the entire UTXO sending both the amount 1.23 and change of 8.77w to the Zcash address.  So if the transparent address had started with a balance of 100 TAZ, it would be reduced by 10 TAZ and then a further 0.001 TAZ for the transaction fee.
```
./zcash-cli z_getbalance myQxo2AbjYvhLE6LhRcCwJMRVzxAKdUoGm
89.9990000
```



# Sending Protected Value

Once you've "protected" your testcoins -- you have a `note` from `zcrawreceive`, and you have `zcsecretkey`/`zcaddress` -- you can send value to others pretty painlessly.

Let's create a standard transaction with no inputs and outputs to serve as the base.

```bash
./src/zcash-cli createrawtransaction '[]' '{}'
```

This should produce:

```
01000000000000000000
```

Let's say our friend's zcaddress is `926511379d00e6a128e9f254aa2133d360e954c6cd54e7c938f96a4affebea8ccd9cc5998868141f055a4242b884f2e8eb9a0237dedbb9e2f04a378816f8e2e15c`.

Let's send 10 TAZ to this person for a pizza.

``
./src/zcash-cli zcrawjoinsplit 01000000000000000000 "{\"805b6d290100000020876b2852235d7415e4e9b8b00ed28e953cf715849c0655fad8d04cb60f0a99313030e65eba908d007b92d3fb4e8ccb9d8279698c23cc89a0cc1c4628f0266f6f6d9eab499eff588e44d8db583b23da676a\":\"$ZCSECRETKEY\"}" '{"926511379d00e6a128e9f254aa2133d360e954c6cd54e7c938f96a4affebea8ccd9cc5998868141f055a4242b884f2e8eb9a0237dedbb9e2f04a378816f8e2e15c":10,"920205e7e7a83c117929b0f39ff36e60a6d06773c6cc17f7e19caa36e85676503530d43a343642c0752aeefc2ca1621a3d47085ca9294d06cd1d68e7619cccc458":39.8}' 0 0.1
``

As you can see, we sent 39.8 TAZ back to *our* zcaddress as change, and sent 0.1 TAZ as a fee.

To make the outputs spendable, we need to sign and send the transaction (like we did earlier when protecting the testcoins):

```bash
./src/zcash-cli signrawtransaction "$RAWTXN_FROM_ZCRAWJOINSPLIT"
./src/zcash-cli sendrawtransaction "$RAWTXN_FROM_SIGNRAWTRANSACTION"
```

Send the first encrypted note to your friend. They should be able to `zcrawreceive` it with their `zcsecretkey` like you did earlier. The second encrypted note is the "change output" which you should keep so that you can spend it!

# Unprotecting Value

Instead of paying for a pizza, let's say you wanted to send your protected testcoins to a friend who is using a "transparent" address (Bitcoin-style).  Whatever amount of testcoins is sent to your friend will be unprotected.

Your friends "transparent" address is mrHHYArYuCg86Mfy8GJpHK1dmvZWW7nEg6.  We create a standard transaction with no inputs and use your friend's address as an output.

```bash
 ./src/zcash-cli createrawtransaction '[]' '{"mrHHYArYuCg86Mfy8GJpHK1dmvZWW7nEg6":10.0}'
```

This should produce:

```
01000000000100ca9a3b000000001976a91476139faccf9b7449a8d0db0eb051705dbe83f6dd88ac00000000
```

Now, let's finish building the transaction.

``
./src/zcash-cli zcrawjoinsplit 01000000000100ca9a3b000000001976a91476139faccf9b7449a8d0db0eb051705dbe83f6dd88ac00000000 "{\"805b6d290100000020876b2852235d7415e4e9b8b00ed28e953cf715849c0655fad8d04cb60f0a99313030e65eba908d007b92d3fb4e8ccb9d8279698c23cc89a0cc1c4628f0266f6f6d9eab499eff588e44d8db583b23da676a\":\"$ZCSECRETKEY\"}" '{"920205e7e7a83c117929b0f39ff36e60a6d06773c6cc17f7e19caa36e85676503530d43a343642c0752aeefc2ca1621a3d47085ca9294d06cd1d68e7619cccc458":39.8}' 0 10.1
``

As you can see, we are sending 39.8 TAZ back to *our* z-address, and sending 0.1 TAZ as a fee.  The total amount that will become unprotected as a result of this transaction is 10.1 TAZ.

To make the outputs spendable, we need to sign and send the transaction, like we did earlier:

```bash
./src/zcash-cli signrawtransaction "$RAWTXN_FROM_ZCRAWJOINSPLIT"
./src/zcash-cli sendrawtransaction "$RAWTXN_FROM_SIGNRAWTRANSACTION"
```

Your friend can verify the transaction manually:

```bash
./src/zcash-cli getrawtransaction $TXID 1
```
