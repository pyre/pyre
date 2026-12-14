#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


def test():
    """
    Verify that {journal.tag} sets and reports the note that tags the messages
    """
    # access
    import journal

    # verify that the messages are tagged with the name of the application
    assert journal.tag() == "application"
    # pick another note
    journal.tag(name="severity")
    # verify that the choice sticks
    assert journal.tag() == "severity"

    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
