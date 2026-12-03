#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that sqlite refuses to delete a row that others refer to when their reference restricts it
"""


def test():
    """
    Delete a station that has a reading, and check it is refused as an integrity error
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
        # the station that made it, which may not be deleted while the reading is there
        station = pyre.db.reference(key=Station.id, onDelete=pyre.db.restrict)
        # and the count
        count = pyre.db.int()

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
    # attempt to
    try:
        # delete the station
        db.delete(Station, Station.id == 1)
    # which is refused
    except pyre.db.exceptions.IntegrityError as error:
        # that names the reference, since sqlite reports a restriction as one of its triggers
        assert "FOREIGN KEY" in error.diagnostic, error.diagnostic
    # anything else
    else:
        # is a failure
        assert False, "the deletion of a station with readings was not refused"
    # the station is still there
    assert [row.id for row in db.select(Station)] == [1]
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
