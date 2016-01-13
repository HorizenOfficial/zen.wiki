# Zcash Public Alpha

Zcash currently only works on Linux. It is also recommended that your hardware has around 4GB of memory and a few GB of storage space. (We plan to improve the space-efficiency of our construction in the following months.)

In addition, the RPC is very "low-level" and a UI has not been developed yet.

Fetch our repository with git and run `fetch-params.sh` like so:

```bash
git clone https://github.com/Electric-Coin-Company/zcash.git
cd zcash/
./zcutil/fetch-params.sh
```

This will fetch our public alpha proving and verifying keys and place them into `~/.zcash-params/`. These keys are, together, nearly 2GB in size, so it may take some time to download them.

## Compiling

```bash
./zcutil/build.sh
```

This should compile our dependencies and build **zcashd**.

## Running

Place a configuration file at `~/.zcash/bitcoin.conf` with the following contents:

```
testnet=1
addnode=46.105.126.215
rpcuser=username
rpcpassword=password
```

Now, run the daemon!

```bash
./src/zcashd -daemon
```

It takes a little while to load the proving/verifying keys from the disk. It usually takes around 30-60 seconds.

You should be able to use the RPC after it finishes loading. Here's a quick way to test:

```bash
./src/zcash-cli getinfo
```

## Getting Zcash Testcoins

You need test zcash! You can mine it, but you'd probably be better off just asking us for some, since we've mined a lot ourselves.

Generate a new "transparent" (Bitcoin-style) address like so:

```bash
./src/zcash-cli getnewaddress
```

Then come visit us on `irc.oftc.net` in channel `#zcash` and we'll gladly give you some! Then come back here for the remaining instructions.

(If you want to help us set up a faucet, let us know!)

## Protecting your coins

Your coins are currently "transparent," so let's *protect* them by sending them to a Zcash address.

First, generate an address.

```bash
./src/zcash-cli zcrawkeygen
```

This will produce a `zcaddress` (the public address) and a `zcsecretkey` (the private address). Keep both of these. As you can tell, they're pretty large right now, but that should improve in the future. (In particular, they are not even encoded yet.)

In order to send your coins to your Zcash address, let's begin by making a raw transaction.

Run this command to see your unspent coins:

```bash
./src/zcash-cli listunspent
```

You should see something like:

```
[
    {
        "txid" : "e3eb7d61e9f98162ac5301c94573d9ce9d50131fe4d108a56fdd7d73418478fb",
        "vout" : 0,
        "address" : "mx46njzjTWhZnFXMkCLnMkBWf6yRW2VGxV",
        "scriptPubKey" : "210301bd1b356f310430c4054dae2ad542b5f3954784d9dfec48a79ab4f42e87a127ac",
        "amount" : 50.00000000,
        "confirmations" : 1520,
        "spendable" : true
    }
]
```