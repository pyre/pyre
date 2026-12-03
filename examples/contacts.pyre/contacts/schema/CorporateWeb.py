# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# access the package
import contacts

# my mixin
from .URL import URL

# and the table i refer to
from .Company import Company


# the web sites of companies
class CorporateWeb(URL, id="corporate_web"):
    """
    The web sites of companies
    """

    # the entries are told apart by whose they are
    owners = ("company",)

    # whose site it is
    company = contacts.db.reference(key=Company.id).notNull()


# end of file
