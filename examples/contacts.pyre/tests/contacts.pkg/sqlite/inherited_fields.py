#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a table derived from mixins has their columns, ahead of its own and in the order of
its ancestry
"""


def test():
    """
    Make the table of the email addresses of people, and ask sqlite for its columns
    """
    # access the package
    import contacts

    # the tables involved
    schema = contacts.schema
    # connect to a database in memory
    db = contacts.db.sqlite(name="inherited_fields").attach()
    # make the table of people, which the addresses refer to
    db.createTable(schema.Person)
    # and the table of their addresses
    db.createTable(schema.PersonalEmail)
    # ask sqlite for the columns of the addresses
    cursor = db.execute("PRAGMA table_info(personal_email);")
    # collect their names, in order
    names = [row[1] for row in cursor.fetchall()]
    # the period comes from {Temporary}, the key and the address from {Email}, and the person
    # from the table itself
    assert names == ["effective", "until", "id", "email", "person"], names
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
