1. Move the `/var/www/html/depends-sources` folder to somewhere else, outside the actual web root.
2. Make a special group, called `dependsupdaters`, which have read/write access to that directory, and ensure no other users except root can modify the things in that directory (especially not `www-data`).
3. Set apache rules to make sure all files in that directory (recursively) are downloaded, never executed.
4. Remove `nathan` (and maybe `taylor`) from the `websiteeditors` group and add them to the `dependsupdaters` group.