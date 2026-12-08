# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Definitions for the exceptions raised by this package
"""

# exceptions
from ..framework.exceptions import FrameworkError


class ParsingError(FrameworkError):
    """
    Base class for parsing exceptions

    Can be used to catch all exceptions raised by this package
    """


class IndentationError(ParsingError):
    """
    Exception raised when the indentation of a line is inconsistent with the lines above it
    """

    # public data
    description = "this line doesn't line up with any line above it"


class SyntaxError(ParsingError):
    """
    Exception raised when a syntax error is detected
    """

    # public data
    description = "syntax error: {0.token.lexeme!r}"

    # meta-methods
    def __init__(self, token, **kwds):
        # chain up
        super().__init__(**kwds)
        # save the out of place token
        self.token = token
        # all done
        return


class TokenizationError(ParsingError):
    """
    Exception raised when the scanner fails to extract a token from the input stream
    """

    # public data
    description = "could not match {0.text!r}"

    # meta-methods
    def __init__(self, text, **kwds):
        # chain up
        super().__init__(**kwds)
        # save the text we couldn't tokenize
        self.text = text
        # all done
        return


# end of file
