#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a reference to a table converts its values to the type of the primary key of that
table
"""


def test():
    """
    Build an office from the text of the key of its city, and check the value it holds
    """
    # access the package
    import pyre.db

    # a table of cities, whose keys are integers
    class City(pyre.db.table, id="cities"):
        # the key
        id = pyre.db.int().primary()

    # and their offices
    class Office(pyre.db.table, id="offices"):
        # the key
        id = pyre.db.int().primary()
        # and the city, by the key of its table
        city = pyre.db.reference(key=City)

    # an office whose city is given as text, as a file holds it
    office = Office.pyre_immutable(id="1", city="7")
    # holds the key of the city as an integer
    assert office.city == 7 and type(office.city) is int, office.city
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
