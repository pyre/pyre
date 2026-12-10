#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the tables derived from mixins with indexes have those indexes, each under the name
of its own table
"""


def test():
    """
    Make every table of the schema in a database in memory, and ask sqlite which indexes it
    holds
    """
    # access the package
    import contacts

    # the tables involved
    schema = contacts.schema
    # connect to a database in memory
    db = contacts.db.sqlite(name="inherited_indexes").attach()
    # make each table, after the ones it refers to, with its indexes
    for table in schema.tables:
        # in the database
        db.createTable(table)
    # ask sqlite for the names of the indexes it was asked to make, leaving out the ones it
    # makes on its own to enforce the keys
    cursor = db.execute("SELECT name FROM sqlite_master WHERE type = 'index' AND sql IS NOT NULL;")
    # collect them
    names = {name for (name,) in cursor.fetchall()}

    # the indexes each mixin contributes, by the fields they cover
    contributions = {
        schema.Temporary: "effective_until",
        schema.Email: "email",
        schema.PhoneNumber: "number",
        schema.URL: "url",
    }
    # the names of the indexes the tables inherit
    expected = {
        f"{table.pyre_name}_{fields}_index"
        # from each mixin
        for mixin, fields in contributions.items()
        # to each table derived from it
        for table in schema.tables
        if issubclass(table, mixin)
    }
    # along with the one the people declare on their own, which finds them by their name
    expected.add("people_name_index")
    # are the indexes of the database
    assert names == expected, names ^ expected
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
