#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that sqlite selects the rows whose field is among the rows of a query that uses the tables
of the query around it
"""


def test():
    """
    Store two products and their granules, and select the granules whose product is of their own
    kind
    """
    # access the package
    import pyre.db

    # a table of products
    class Product(pyre.db.table, id="products"):
        """
        Products
        """

        # the key
        id = pyre.db.int()
        # and the kind
        kind = pyre.db.str()

    # a table of granules
    class Granule(pyre.db.table, id="granules"):
        """
        Granules
        """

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

    # connect
    db = pyre.db.sqlite(name="isin_query_correlated").attach()
    # make the table of products
    db.createTable(Product)
    # and the table of granules
    db.createTable(Granule)
    # two products of different kinds
    db.insert(
        Product.pyre_immutable(id=1, kind="RSLC"),
        Product.pyre_immutable(id=2, kind="GCOV"),
    )
    # and a granule of each, both claiming the kind of the first
    db.insert(
        Granule.pyre_immutable(name="a", product=1, kind="RSLC"),
        Granule.pyre_immutable(name="b", product=2, kind="RSLC"),
    )
    # select the granules whose product is of their kind
    names = [row.name for row in db.select(Consistent)]
    # which is the granule of the first product
    assert names == ["a"], names
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
