#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a restriction that compares a field with {None} fires a firewall that names {isNull}
"""


def test():
    """
    Render a query that compares a date field to {None}, and check it is refused
    """
    # support
    import datetime

    # access the package
    import pyre.db

    # a table of daily readings
    class Reading(pyre.db.table, id="readings"):
        """
        One value a day
        """

        # the day
        day = pyre.db.date()
        # the value
        value = pyre.db.int()

    # the readings of interest
    class Selected(pyre.db.query, reading=Reading):
        """
        The readings of interest
        """

        # the field
        value = reading.value
        # the restriction
        where = reading.day == None

    # make a mill
    mill = pyre.db.backends.standard.mill(name="literals_where_null")
    # and get the journal
    import journal

    # the refusal is expected, so its report goes nowhere
    journal.firewall("pyre.db").device = journal.trash()

    # attempt to
    try:
        # generate the statement
        statement = tuple(mill.select(Selected))
    # which must fail
    except journal.FirewallError as error:
        # with a report that says what to write instead
        assert "pyre.db.isNull" in "\n".join(error.page), error.page
    # if it doesn't
    else:
        # the statement was built anyway
        assert False, statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
