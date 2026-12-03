#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Verify that postgres selects the rows that satisfy a comparison or a test for NULL
"""


def test():
    """
    Select the things of one key or of unknown size
    """
    # access the package
    import pyre.db

    # a table of things, some without a name or a size
    class Thing(pyre.db.table, id="pyre_null_disjunction"):
        """
        Things, named and measured or not
        """

        # the key
        id = pyre.db.int().primary()
        # the name
        name = pyre.db.str()
        # and the size
        size = pyre.db.int()

    # the third thing, and the ones of unknown size
    class Selected(pyre.db.query, thing=Thing):
        """
        The third thing, and the things nobody measured
        """

        # the key
        id = thing.id
        # the restriction
        where = (thing.id == 3) | pyre.db.isNull(thing.size)
        # in the order of the keys
        order = (id,)

    # connect
    db = pyre.db.postgres(name="queries").attach()
    # in a transaction that leaves nothing behind
    db.execute("BEGIN")
    # carefully
    try:
        # make the table
        db.createTable(Thing)
        # with a thing that has a name but no size, one with neither, one with a size but no name,
        # and one with both
        db.execute(
            "INSERT INTO pyre_null_disjunction (id, name, size) "
            "VALUES (1, 'x', NULL), (2, NULL, NULL), (3, NULL, 5), (4, 'z', 7)"
        )
        # the third thing, and the two nobody measured, qualify
        found = [row.id for row in db.select(Selected)]
        # so check
        assert found == [1, 2, 3], found
    # either way
    finally:
        # leave nothing behind
        db.execute("ROLLBACK")
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
