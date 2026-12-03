#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Verify that sqlite selects the rows that satisfy two tests for NULL
"""


def test():
    """
    Select the things without a name and without a size
    """
    # access the package
    import pyre.db

    # a table of things, some without a name or a size
    class Thing(pyre.db.table, id="things"):
        """
        Things, named and measured or not
        """

        # the key
        id = pyre.db.int().primary()
        # the name
        name = pyre.db.str()
        # and the size
        size = pyre.db.int()

    # the things that are neither named nor measured
    class Selected(pyre.db.query, thing=Thing):
        """
        The things nobody named or measured
        """

        # the key
        id = thing.id
        # the restriction
        where = pyre.db.isNull(thing.name) & pyre.db.isNull(thing.size)
        # in the order of the keys
        order = (id,)

    # connect to a database in memory
    db = pyre.db.sqlite(name="null_conjunction").attach()
    # make the table
    db.createTable(Thing)
    # with a thing that has a name but no size, one with neither, one with a size but no name,
    # and one with both
    db.execute(
        "INSERT INTO things (id, name, size) "
        "VALUES (1, 'x', NULL), (2, NULL, NULL), (3, NULL, 5), (4, 'z', 7)"
    )
    # only the thing with neither qualifies
    found = [row.id for row in db.select(Selected)]
    # so check
    assert found == [2], found
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
