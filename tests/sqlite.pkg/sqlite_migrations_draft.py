#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the step a history drafts for a sqlite database runs as it is written and leaves the
tables as their declarations make them, and that it asks for a review of a column that may have been
renamed
"""


def test():
    """
    Hold the readings as they were, draft the step to their declarations, run it, and compare again
    """
    # access the package
    import pyre.db

    # the readings, as the database holds them
    class Held(pyre.db.table, id="harvests"):
        """
        Readings, with their states
        """

        # the archive
        source = pyre.db.str().notNull()
        # what a reading covers
        unit = pyre.db.str().notNull()
        # and how it ended
        state = pyre.db.str()

    # they are found by how they ended
    Held.pyre_index(Held.state)

    # the readings, as they are declared now
    class Harvest(pyre.db.table, id="harvests"):
        """
        Readings, with their attempts
        """

        # the archive
        source = pyre.db.str().notNull()
        # what a reading covers
        unit = pyre.db.str().notNull()
        # and how many times it was read
        attempts = pyre.db.int(default=0).notNull()

    # each unit of an archive is read once
    Harvest.pyre_unique(Harvest.source, Harvest.unit)

    # and the archives, which the database does not hold
    class Archive(pyre.db.table, id="archives"):
        """
        Archives
        """

        # the name
        name = pyre.db.str().primary()

    # their history, as the declarations stand
    current = pyre.db.migrations.history(name="readings", tables=[Archive, Harvest])
    # connect to a database in memory
    db = pyre.db.sqlite(name="migrations_draft").attach()
    # make the readings as the database holds them
    db.createTable(Held)
    # with a reading
    db.insert(Held.pyre_immutable(source="ops", unit="rslc", state="listed"))
    # and record their first version
    current.stamp(server=db, version=1)
    # draft the step to the declarations
    text = current.draft(server=db)
    # it asks whether the states became the attempts
    assert "review: if state became attempts" in text, text
    # a place for what the module declares
    module = {}
    # which runs it
    exec(compile(text, "v2", "exec"), module)
    # the history, with the drafted step
    history = pyre.db.migrations.history(
        name="readings", tables=[Archive, Harvest], steps={2: module["operations"]}
    )
    # migrate the database
    assert history.migrate(server=db) == (2,)
    # it no longer differs from the declarations
    assert history.differences(server=db) == [], history.differences(server=db)
    # and the reading is still there, with its attempts
    rows = db.execute("SELECT source, unit, attempts FROM harvests").fetchall()
    # counted from zero
    assert rows == [("ops", "rslc", 0)], rows
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
