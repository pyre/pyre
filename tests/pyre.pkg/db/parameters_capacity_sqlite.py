#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Verify that one insert into a sqlite database puts in more values than its connection lets a
statement carry, and that they all arrive
"""


def test():
    """
    Lower the number of values a statement may carry, and insert more than that
    """
    # support
    import sqlite3

    # access the package
    import pyre.db

    # a table of cats
    class Cat(pyre.db.table, id="cats"):
        """
        Cats
        """

        # the name
        name = pyre.db.str()
        # and the lives left
        lives = pyre.db.int()

    # connect to a database in memory
    db = pyre.db.sqlite(name="pets").attach()
    # let its statements carry at most four values
    db.connection.setlimit(sqlite3.SQLITE_LIMIT_VARIABLE_NUMBER, 4)
    # make the table
    db.createTable(Cat)
    # put in five cats of two values each, at once
    db.insert(*(Cat.pyre_immutable(name=f"cat {index}", lives=index) for index in range(5)))
    # they are all there
    assert sorted((row.name, row.lives) for row in db.select(Cat)) == [
        (f"cat {index}", index) for index in range(5)
    ]
    # let go
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
