# Zcash Debian packages (testing)

Zcash Company operates a package repository which we use for testing. If you'd like to try out the binary packages, you can set it up on your system and install Zcash from there.

These should _not_ be regarded as trustworthy packages and are not using the secure build, distribution and signing key protection mechanisms which will be used for the 1.0.0 release. However, they should work reliably on Debian jessie and Ubuntu xenial.

First install the following dependency so you can talk to our repository using HTTPS:

    sudo apt-get install apt-transport-https

Next add the Zcash test signing key to apt's trusted keyring:

    wget -qO - https://apt-test.z.cash/zcash-testing.asc | sudo apt-key add -

**Note:** Please don't upload this key to keyservers. It is not our official master signing key.

Add the repository to your sources:

    sudo echo "deb https://apt-test.z.cash/ jessie main" > /etc/apt/sources.list.d/zcash-test.list

Finally, update the cache of sources and install Zcash:

    apt-get update && apt-get install zcash

Finally you can run `zcash-fetch-params` to fetch the zero-knowledge parameters, and set up `~/.zcash/zcash.conf` before running Zcash as your user, as documented in the [Beta Guide](https://github.com/zcash/zcash/wiki/Beta-Guide).