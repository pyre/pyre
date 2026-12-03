#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that sqlite removes the rows that refer to a deleted row when their reference cascades
"""


def test():
    """
    Delete a station, and check its readings go with it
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
        # the station that made it, whose deletion removes it
        station = pyre.db.reference(key=Station.id, onDelete=pyre.db.cascade)
        # and the count
        count = pyre.db.int()

    # connect to a database in memory
    db = pyre.db.sqlite(name="foreign").attach()
    # make the table of stations
    db.createTable(Station)
    # and the one of readings
    db.createTable(Reading)
    # write two stations
    db.insert(
        Station.pyre_immutable(id=1, name="north"), Station.pyre_immutable(id=2, name="south")
    )
    # and a reading of each
    db.insert(
        Reading.pyre_immutable(id=1, station=1, count=3),
        Reading.pyre_immutable(id=2, station=2, count=4),
    )
    # delete the first station
    db.delete(Station, Station.id == 1)
    # the reading of the other one is all that is left
    assert [row.id for row in db.select(Reading)] == [2]
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
