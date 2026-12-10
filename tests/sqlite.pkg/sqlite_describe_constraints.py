#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that sqlite describes the keys and the references of a table it holds, without names, which it
does not keep
"""


def test():
    """
    Make a table of readings with a key, a unique group and a reference, and describe its
    constraints
    """
    # access the package
    import pyre.db

    # the archives
    class Archive(pyre.db.table, id="archives"):
        """
        Archives
        """

        # the name
        name = pyre.db.str().primary()

    # the readings
    class Harvest(pyre.db.table, id="harvests"):
        """
        Readings
        """

        # the key
        id = pyre.db.int().primary()
        # the archive
        source = pyre.db.str().notNull()
        # what a reading covers
        unit = pyre.db.str().notNull()
        # and how many times it was read
        attempts = pyre.db.int(default=0)

    # each unit of an archive is read once
    Harvest.pyre_unique(Harvest.source, Harvest.unit)
    # the readings of an archive go with it
    Harvest.pyre_foreignKey(field=Harvest.source, foreign=Archive.name, onDelete="CASCADE")
    # the attempts are counted from zero
    Harvest.pyre_check(Harvest.attempts >= 0, name="counted")
    # and the readings are found by their attempts, when they have some
    Harvest.pyre_index(Harvest.attempts, where=Harvest.attempts > 0)

    # connect to a database in memory
    db = pyre.db.sqlite(name="describe_constraints").attach()
    # make the table of the archives
    db.createTable(Archive)
    # and the one of the readings
    db.createTable(Harvest)
    # describe the readings
    layout = db.describe(Harvest)

    # the constraints
    constraints = [
        (constraint.name, constraint.kind, constraint.columns, constraint.definition)
        for constraint in layout.constraints
    ]
    # are the keys and the reference the table declares; sqlite keeps its checks only in the
    # statement that made the table
    assert constraints == [
        (
            None,
            "foreign",
            ("source",),
            "FOREIGN KEY (source) REFERENCES archives (name) ON UPDATE NO ACTION ON DELETE CASCADE",
        ),
        (None, "primary", ("id",), "PRIMARY KEY (id)"),
        (None, "unique", ("source", "unit"), "UNIQUE (source, unit)"),
    ], constraints

    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
