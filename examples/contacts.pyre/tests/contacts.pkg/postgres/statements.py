#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the statements that make the schema, written in the dialect of postgres, make every
table once, and none for the mixins
"""


def test():
    """
    Write the statements that make every table to a file, and find the tables it makes
    """
    # access the package
    import contacts

    # the file the statements go to, named after this driver and kept for inspection
    path = "statements.sql"
    # make a mill that speaks the dialect of postgres
    mill = contacts.db.backends.postgres.mill(name="statements_mill")
    # and a server that writes its statements there
    db = contacts.db.backup(name="statements", stream=path, sql=mill).attach()
    # write the statements that make each table, after the ones it refers to
    for table in contacts.schema.tables:
        # with its indexes
        db.createTable(table)
    # make sure everything is on disk
    db.stream.close()

    # the opening of the statements that make tables
    opening = "CREATE TABLE "
    # read what was written
    with open(path) as stream:
        # and collect the names of the tables it makes, in order
        names = [line.removeprefix(opening).strip() for line in stream if line.startswith(opening)]
    # they are the tables of the schema, each once, in the order they were made
    assert names == [table.pyre_name for table in contacts.schema.tables], names
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
