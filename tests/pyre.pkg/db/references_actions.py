#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a column marked with {references} takes the actions of its reference by chained
markers
"""


def test():
    """
    Mark the actions of a reference by chaining, and make the table
    """
    # access the package
    import pyre.db

    # a table of cities
    class City(pyre.db.table, id="cities"):
        # the key
        id = pyre.db.int().primary()

    # a table of offices
    class Office(pyre.db.table, id="offices"):
        # the key
        id = pyre.db.int().primary()
        # and the city, with the actions taken when it changes
        city = (
            pyre.db.int()
            .references(key=City.id)
            .onDelete(pyre.db.cascade)
            .onUpdate(pyre.db.restrict)
        )

    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="references")
    # build the statement
    statement = tuple(mill.createTable(table=Office))
    # it declares the reference
    assert "    REFERENCES cities (id)" in statement, statement
    # the action on a change of key
    assert "      ON UPDATE RESTRICT" in statement, statement
    # and the one on a removal
    assert "      ON DELETE CASCADE" in statement, statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
