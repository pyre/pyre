# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# support
import contacts

# my protocol
from .Action import Action


# the base of the commands that take their arguments as they are
class Command(contacts.command(), implements=Action):
    """
    The base of the commands of the contact manager that take the rest of the command line as
    their arguments
    """


# end of file
