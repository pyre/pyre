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
    # access
    from journal.ext.journal import Firewall as firewall

    # make a channel
    channel = firewall(name="tests.journal.firewall")
    # verify the channel name
    assert channel.name == "tests.journal.firewall"
    # the detail should be at the default level
    assert channel.detail == 1
    # the dent should be at the default level
    assert channel.dent == 0
    # the channel should be active
    assert channel.active is True
    # and fatal
    assert channel.fatal is True

    # the page should be empty
    assert tuple(channel.page) == ()
    # the application has no name until one registers
    assert channel.notes["application"] == ""
    # the channel carries its own name
    assert channel.notes["channel"] == channel.name
    # and its severity
    assert channel.notes["severity"] == channel.severity

    # make a channel with name and detail
    channel = firewall(name="tests.journal.firewall", detail=2)
    # verify the channel name
    assert channel.name == "tests.journal.firewall"
    # the detail should be 2
    assert channel.detail == 2
    # the dent should be at the default level
    assert channel.dent == 0
    # the channel should be active
    assert channel.active is True
    # and fatal
    assert channel.fatal is True

    # make a channel with name and dent
    channel = firewall(name="tests.journal.firewall", dent=1)
    # verify the channel name
    assert channel.name == "tests.journal.firewall"
    # the detail should be at the default level
    assert channel.detail == 1
    # the dent should be 1
    assert channel.dent == 1
    # the channel should be active
    assert channel.active is True
    # and fatal
    assert channel.fatal is True

    # make a channel with name, detail, and dent
    channel = firewall(name="tests.journal.firewall", detail=2, dent=1)
    # verify the channel name
    assert channel.name == "tests.journal.firewall"
    # the detail should be at 2
    assert channel.detail == 2
    # the dent should be 1
    assert channel.dent == 1
    # the channel should be active
    assert channel.active is True
    # and fatal
    assert channel.fatal is True

    # set the detail
    channel.detail = 3
    # and verify that the assignment sticks
    assert channel.detail == 3
    # set the dent
    channel.dent = 3
    # and verify that the assignment sticks
    assert channel.dent == 3

    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
