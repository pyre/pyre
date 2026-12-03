# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The table declarations of the contact manager

The schema is built by composition: the mixins are tables declared without an {id}, which are
never tables of their own; each one contributes its fields, keys and indexes to the tables
derived from it, which are the ones the database holds
"""

# the mixins: the period an entry is in effect
from .Temporary import Temporary

# and the ways to reach someone, each one in effect for a while
from .Location import Location
from .Email import Email
from .PhoneNumber import PhoneNumber
from .URL import URL

# people, and the ways to reach them
from .Person import Person
from .PersonalLocation import PersonalLocation
from .PersonalEmail import PersonalEmail
from .PersonalPhone import PersonalPhone
from .PersonalFax import PersonalFax

# companies, and the ways to reach them
from .Company import Company
from .CorporateLocation import CorporateLocation
from .CorporateEmail import CorporateEmail
from .CorporateWeb import CorporateWeb
from .CorporatePhone import CorporatePhone
from .CorporateFax import CorporateFax

# the roles people play in companies
from .Employee import Employee
from .Representative import Representative

# the products, and what they cost and sell for
from .Product import Product
from .Price import Price
from .Cost import Cost

# the mixins, which contribute to the tables but are none themselves
mixins = (Temporary, Location, Email, PhoneNumber, URL)

# the tables, each one after the tables it refers to
tables = (
    # people
    Person,
    PersonalLocation,
    PersonalEmail,
    PersonalPhone,
    PersonalFax,
    # companies
    Company,
    CorporateLocation,
    CorporateEmail,
    CorporateWeb,
    CorporatePhone,
    CorporateFax,
    # the roles of people in companies
    Employee,
    Representative,
    # products
    Product,
    Price,
    Cost,
)


# end of file
