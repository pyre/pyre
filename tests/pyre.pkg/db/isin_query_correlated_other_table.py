#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a query nested in another is refused a table that the query around it names under the
same alias, but which is another table
"""


def test():
    """
    Nest a query that uses an alias of the archives in a query whose alias of that name is the
    granules, and check the mill refuses it
    """
    # access the package
    import pyre.db

    # a table of products
    class Product(pyre.db.table, id="products"):
        # the key
        id = pyre.db.int()
        # and the kind
        kind = pyre.db.str()

    # a table of granules
    class Granule(pyre.db.table, id="granules"):
        # the name
        name = pyre.db.str()
        # the product it belongs to
        product = pyre.db.int()
        # and its kind
        kind = pyre.db.str()

    # a table of archived granules
    class Archive(pyre.db.table, id="archives"):
        # the name
        name = pyre.db.str()
        # and its kind
        kind = pyre.db.str()

    # the names of the archived granules, under the alias the granules get below
    class Archived(pyre.db.query, granule=Archive):
        # the name of the archived granule
        name = granule.name

    # the keys of the products of the kind of an archived granule
    class Matching(pyre.db.query, product=Product):
        # the key
        id = product.id
        # of the products of the kind of the archived granule
        where = product.kind == Archived.granule.kind

    # and the journal
    import journal

    # the refusal is expected, so its report goes nowhere
    journal.firewall("pyre.db").device = journal.trash()

    # the names of the granules, around a query that needs the archives
    class Consistent(pyre.db.query, granule=Granule):
        # the name of the granule
        name = granule.name
        # among the granules of the matching products
        where = pyre.db.isIn(granule.product, Matching)

    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="subqueries")
    # attempt to
    try:
        # build the statement
        statement = tuple(mill.select(Consistent))
    # which must fail
    except journal.FirewallError as error:
        # whose report names the nested query
        assert "'Matching'" in "\n".join(error.page), error.page
    # if it doesn't
    else:
        # the statement was built anyway
        assert False, statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
