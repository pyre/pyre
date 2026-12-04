#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the fields of a primary key a table declares are not optional, and neither are the
columns a derived table redeclares in their place
"""


def test():
    """
    Declare a key field by field, redeclare its column in a derived table, and check that the
    columns of the key are not optional
    """
    # access the package
    import pyre.db

    # a table of people
    class Person(pyre.db.table, id="persons"):
        """
        People
        """

        # the key
        id = pyre.db.int()
        # and the name
        name = pyre.db.str()

    # the key identifies people
    Person.pyre_primaryKey(Person.id)

    # a table of people known by their badge numbers
    class Badge(Person, id="badges"):
        """
        People with badges
        """

        # the badge number, in place of the key of the base
        id = pyre.db.str(maxlen=4)

    # the field of the declared key is not optional
    assert not Person.id.field.optional
    # and neither is the one that replaces it
    assert not Badge.id.field.optional
    # while the name is
    assert Person.name.field.optional

    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
