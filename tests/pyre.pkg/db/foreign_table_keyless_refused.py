#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a foreign key to a table without a primary key fires a firewall when its table is
made
"""


def test():
    """
    Declare a reference to a table without a key, and check that making the table refuses it
    """
    # access the package
    import pyre.db

    # a table of people, without a key
    class Person(pyre.db.table, id="people"):
        # the name
        name = pyre.db.str()

    # a table of calls
    class Call(pyre.db.table, id="calls"):
        # the key
        id = pyre.db.int().primary()
        # and the name of the caller
        name = pyre.db.str()

    # which refer to a person by the key of their table
    Call.pyre_foreignKey(field=Call.name, foreign=Person)

    # get the journal
    import journal

    # the refusal is expected, so its report goes nowhere
    journal.firewall("pyre.db").device = journal.trash()

    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="foreign")
    # attempt to
    try:
        # build the statement that makes the table
        tuple(mill.createTable(table=Call))
    # which must fail
    except journal.FirewallError as error:
        # with a report that says the table has no key
        assert "which has no primary key" in "\n".join(error.page), error.page
    # if it doesn't
    else:
        # the table was made
        assert False, "the table was made"
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
