# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Definitions for the exceptions raised by the {pfg} reader
"""

# the parsing exceptions
from ...parsing.exceptions import TokenizationError


class UnreadableLineError(TokenizationError):
    """
    Exception raised when a line of a {pfg} file is not a section, a setting, or a comment
    """

    # public data
    description = "i couldn't make sense of this line: {0.text!r}"


# end of file
