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

## Obtain testcoins

## List your unspent coins

## Explain anatomy of a *protect*

### Get two zcash addresses

### Get two change addresses for the protect transaction

### Generate raw transactions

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