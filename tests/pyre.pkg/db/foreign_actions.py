#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a foreign key of one field that a table declares carries its actions
"""


def test():
    """
    Declare a reference with both actions, and check the declaration of the table
    """
    # access the package
    import pyre.db

    # a table of stations
    class Station(pyre.db.table, id="stations"):
        # the key
        id = pyre.db.int().primary()

    # a table of readings
    class Reading(pyre.db.table, id="readings"):
        # the key
        id = pyre.db.int().primary()
        # and the station that made it
        station = pyre.db.int()

    # which goes missing when the station goes away, and follows its key when it changes
    Reading.pyre_foreignKey(
        field=Reading.station,
        foreign=Station.id,
        onDelete=pyre.db.setNull,
        onUpdate=pyre.db.cascade,
    )
    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="foreign")
    # build the statement
    statement = tuple(mill.createTable(table=Reading))
    # it declares the reference with its actions
    assert (
        "  FOREIGN KEY (station) REFERENCES stations (id) ON UPDATE CASCADE ON DELETE SET NULL"
    ) in statement, statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
