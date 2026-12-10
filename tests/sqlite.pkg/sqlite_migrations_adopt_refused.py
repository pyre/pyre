#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a history refuses to adopt a database whose tables differ from their declarations
"""


def test():
    """
    Make the readings without their index, and attempt to adopt them
    """
    # access the package
    import pyre.db

    # the readings
    class Harvest(pyre.db.table, id="harvests"):
        """
        Readings
        """

        # the archive
        source = pyre.db.str().notNull()
        # what a reading covers
        unit = pyre.db.str().notNull()
        # and how many times it was read
        attempts = pyre.db.int(default=0)

    # each unit of an archive is read once
    Harvest.pyre_unique(Harvest.source, Harvest.unit)
    # and the readings are found by their attempts
    Harvest.pyre_index(Harvest.attempts)

    # their history, at its second version
    history = pyre.db.migrations.history(
        name="readings", tables=[Harvest], steps={2: [pyre.db.migrations.statement(sql="SELECT 1")]}
    )
    # connect to a database in memory
    db = pyre.db.sqlite(name="migrations_adopt_refused").attach()

    # make the readings without their index
    db.createTable(Harvest, indexes=False)
    # attempt to
    try:
        # adopt them
        history.adopt(server=db)
    # which must fail
    except pyre.db.exceptions.VersionError as error:
        # saying why
        assert error.diagnostic == (
            "the tables of readings in the database differ from their declarations in 1 way"
        ), error.diagnostic
    # if it doesn't
    else:
        # the database was adopted
        assert False, "a database that differs from its declarations was adopted"
    # and it records no version
    assert history.recorded(server=db) is None
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
