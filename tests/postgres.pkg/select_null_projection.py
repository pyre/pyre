#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Verify that postgres hands back the outcome of a test for NULL as a truth
"""


def test():
    """
    Select whether each thing has a name
    """
    # access the package
    import pyre.db

    # a table of things, some without a name or a size
    class Thing(pyre.db.table, id="pyre_null_projection"):
        """
        Things, named and measured or not
        """

        # the key
        id = pyre.db.int().primary()
        # the name
        name = pyre.db.str()
        # and the size
        size = pyre.db.int()

    # whether each thing is nameless
    class Selected(pyre.db.query, thing=Thing):
        """
        Whether each thing has a name
        """

        # the key
        id = thing.id
        # and whether the thing is nameless
        nameless = pyre.db.isNull(thing.name)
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
            "INSERT INTO pyre_null_projection (id, name, size) "
            "VALUES (1, 'x', NULL), (2, NULL, NULL), (3, NULL, 5), (4, 'z', 7)"
        )
        # the outcomes hold for the nameless things
        found = [(row.id, row.nameless) for row in db.select(Selected)]
        # so check
        assert found == [(1, False), (2, True), (3, True), (4, False)], found
        # and they are truths rather than text
        assert all(type(nameless) is bool for key, nameless in found), found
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
