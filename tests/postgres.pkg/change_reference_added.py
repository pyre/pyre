#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a reference added to a table that exists refuses a row that refers to nothing
"""


def test():
    """
    Make the readings refer to their archives, and insert a reading of an archive that does not
    exist
    """
    # access the package
    import pyre.db

    # and its exceptions
    from pyre.db import exceptions

    # the archives
    class Archive(pyre.db.table, id="pyre_change_archives"):
        """
        Archives
        """

        # the name
        name = pyre.db.str().primary()

    # the readings
    class Harvest(pyre.db.table, id="pyre_change_references"):
        """
        Readings
        """

        # the archive
        source = pyre.db.str().notNull()
        # and what a reading covers
        unit = pyre.db.str().notNull()

    # connect
    db = pyre.db.postgres(name="change_reference_added").attach()
    # in a transaction that leaves nothing behind
    db.execute("BEGIN")
    # carefully
    try:
        # make the table of the archives
        db.createTable(Archive)
        # and the one of the readings
        db.createTable(Harvest)
        # make the readings refer to their archives
        db.addReference(
            table=Harvest,
            fields=(Harvest.source,),
            referred=Archive,
            targets=(Archive.name,),
            name="archive",
        )
        # attempt to
        try:
            # record a reading of an archive that does not exist
            db.insert(Harvest.pyre_immutable(source="ops", unit="rslc"))
        # which must fail
        except exceptions.IntegrityError as error:
            # naming the reference
            assert error.constraint == "archive", error.constraint
        # if it doesn't
        else:
            # the reference was not added
            assert False, "a reading of an archive that does not exist was accepted"
    # either way
    finally:
        # leave nothing behind
        db.execute("ROLLBACK")
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
