#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


def test():
    """
    Verify that the chronicler tags messages with the name of the application until it is given the
    name of another note
    """
    # access
    import journal

    # get the global state
    chronicler = journal.chronicler

    # verify that the messages are tagged with the name of the application
    assert chronicler.tag == "application"
    # pick another note
    chronicler.tag = "severity"
    # verify the assignment sticks
    assert chronicler.tag == "severity"

    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
