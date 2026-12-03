#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the command that reports the contact list shows the people in it
"""


def test():
    """
    Load the sample through the command line, report it, and look for a person
    """
    # support
    import subprocess

    # access the package
    import contacts

    # the folder with the sample data
    data = contacts.primitives.path(__file__).resolve().parent.parent.parent.parent / "data"
    # the settings that keep the contact list in a sqlite file named after this driver
    store = ["--book.store=sqlite", "--book.store.database=report.sql"]
    # start from scratch, by removing what an earlier run left
    subprocess.run(["contacts", "cluster", "remove", *store], capture_output=True, check=True)
    # make the contact list
    subprocess.run(["contacts", "cluster", "init", *store], capture_output=True, check=True)
    # load the sample
    subprocess.run(["contacts", "load", str(data), *store], capture_output=True, check=True)
    # report it
    outcome = subprocess.run(["contacts", "report", *store], capture_output=True, text=True)
    # the report succeeded
    assert outcome.returncode == 0, outcome.stderr
    # and shows a person
    assert "Aldo Brenner (aldo)" in outcome.stdout, outcome.stdout
    # with an address
    assert "address: 14 Linden Row, USA" in outcome.stdout, outcome.stdout
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
