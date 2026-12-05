#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a query that uses the tables of another is refused when it is nested in a query that
does not name them
"""


def test():
    """
    Nest a query that uses the alias of the granules in a query of the products, and check the
    mill refuses it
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
        # and its kind
        kind = pyre.db.str()

    # the names of the granules
    class Named(pyre.db.query, granule=Granule):
        # the name of the granule
        name = granule.name

    # the keys of the products of the kind of a granule
    class Matching(pyre.db.query, product=Product):
        # the key
        id = product.id
        # of the products of the kind of the granule
        where = product.kind == Named.granule.kind

    # and the journal
    import journal

    # the refusal is expected, so its report goes nowhere
    journal.firewall("pyre.db").device = journal.trash()

    # the kinds of the products, around a query that needs a granule
    class Kinds(pyre.db.query, item=Product):
        # the kind of the product
        kind = item.kind
        # among the matching products
        where = pyre.db.isIn(item.id, Matching)

    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="subqueries")
    # attempt to
    try:
        # build the statement
        statement = tuple(mill.select(Kinds))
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
