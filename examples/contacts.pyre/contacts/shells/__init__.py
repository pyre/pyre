# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The command line interface of the contact manager
"""

# the requirements of its commands
from .Action import Action as action

# the base of the commands that take their arguments as they are
from .Command import Command as command

# and of the ones that carry out the actions named on the command line
from .Panel import Panel as panel

# the application
from .Plexus import Plexus as contacts

# end of file
