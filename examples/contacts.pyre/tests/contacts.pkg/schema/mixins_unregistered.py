#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the mixins of the schema are left out of the tables the application knows
"""


def test():
    """
    Look for each mixin among the tables of the schema of the application
    """
    # access the package
    import contacts

    # the tables the application knows
    registered = contacts.db.table.pyre_schema.tables
    # go through the mixins
    for mixin in contacts.schema.mixins:
        # none of them is among the tables
        assert mixin not in registered, mixin.pyre_name
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
