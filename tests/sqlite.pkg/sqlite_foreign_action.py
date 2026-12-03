#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that sqlite takes the action of a foreign key of one field that a table declares
"""


def test():
    """
    Remove a station, and check its readings lose it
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
        # the station that made it
        station = pyre.db.int()
        # and the count
        count = pyre.db.int()

    # whose station goes missing when the station goes away
    Reading.pyre_foreignKey(field=Reading.station, foreign=Station.id, onDelete=pyre.db.setNull)

    # connect to a database in memory
    db = pyre.db.sqlite(name="foreign").attach()
    # make the table of stations
    db.createTable(Station)
    # and the one of readings
    db.createTable(Reading)
    # write a station
    db.insert(Station.pyre_immutable(id=1, name="north"))
    # and a reading of it
    db.insert(Reading.pyre_immutable(id=1, station=1, count=3))
    # remove the station
    db.delete(Station, Station.id == 1)
    # the reading is still there, without its station
    assert [(row.id, row.station) for row in db.select(Reading)] == [(1, None)]
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
