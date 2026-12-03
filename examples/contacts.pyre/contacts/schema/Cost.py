# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# access the package
import contacts

# my mixin
from .Temporary import Temporary

# and the tables i refer to
from .Company import Company
from .Product import Product


# what products cost
class Cost(Temporary, id="costlist"):
    """
    What suppliers charge for products, each cost in effect for a while
    """

    # the costs are told apart by the product and its supplier
    owners = ("product", "supplier")
    # and hold the terms of the supplier
    contents = ("sku", "cost", "unit", "quantum", "threshold")

    # the product
    product = contacts.db.reference(key=Product.sku).notNull()
    # and the company that supplies it
    supplier = contacts.db.reference(key=Company.id).notNull()
    # the code the supplier knows the product by
    sku = contacts.db.str()
    # the cost
    cost = contacts.db.decimal(precision=7, scale=2)
    # the unit the cost is for
    unit = contacts.db.str()
    # the number of units the supplier sells at a time
    quantum = contacts.db.int()
    # and the smallest number of units the supplier takes in an order
    threshold = contacts.db.int()


# end of file
