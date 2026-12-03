#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the tables derived from the mixins are among the tables the application knows
"""


def test():
    """
    Look for each table of the contact manager among the tables of the schema of the
    application
    """
    # access the package
    import contacts

    # the tables the application knows
    registered = contacts.db.table.pyre_schema.tables
    # go through the tables of the contact manager
    for table in contacts.schema.tables:
        # each one is among them
        assert table in registered, table.pyre_name
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
