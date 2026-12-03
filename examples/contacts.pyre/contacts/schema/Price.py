# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# access the package
import contacts

# my mixin
from .Temporary import Temporary

# and the table i refer to
from .Product import Product


# what products sell for
class Price(Temporary, id="pricelist"):
    """
    The prices of products, each in effect for a while
    """

    # the prices are told apart by their product
    owners = ("product",)
    # and hold the price and its unit
    contents = ("price", "unit")

    # the product
    product = contacts.db.reference(key=Product.sku).notNull()
    # its price
    price = contacts.db.decimal(precision=7, scale=2)
    # and the unit the price is for
    unit = contacts.db.str()


# end of file
