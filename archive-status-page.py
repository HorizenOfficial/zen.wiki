#! /usr/bin/env python

import sys
import argparse
import re
import datetime
import os


STATUS_PATH = './weekly-status.rest'
ARCHIVE_PATH = './weekly-status-archives.rest'


def main(args = sys.argv[1:]):
    """Archive the weekly status page."""
    parse_args(args)

    # FIXME: Check git to require no untracked changes.

    with file(STATUS_PATH, 'r') as f:
        source = f.read()

    print 'Appending {!r} to {!r} (with demoted rst header levels)...'.format(
        STATUS_PATH, ARCHIVE_PATH)
    archivesuffix = demote_rst_header_depths(source)
    with file(ARCHIVE_PATH, 'a') as f:
        f.write(archivesuffix)

    print 'Overwriting {!r} for next week...'.format(STATUS_PATH)
    newcontents = update_datestamp(source)
    with file(STATUS_PATH, 'w') as f:
        f.write(newcontents)

    os.execvp('git', ['git', 'status'])


def parse_args(args):
    p = argparse.ArgumentParser(description=main.__doc__)
    return p.parse_args(args)


def demote_rst_header_depths(source):
    bannerchars = '=-~.,'
    bannerrgxs = [re.compile('^' + re.escape(c) + '{3,}', re.MULTILINE) for c in bannerchars]

    lines = source.splitlines()

    if len(lines) < 3:
        raise SystemExit(
            'Expected at least 3 lines of RST input, but found: {!r}'.format(
                source))

    ([banner1, title, banner3], body) = (lines[:3], lines[3:])

    if banner1 != banner3 or not bannerrgxs[0].match(banner1):
        raise SystemExit(
            'Expected top-level banner lines on lines 1 and 3, found: {!r}'.format(
                banner1, banner3))

    outlines = ['', '', '', title, bannerchars[0] * len(title)]

    for i, line in enumerate(body):
        m = bannerrgxs[-1].search(source)
        if m is not None:
            raise SystemExit(
                'On line {}, the lowest level banner {!r} cannot be demoted.'.format(
                    i + 4,
                    m.group()))

        # Now do the actual depth demotion if this is a header banner:
        for (rgx, replchar) in zip(bannerrgxs[:-1], bannerchars[1:]):
            if rgx.match(line):
                outlines.append(replchar * len(line))
                break
        else:
            # It didn't match a banner pattern; just append all other lines:
            outlines.append(line)

    return '\n'.join(outlines)


def update_datestamp(source):
    rgx = re.compile(
        r'^={3,}\n ZECC Weekly Status for \d{4}-\d{2}-\d{2}\n={3,}\n',
        )

    m = rgx.match(source)
    if not m:
        raise SystemExit(
            '\n'.join([
                'Could not rewrite the datestamp. Perhaps the format has changed?',
                'regex: {}'.format(rgx.pattern),
                'first three lines of input:\n{}'.format(source.splitlines()[:3])
                ]))

    title = ' ZECC Weekly Status for {}'.format(compute_next_meetingday_string())
    banner = '=' * (len(title) + 1)

    return '\n'.join([banner, title, banner, source[m.end():]])


def compute_next_meetingday_string():
    WEDNESDAY = 2
    oneday = datetime.timedelta(days=1)
    day = datetime.date.today() + oneday

    while day.weekday() != WEDNESDAY:
        day += oneday

    return day.isoformat()



if __name__ == '__main__':
    main()
