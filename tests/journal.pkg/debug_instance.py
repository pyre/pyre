#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


def test():
    """
    Verify the channel initial state
    """
    # get the channel
    from journal.Debug import Debug as debug

    # make a channel
    channel = debug(name="tests.journal.debug")
    # verify the channel name
    assert channel.name == "tests.journal.debug"
    # the detail should be at the default level
    assert channel.detail == 1
    # the channel should be inactive
    assert channel.active == False
    # and non-fatal
    assert channel.fatal == False

    # the page should be empty
    assert channel.page == []
    # the application has no name until one registers
    assert channel.notes["application"] == ""
    # the channel carries its own name
    assert channel.notes["channel"] == channel.name
    # and its severity
    assert channel.notes["severity"] == channel.severity

    # all done
    return


# main
if __name__ == "__main__":
    # prohibit the journal bindings
    journal_no_libjournal = True
    # run the test
    test()


# end of file
