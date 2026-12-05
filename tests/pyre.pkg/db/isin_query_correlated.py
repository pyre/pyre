#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a query nested in another may use the tables of the query around it, through its
aliases
"""


def test():
    """
    Select the granules whose product is of their own kind, and check the statement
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

    # the names of the granules
    class Named(pyre.db.query, granule=Granule):
        # the name of the granule
        name = granule.name

    # the keys of the products of the kind of a granule of the query around it
    class Matching(pyre.db.query, product=Product):
        # the key
        id = product.id
        # of the products of the kind of the granule
        where = product.kind == Named.granule.kind

    # the names of the granules whose product is of their kind
    class Consistent(Named):
        # among the granules of the matching products
        where = pyre.db.isIn(granule.product, Matching)

    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="subqueries")
    # build the statement
    statement = tuple(mill.select(Consistent))
    # and check it
    assert statement == (
        "SELECT",
        "    granule.name AS name",
        "  FROM",
        "    granules AS granule",
        "  WHERE",
        "    (granule.product IN (SELECT product.id AS id FROM products AS product"
        " WHERE ((product.kind) = (granule.kind))));",
    ), statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
