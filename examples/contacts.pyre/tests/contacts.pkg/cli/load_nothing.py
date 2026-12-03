#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the command that loads contacts fails when it is given no files
"""


def test():
    """
    Ask the command line to load nothing, and check that it fails
    """
    # support
    import subprocess

    # access the package
    import contacts

    # the folder with the sample data
    data = contacts.primitives.path(__file__).resolve().parent.parent.parent.parent / "data"
    # the settings that keep the contact list in a sqlite file named after this driver
    store = ["--book.store=sqlite", "--book.store.database=load_nothing.sql"]
    # start from scratch, by removing what an earlier run left
    subprocess.run(["contacts", "cluster", "remove", *store], capture_output=True, check=True)
    # ask for a load of no files
    outcome = subprocess.run(["contacts", "load", *store], capture_output=True, text=True)
    # it fails
    assert outcome.returncode != 0, outcome
    # and says why
    assert "there are no files to load" in outcome.stdout + outcome.stderr, outcome
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
