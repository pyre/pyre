# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# access the package
import contacts

# my mixin
from .PhoneNumber import PhoneNumber

# and the table i refer to
from .Company import Company


# the telephone numbers of companies
class CorporatePhone(PhoneNumber, id="corporate_phone"):
    """
    The telephone numbers of companies
    """

    # the entries are told apart by whose they are
    owners = ("company",)

    # whose number it is
    company = contacts.db.reference(key=Company.id).notNull()


# end of file
