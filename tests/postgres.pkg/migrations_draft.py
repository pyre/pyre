#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the step a history drafts for a postgres database runs as it is written and leaves the
tables as their declarations make them, with statements for the reference and the check, and a named
unique group replaced
"""


def test():
    """
    Hold the readings as they were, draft the step to their declarations, run it, and compare again
    """
    # access the package
    import pyre.db

    # the readings, as the database holds them
    class Held(pyre.db.table, id="pyre_draft_harvests"):
        """
        Readings, with their states
        """

        # the archive
        source = pyre.db.str().notNull()
        # what a reading covers
        unit = pyre.db.str().notNull()
        # and how it ended
        state = pyre.db.str()

    # each unit of an archive is read once
    Held.pyre_unique(Held.source, Held.unit, name="pyre_draft_units")
    # and the readings are found by how they ended
    Held.pyre_index(Held.state)

    # the archives, which the database does not hold
    class Archive(pyre.db.table, id="pyre_draft_archives"):
        """
        Archives
        """

        # the name
        name = pyre.db.str().primary()

    # the readings, as they are declared now
    class Harvest(pyre.db.table, id="pyre_draft_harvests"):
        """
        Readings, with their attempts
        """

        # the archive
        source = pyre.db.str().notNull()
        # what a reading covers
        unit = pyre.db.str().notNull()
        # and how many times it was read
        attempts = pyre.db.int(default=0).notNull()

    # each unit of an archive is read once for each count of attempts
    Harvest.pyre_unique(Harvest.source, Harvest.unit, Harvest.attempts)
    # the readings belong to their archives
    Harvest.pyre_foreignKey(field=Harvest.source, foreign=Archive.name)
    # and the attempts are counted from zero
    Harvest.pyre_check(Harvest.attempts >= 0, name="pyre_draft_counted")

    # their history, as the declarations stand
    current = pyre.db.migrations.history(name="pyre_draft", tables=[Archive, Harvest])

    # the exception that ends the block, which takes everything with it
    class Stop(Exception):
        """
        Exception raised to end the transaction block
        """

    # connect
    db = pyre.db.postgres(name="migrations_draft").attach()
    # the ways the database differs after the drafted step
    left = None
    # carefully
    try:
        # in a transaction block
        with db:
            # make the readings as the database holds them
            db.createTable(Held)
            # and record their first version
            current.stamp(server=db, version=1)
            # draft the step to the declarations
            text = current.draft(server=db)
            # a place for what the module declares
            module = {}
            # which runs it
            exec(compile(text, "v2", "exec"), module)
            # the history, with the drafted step
            history = pyre.db.migrations.history(
                name="pyre_draft", tables=[Archive, Harvest], steps={2: module["operations"]}
            )
            # migrate the database
            history.migrate(server=db)
            # compare it again
            left = history.differences(server=db)
            # and end the block, which rolls back everything
            raise Stop()
    # the end of the block
    except Stop:
        # leaves nothing behind
        pass
    # the database no longer differs from the declarations
    assert left == [], left
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
