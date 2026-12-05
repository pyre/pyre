#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a query derived from another reads the tables of its base along with its own
"""


def test():
    """
    Derive a query that names a table of its own, and check the statement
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
        # and the product it belongs to
        product = pyre.db.int()

    # the names of the granules
    class Named(pyre.db.query, granule=Granule):
        # the name of the granule
        name = granule.name

    # and the kinds of their products, from a table of its own
    class Kinds(Named, product=Product):
        # the kind of the product
        kind = product.kind
        # of the product of each granule, through the alias of the base
        where = granule.product == product.id

    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="derived")
    # build the statement
    statement = tuple(mill.select(Kinds))
    # and check it
    assert statement == (
        "SELECT",
        "    granule.name AS name,",
        "    product.kind AS kind",
        "  FROM",
        "    granules AS granule,",
        "    products AS product",
        "  WHERE",
        "    ((granule.product) = (product.id));",
    ), statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
