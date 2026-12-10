#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a database that records no version of the tables of a history cannot be migrated
"""


def test():
    """
    Ask a database that never recorded a version what it is missing
    """
    # access the package
    import pyre.db

    # the readings, as they were first declared
    class Harvest(pyre.db.table, id="harvests"):
        """
        Readings
        """

        # the archive
        source = pyre.db.str().notNull()
        # and what a reading covers
        unit = pyre.db.str().notNull()

    # their history, at its first version
    history = pyre.db.migrations.history(name="readings", tables=[Harvest])
    # connect to a database in memory
    db = pyre.db.sqlite(name="migrations_unrecorded").attach()

    # the database records no version
    assert history.recorded(server=db) is None
    # attempt to
    try:
        # find out what it is missing
        history.pending(server=db)
    # which must fail
    except pyre.db.exceptions.VersionError as error:
        # saying why
        assert (
            error.diagnostic == "the database records no version of the tables of readings"
        ), error
    # if it doesn't
    else:
        # the database was taken somewhere
        assert False, "a database without a version was given steps to run"
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
