# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# access the package
import contacts


# products
class Product(contacts.db.table, id="products"):
    """
    The products in the inventory
    """

    # the rows are told apart by their key
    owners = ()

    # the stock keeping unit, which identifies the product
    sku = contacts.db.int().primary()
    # the name
    name = contacts.db.str()
    # the brand
    brand = contacts.db.str()
    # and a short name, for labels
    nickname = contacts.db.str(maxlen=20)


# end of file
