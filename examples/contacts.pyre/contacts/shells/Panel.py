# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# support
import contacts

# my protocol
from .Action import Action


# the base of the commands that carry out the actions named on the command line
class Panel(contacts.panel(), implements=Action):
    """
    The base of the commands of the contact manager that carry out the actions named on the
    command line
    """


# end of file
