#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a step that fails leaves the tables of a database at the version before it, with none of
its operations made, and the steps before it in place
"""


def test():
    """
    Migrate the readings through a step that succeeds and one whose last operation fails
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

    # the readings, as the second step declares them: with their attempts
    class Attempts(pyre.db.table, id="harvests"):
        """
        Readings, with their attempts
        """

        # how many times a reading was made
        attempts = pyre.db.int(default=0).notNull()

    # and as the third declares them: by kind
    class Kinds(pyre.db.table, id="harvests"):
        """
        Readings, by kind
        """

        # what a reading covers
        kind = pyre.db.str().notNull()

    # their history: the second version counts the attempts, and the third renames the units and
    # then runs a statement that fails
    history = pyre.db.migrations.history(
        name="readings",
        tables=[Harvest],
        steps={
            2: [pyre.db.migrations.addColumn(table=Attempts, field=Attempts.attempts)],
            3: [
                pyre.db.migrations.renameColumn(table=Kinds, name="unit", field=Kinds.kind),
                pyre.db.migrations.statement(sql="SELECT missing FROM nowhere"),
            ],
        },
    )
    # connect to a database in memory
    db = pyre.db.sqlite(name="migrations_failed").attach()
    # make the table as it first was
    db.createTable(Harvest)
    # and record its version
    history.stamp(server=db, version=1)
    # attempt to
    try:
        # migrate it
        history.migrate(server=db)
    # which must fail in the third step
    except pyre.db.exceptions.ProgrammingError:
        # as it should
        pass
    # if it doesn't
    else:
        # the statement ran
        assert False, "a statement about a table that does not exist ran"
    # the database is at the second version
    assert history.recorded(server=db) == 2
    # with the attempts of the second step, and the units the third would have renamed
    columns = [row[1] for row in db.execute("PRAGMA table_info(harvests)").fetchall()]
    # as they were before it
    assert columns == ["source", "unit", "attempts"], columns
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
