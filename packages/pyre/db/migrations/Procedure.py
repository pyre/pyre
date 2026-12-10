# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# superclass
from .Operation import Operation


class Procedure(Operation):
    """
    Call a function of the application with the server, to change what the operations cannot,
    such as the shape of the rows
    """

    # interface
    def run(self, server):
        """
        Call my function with {server}
        """
        # call the function
        self.function(server=server)
        # all done
        return

    # meta-methods
    def __init__(self, function, **kwds):
        # chain up
        super().__init__(**kwds)
        # the function
        self.function = function
        # all done
        return


# end of file
