#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that every table of the schema can be made in a sqlite database, and that the mixins are
not among them
"""


def test():
    """
    Make the tables in a database in memory, and ask sqlite which tables it holds
    """
    # access the package
    import contacts

    # connect to a database in memory
    db = contacts.db.sqlite(name="create_tables").attach()
    # make each table, after the ones it refers to
    for table in contacts.schema.tables:
        # in the database
        db.createTable(table)
    # ask sqlite for the names of its tables
    cursor = db.execute("SELECT name FROM sqlite_master WHERE type = 'table';")
    # collect them
    names = {name for (name,) in cursor.fetchall()}
    # they are the names of the tables of the schema, so no mixin has a table of its own
    assert names == {table.pyre_name for table in contacts.schema.tables}, names
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
