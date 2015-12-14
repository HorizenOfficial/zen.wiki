We mirror all of the depends packages at:

```
https://zca.sh/depends-sources/*
```
To update the `depends-sources` mirror, first make sure you have access to an account on `zca.sh` that can modify the `/var/www/html/depends-sources` directory. If you don't, then ask Taylor to create an account and add you to the `websiteeditors` group.

To update the `depends-sources`, you must first have used the `./depends` system to download the files from their upstream locations. Do this simply by running the regular build process. They will appear in the `./depends/sources/` directory. To update `zca.sh/depends-sources`, make sure all the files that exist there exist on the server:

```
rsync -zuvr -e ssh ./depends/sources/ taylor@zca.sh:/var/www/html/depends-sources/
```

Replace `taylor` with your username on `zca.sh`. The procedure is the same for both the private alpha branch and the calgary branch. Filenames hopefully won't collide between the branches, since they all include version version numbers or commit hashes.

**WARNING:** Currently, if you upload attacker-controlled things that Apache will execute, like perhaps PHP scripts, then you're giving the attacker arbitrary code execution as `www-data`. This will be fixed in the future.