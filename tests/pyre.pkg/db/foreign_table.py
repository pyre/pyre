#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a foreign key to a table refers to its primary key, field by field, declared after
the reference
"""


def test():
    """
    Declare a reference to a table ahead of its key of two fields, and make the table
    """
    # access the package
    import pyre.db

    # a table of people
    class Person(pyre.db.table, id="people"):
        # the name
        name = pyre.db.str()
        # and the phone
        phone = pyre.db.str()

    # a table of calls
    class Call(pyre.db.table, id="calls"):
        # the key
        id = pyre.db.int().primary()
        # the name of the caller
        name = pyre.db.str()
        # and the phone
        phone = pyre.db.str()

    # which refer to a person by the key of their table
    Call.pyre_foreignKey(field=(Call.name, Call.phone), foreign=Person)
    # whose key is the name
    Person.pyre_primaryKey(Person.name)
    # and the phone
    Person.pyre_primaryKey(Person.phone)
    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="foreign")
    # build the statement
    statement = tuple(mill.createTable(table=Call))
    # it names the fields of the key, in order
    assert "  FOREIGN KEY (name, phone) REFERENCES people (name, phone)" in statement, statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
