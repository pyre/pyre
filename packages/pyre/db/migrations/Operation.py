# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


class Operation:
    """
    A change of the tables of a database, one of the steps from a version of their declarations
    to the next
    """

    # interface
    def run(self, server):
        """
        Make my change in the database of {server}
        """
        # making the change is the job of each operation
        raise NotImplementedError(f"class '{type(self).__name__}' must override 'run'")


# end of file
