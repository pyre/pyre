#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that sqlite enforces a reference to a table, and refuses a row whose value is not a key of
that table
"""


def test():
    """
    Insert a reading of a station that does not exist, through a reference to the table of
    stations, and check it is refused as an integrity error
    """
    # access the package
    import pyre.db

    # a table of stations
    class Station(pyre.db.table, id="stations"):
        # the key
        id = pyre.db.int().primary()
        # and the name
        name = pyre.db.str()

    # a table of readings
    class Reading(pyre.db.table, id="readings"):
        # the key
        id = pyre.db.int().primary()
        # the station that made it, by the key of its table
        station = pyre.db.reference(key=Station)
        # and the count
        count = pyre.db.int()

    # connect to a database in memory
    db = pyre.db.sqlite(name="reference").attach()
    # make the table of stations
    db.createTable(Station)
    # and the one of readings
    db.createTable(Reading)
    # a station
    db.insert(Station.pyre_immutable(id=1, name="alpha"))
    # takes readings
    db.insert(Reading.pyre_immutable(id=1, station=1, count=3))
    # attempt to
    try:
        # write a reading of a station that is not there
        db.insert(Reading.pyre_immutable(id=2, station=7, count=3))
    # which is refused
    except pyre.db.exceptions.IntegrityError as error:
        # with sqlite's own name for the condition
        assert error.code == "SQLITE_CONSTRAINT_FOREIGNKEY", error.code
    # anything else
    else:
        # is a failure
        assert False, "the dangling reading was not refused"
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
