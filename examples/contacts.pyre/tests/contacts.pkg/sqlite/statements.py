#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the statements that make the schema, written in the dialect of sqlite, are accepted
by sqlite as they are
"""


def test():
    """
    Write the statements that make every table to a file, run the file in a database in memory,
    and ask sqlite which tables it holds
    """
    # support
    import sqlite3

    # access the package
    import contacts

    # the file the statements go to, named after this driver and kept for inspection
    path = "statements.sql"
    # make a mill that speaks the dialect of sqlite
    mill = contacts.db.backends.sqlite.mill(name="statements_mill")
    # and a server that writes its statements there
    db = contacts.db.backup(name="statements", stream=path, sql=mill).attach()
    # write the statements that make each table, after the ones it refers to
    for table in contacts.schema.tables:
        # with its indexes
        db.createTable(table)
    # make sure everything is on disk
    db.stream.close()

    # read what was written
    with open(path) as stream:
        # all of it
        statements = stream.read()
    # open a database in memory
    connection = sqlite3.connect(":memory:")
    # run the statements
    connection.executescript(statements)
    # ask for the names of the tables
    cursor = connection.execute("SELECT name FROM sqlite_master WHERE type = 'table';")
    # collect them
    names = {name for (name,) in cursor.fetchall()}
    # they are the tables of the schema
    assert names == {table.pyre_name for table in contacts.schema.tables}, names
    # close the database
    connection.close()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
