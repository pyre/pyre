# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# declaration
class Operation:
    """
    Mix-in class that lets the operators among descriptors identify themselves as operators to
    their visitors, which handle an operator as the schema it is unless they know better
    """

    # visiting
    def _pyre_identify(self, authority, **kwds):
        """
        Let {authority} know i am an operator
        """
        # ask for my handler
        return authority._pyre_onOperator(node=self, **kwds)

    def _pyre_identifyAsSchema(self, authority, **kwds):
        """
        Let {authority} know the schema i am, for a visitor that handles operators as such
        """
        # the schema knows how
        return super()._pyre_identify(authority=authority, **kwds)


# end of file
