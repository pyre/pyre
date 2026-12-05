#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a reference to a table holds the values of its primary key, declared after the
reference, takes its type, and names it in the statement
"""


def test():
    """
    Declare a reference to a table ahead of its key, and make the table
    """
    # access the package
    import pyre.db

    # a table of cities
    class City(pyre.db.table, id="cities"):
        # the number of the city
        id = pyre.db.int(bits=64)
        # and its name
        name = pyre.db.str()

    # a table of offices
    class Office(pyre.db.table, id="offices"):
        # the key
        id = pyre.db.int().primary()
        # and the city, by the key of its table
        city = pyre.db.reference(key=City)

    # the key of the cities, declared after the reference to it
    City.pyre_primaryKey(City.id)
    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="reference")
    # build the statement
    statement = tuple(mill.createTable(table=Office))
    # the column takes the type of the key
    assert "  city BIGINT" in statement, statement
    # and names it
    assert "    REFERENCES cities (id)" in statement, statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
