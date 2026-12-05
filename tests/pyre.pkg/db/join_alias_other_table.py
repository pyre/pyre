#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a join of an alias is refused when the query names another table under that alias
"""


def test():
    """
    Join the alias of the suppliers that another query declares to a query whose alias of that
    name is the products, and check the mill refuses it
    """
    # access the package
    import pyre.db

    # a table of products
    class Product(pyre.db.table, id="products"):
        # the key
        id = pyre.db.int()
        # and the kind
        kind = pyre.db.str()

    # a table of suppliers
    class Supplier(pyre.db.table, id="suppliers"):
        # the key
        id = pyre.db.int()
        # and the kind
        kind = pyre.db.str()

    # a table of granules
    class Granule(pyre.db.table, id="granules"):
        # the name
        name = pyre.db.str()
        # and the product it belongs to, if any
        product = pyre.db.int()

    # the kinds of the suppliers, under the alias the products get below
    class Supplies(pyre.db.query, product=Supplier):
        # the kind of the supplier
        kind = product.kind

    # and the journal
    import journal

    # the refusal is expected, so its report goes nowhere
    journal.firewall("pyre.db").device = journal.trash()

    # the granules, with a join of the alias of the suppliers
    class Kinds(pyre.db.query, granule=Granule, product=Product):
        # the name of the granule
        name = granule.name
        # matched on the suppliers, under the alias of the products
        joins = pyre.db.join(Supplies.product, on=granule.product == product.id)

    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="joins")
    # attempt to
    try:
        # build the statement
        statement = tuple(mill.select(Kinds))
    # which must fail
    except journal.FirewallError as error:
        # whose report names the query
        assert "'Kinds'" in "\n".join(error.page), error.page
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
