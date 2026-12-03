#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a load through the command line stops at the first row it cannot read when the user
makes the reports of the load fatal
"""


def test():
    """
    Load a file with two bad rows and a good one with fatal reports, and check the load stops
    """
    # support
    import subprocess

    # access the package
    import contacts

    # the folder with the sample data
    data = contacts.primitives.path(__file__).resolve().parent.parent.parent.parent / "data"
    # the settings that keep the contact list in a sqlite file named after this driver
    store = ["--book.store=sqlite", "--book.store.database=load_bad_rows_fatal.sql"]
    # start from scratch, by removing what an earlier run left
    subprocess.run(["contacts", "cluster", "remove", *store], capture_output=True, check=True)
    # make the contact list
    subprocess.run(["contacts", "cluster", "init", *store], capture_output=True, check=True)
    # with the people of the sample
    subprocess.run(["contacts", "load", str(data), *store], capture_output=True, check=True)
    # the file with the bad rows, named after the table and kept in a folder of its own
    folder = contacts.primitives.path("load_bad_rows_fatal")
    # make it, unless an earlier run did
    folder.mkdir(exist_ok=True)
    # write three telephones, the first two with days that are not dates
    with open(folder / "personal_phone.csv", "w") as stream:
        # the headers
        print("person,number,effective", file=stream)
        # a bad row
        print("cyril,+44 555 0103,the day after tomorrow", file=stream)
        # another
        print("bea,+1 555 0102,someday", file=stream)
        # and a good one
        print("emil,+36 555 0105,2026-11-01", file=stream)
    # the setting that makes the reports of the load fatal
    fatal = "--contacts.journal.error.contacts.ingest.fatal=yes"
    # load it
    outcome = subprocess.run(
        ["contacts", "load", str(folder), *store, fatal], capture_output=True, text=True
    )
    # the load failed
    assert outcome.returncode not in (0, 1), (outcome.returncode, outcome.stdout, outcome.stderr)
    # the reports of the bad rows
    reports = outcome.stdout + outcome.stderr
    # name the first one
    assert "line 2, column 'effective'" in reports, reports
    # and not the second, since the load stopped there
    assert "line 3" not in reports, reports
    # before it could say what it did
    assert "2 skipped" not in reports, reports
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
