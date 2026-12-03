#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a table derived from a mixin with a primary key refuses two rows with the same key
"""


def test():
    """
    Add two email addresses of a person under the same key, and check that the second one is
    refused
    """
    # support
    import datetime

    # access the package
    import contacts

    # the tables involved
    schema = contacts.schema
    # connect to a database in memory
    db = contacts.db.sqlite(name="inherited_keys").attach()
    # make the table of people
    db.createTable(schema.Person)
    # and the table of their addresses, whose key comes from {Email}
    db.createTable(schema.PersonalEmail)
    # add a person
    db.insert(schema.Person.pyre_immutable(id="aldo", name="Aldo Brenner"))
    # and an address, under a key of its own rather than one the server assigns
    db.insert(
        schema.PersonalEmail.pyre_immutable(
            effective=datetime.date(2021, 3, 1),
            id=1,
            email="aldo@example.com",
            person="aldo",
        ),
        generated="keep",
    )
    # a second address under the same key
    duplicate = schema.PersonalEmail.pyre_immutable(
        effective=datetime.date(2021, 4, 1),
        id=1,
        email="aldo@example.org",
        person="aldo",
    )
    # is refused
    try:
        # by the primary key of the table
        db.insert(duplicate, generated="keep")
    # with a violated constraint
    except contacts.db.exceptions.IntegrityError as error:
        # which sqlite names
        assert error.code == "SQLITE_CONSTRAINT_PRIMARYKEY", error.code
    # an insert that succeeds
    else:
        # means the table has no key
        assert False, "the second address was accepted"
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
