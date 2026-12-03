#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a slot that says nothing about its type is rendered without one past its firewall
"""


def test():
    """
    Restrict a query by a slot without a type, and check its placeholder has none
    """
    # access the package
    import pyre.db

    # and the journal
    import journal

    # the firewall
    channel = journal.firewall("pyre.db")
    # is not fatal
    channel.fatal = False
    # and its report goes nowhere
    channel.device = journal.trash()

    # a table of readings
    class Reading(pyre.db.table, id="readings"):
        # the city
        city = pyre.db.str()
        # and how many there were
        count = pyre.db.int()

    # the readings of a city named by a slot that does not say what it holds
    class City(pyre.db.query, reading=Reading):
        # the count
        count = reading.count
        # the restriction
        where = reading.city == pyre.db.parameter(name="city")

    # make a mill that speaks the dialect of postgres
    mill = pyre.db.backends.postgres.mill(name="parameters")
    # build the statement
    statement = tuple(mill.select(query=City, parameters=mill.parameters()))
    # the slot is a placeholder without a type
    assert statement[-1] == "    ((reading.city) = ($1));", statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
