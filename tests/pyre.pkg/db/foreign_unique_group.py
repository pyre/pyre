#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a foreign key may refer to a unique group of another table
"""


def test():
    """
    Declare a reference to a unique group, and check the declaration of the table
    """
    # access the package
    import pyre.db

    # a table of people
    class Person(pyre.db.table, id="people"):
        # the key
        id = pyre.db.int().primary()
        # the name
        name = pyre.db.str()
        # and the phone
        phone = pyre.db.str()

    # whose name and phone are unique together
    Person.pyre_unique(Person.name, Person.phone)

    # a table of calls
    class Call(pyre.db.table, id="calls"):
        # the key
        id = pyre.db.int().primary()
        # the name of the caller
        name = pyre.db.str()
        # and the phone
        phone = pyre.db.str()

    # which refer to a person by name and phone
    Call.pyre_foreignKey(field=(Call.name, Call.phone), foreign=(Person.name, Person.phone))
    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="foreign")
    # build the statement
    statement = tuple(mill.createTable(table=Call))
    # it declares the reference
    assert "  FOREIGN KEY (name, phone) REFERENCES people (name, phone)" in statement, statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
