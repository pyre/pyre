#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the rows of a csv source that lacks the column of a field that refuses {NULL} and has
no default are read, and refused by the server when written
"""


def test():
    """
    Read a row from a source without the column of a name that refuses {NULL}, write it, and
    check that the server refuses it
    """
    # externals
    import io

    # access the package
    import pyre.db
    import pyre.records

    # a table of pets
    class Pet(pyre.db.table, id="pets"):
        """
        Pets
        """

        # the key
        id = pyre.db.int().primary()
        # and the name, which every pet has
        name = pyre.db.str().notNull()

    # a source without a column for the name
    source = io.StringIO("id\n1\n")
    # make a reader
    csv = pyre.records.csv()
    # read the source, which the reader accepts
    (record,) = csv.immutable(layout=Pet, stream=source)

    # connect to a database in memory
    db = pyre.db.sqlite(name="csv_absent_refused").attach()
    # make the table
    db.createTable(Pet)
    # attempt to
    try:
        # write the row
        db.insert(record)
    # which the server refuses
    except pyre.db.exceptions.IntegrityError as error:
        # because the name has no value
        assert error.code == "SQLITE_CONSTRAINT_NOTNULL", error.code
    # anything else
    else:
        # is a failure
        assert False, "the row without a name was not refused"
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
