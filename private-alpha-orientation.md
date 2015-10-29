Hi! Welcome to the zcash (name tentative) private alpha. Zcash is an implementation of the [zerocash protocol](http://zerocash-project.org/). This implementation is a *bit* wonky, there are a number of bugs and integration issues which we will address over the coming months. Essentially, we have added a new kind of value transfer mechanism that exists alongside traditional addresses, which can offer perfect anonymity of both the parties *and* values involved.

Currently, building and using our code will be a pain point. If you're up to the task, read on...

# Building

## Dependencies

## Let's go!

Clone our git repository and build things just like you'd build bitcoind.

```
git clone https://github.com/Electric-Coin-Company/zerocashd.git
cd zerocashd
./zcutil/build.sh
```

## Configure

We have a dedicated server running a testnet node for zcoin. It's important that you configure your daemon to connect to it directly.

## Start the daemon

# Using zcoin

We call the traditional, bitcoin-style transaction system "cleartext" because it effectively exposes the sender, recipient and value of every transaction on the blockchain. "Protected" transactions come in two flavors: "protects" which turn your value into secret, cryptographic commitments, and "pours" which spend from these commitments completely anonymously. You can always turn your protected value back into cleartext value.

## Obtain testcoins

## List your unspent coins

``./src/bitcoin-cli -datadir=/home/sean/0/ listunspent``

```
[snip]
    {
        "txid" : "fb8d97aa77aaa8564dc07bac5fdcf7239502f7b6803903768713ae6aabc76f21",
        "vout" : 0,
        "address" : "n4AtHVqFhcY3df4XvPXnfAKu6c9vYJERnA",
        "scriptPubKey" : "2102efcfbdb7654abf6eb1920b2cb01bfee199e31b8963344f241f56c77488462c5cac",
        "amount" : 50.00000000,
        "confirmations" : 135,
        "spendable" : true
    },
    {
        "txid" : "ffcd244632601cd217fc54f1cef510ee6461ab0f72f5c9a68de9d9ad2e503bc5",
        "vout" : 0,
        "address" : "n4AtHVqFhcY3df4XvPXnfAKu6c9vYJERnA",
        "scriptPubKey" : "2102efcfbdb7654abf6eb1920b2cb01bfee199e31b8963344f241f56c77488462c5cac",
        "amount" : 50.00000000,
        "confirmations" : 170,
        "spendable" : true
    }
```

We only need two of these unspent transaction outputs for demonstration purposes.

## *Protecting* value

A protect transaction is a special transaction which turns cleartext value into protected value that is backed by cryptographic commitments and zero-knowledge proofs.

### Get two zcash addresses

Let's generate a couple addresses to send our cleartext value to.

``./src/bitcoin-cli -datadir=/home/sean/0/ zc-raw-keygen``

```
{
    "zcaddress" : "20cf874221fc58d4ab8a76b18c7c3c599e5af20af669c66334035aa0780870933ffd3401308201303081e906072a8648ce3d02013081dd020101302c06072a8648ce3d0101022100ffffffff00000001000000000000000000000000ffffffffffffffffffffffff30440420ffffffff00000001000000000000000000000000fffffffffffffffffffffffc04205ac635d8aa3a93e7b3ebbd55769886bc651d06b0cc53b0f63bce3c3e27d2604b0441046b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0f4a13945d898c2964fe342e2fe1a7f9b8ee7eb4a7c0f9e162bce33576b315ececbb6406837bf51f5022100ffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc63255103420004c1aaea27b301261640fe443a5388348e30b14ed91a72026c592cb29853c90e0ecef171f4154e4575020abb72d6f1e7d1391b6d06676d7791dc12d70e6941a0d5",
    "zcsecretkey" : "20dc839048599dae1c3ad4e69e646aa4de6d553d1c9e2950671ae68c8a9ab5754afd1f013082011b0201003081ec06072a8648ce3d02013081e0020101302c06072a8648ce3d0101022100ffffffff00000001000000000000000000000000ffffffffffffffffffffffff30440420ffffffff00000001000000000000000000000000fffffffffffffffffffffffc04205ac635d8aa3a93e7b3ebbd55769886bc651d06b0cc53b0f63bce3c3e27d2604b0441046b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0f4a13945d898c2964fe342e2fe1a7f9b8ee7eb4a7c0f9e162bce33576b315ececbb6406837bf51f5022100ffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551020101042730250201010420310b06fac2b3de76a5a31d626e6e3aad797a254079cd9dcdc34a3ef248a45769"
}
```

``./src/bitcoin-cli -datadir=/home/sean/0/ zc-raw-keygen``:

```
{
    "zcaddress" : "20577a741649e4df1684c7c9f701445d1528592f4e6b48da79ca6e512445aad784fd3401308201303081e906072a8648ce3d02013081dd020101302c06072a8648ce3d0101022100ffffffff00000001000000000000000000000000ffffffffffffffffffffffff30440420ffffffff00000001000000000000000000000000fffffffffffffffffffffffc04205ac635d8aa3a93e7b3ebbd55769886bc651d06b0cc53b0f63bce3c3e27d2604b0441046b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0f4a13945d898c2964fe342e2fe1a7f9b8ee7eb4a7c0f9e162bce33576b315ececbb6406837bf51f5022100ffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc63255103420004af662722b3443f4462fd3f86946531227a3a64644207f6af4da368a6b4d996813fdf61477dc47099fe82323de02cefa9fedd84e2dd0f2f58a2386967be8e82b1",
    "zcsecretkey" : "203a902f6ff1355cd7a89bf9a1c9af987a8c16d667c1757e5e7cba97d38b6eae43fd1f013082011b0201003081ec06072a8648ce3d02013081e0020101302c06072a8648ce3d0101022100ffffffff00000001000000000000000000000000ffffffffffffffffffffffff30440420ffffffff00000001000000000000000000000000fffffffffffffffffffffffc04205ac635d8aa3a93e7b3ebbd55769886bc651d06b0cc53b0f63bce3c3e27d2604b0441046b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0f4a13945d898c2964fe342e2fe1a7f9b8ee7eb4a7c0f9e162bce33576b315ececbb6406837bf51f5022100ffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc6325510201010427302502010104200ac8b381265ec8f1432d466f276737d16aa0f53550817c37d599880b89c40347"
}
```

### Get two change addresses for the protect transaction

We're going to protect both of the unspent `TxOut`s from above, in two separate protect transactions. Let's get change addresses for each:

``./src/bitcoin-cli -datadir=/home/sean/0/ getnewaddress``

```
n4AtHVqFhcY3df4XvPXnfAKu6c9vYJERnA
```

``./src/bitcoin-cli -datadir=/home/sean/0/ getnewaddress``

```
mtMjFxQc7mqYN7ERPGABrBEopZXMuXbTtW
```

### Generate raw transactions

The current RPC interface is stateless: you must construct the transaction for the protect yourself. All we have to do is construct the non-pour related parts of the transaction first. Let's spend from both of the above `TxOut`s, which are each 50 coins, by sending 10 to a change address in both transactions.

--------

``./src/bitcoin-cli -datadir=/home/sean/0/ createrawtransaction '[{"txid": "fb8d97aa77aaa8564dc07bac5fdcf7239502f7b6803903768713ae6aabc76f21", "vout": 0}]' '{"n4AtHVqFhcY3df4XvPXnfAKu6c9vYJERnA": 25}'``

Output: ``0100000001216fc7ab6aae138776033980b6f7029523f7dc5fac7bc04d56a8aa77aa978dfb0000000000ffffffff0100f90295000000001976a914f87f3a0ca81f900371b195ef339442db0c1e219488ac00000000``

--------

``./src/bitcoin-cli -datadir=/home/sean/0/ createrawtransaction '[{"txid": "ffcd244632601cd217fc54f1cef510ee6461ab0f72f5c9a68de9d9ad2e503bc5", "vout": 0}]' '{"mtMjFxQc7mqYN7ERPGABrBEopZXMuXbTtW": 25}'``

Output: ``0100000001c53b502eadd9e98da6c9f5720fab6164ee10f5cef154fc17d21c60324624cdff0000000000ffffffff0100f90295000000001976a9148cdb026da561aff21e5c0b864b3aaab457dfd74e88ac00000000``

### Create protect transactions

### Inspect raw protect transaction

### Sign raw protect transaction

### Send raw protect transaction

## Explain anatomy of a pour transaction

### Generate two output zcash addresses for the pour

### Get a vpub change address and get the secret key for it and explain why

### Generate the pour transaction

### Send the pour transaction to the network

### Confirm you received it