# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# access the package
import contacts

# my mixin
from .Location import Location

# and the table i refer to
from .Company import Company


# the postal addresses of companies
class CorporateLocation(Location, id="corporate_locations"):
    """
    The postal addresses of companies
    """

    # the entries are told apart by whose they are
    owners = ("company",)

    # whose address it is
    company = contacts.db.reference(key=Company.id).notNull()


# end of file
