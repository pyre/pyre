# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# externals
import pyre.parsing


# the scanner
class Scanner(pyre.parsing.sws):
    """
    Converts an input source into a stream of tokens.
    """

    # types
    pyre_token = pyre.parsing.sws.pyre_token
    # a line that is not a section, a setting, or a comment is refused in my own words
    from .exceptions import UnreadableLineError as TokenizationError

    # my tokens, in addition to the ones inherited from {pyre.parsing.sws}; they are tried in
    # the order they are declared, and the names they capture are checked by the parser
    # a section is a name followed by a colon, with nothing but a comment after it
    section = pyre_token(pattern=r"[^:;=]+?", tail=r"\s*:(?=\s*(?:;.*)?$)")
    # an assignment is a key followed by an equal sign; a semicolon in the key starts a comment
    assignment = pyre_token(pattern=r"[^:;=]+", tail=r"\s*=")
    # a comment runs from a semicolon that is not escaped to the end of the line
    comment = pyre_token(head=r"(?<!\\);", pattern=".*", tail="$")

    # interface
    def pyre_recover(self, stream):
        """
        Skip the rest of the line at the current position of {stream}, since a line that cannot
        be read is refused whole; an error on the lines that follow is a fault of its own
        """
        # skip to the end of the line
        stream.column = len(stream.text)
        # and leave recovery mode
        return False

    def pyre_tokenize(self, uri, stream, client):
        """
        Convert the input {stream} into tokens that are not whitespace
        """
        # adjust the client
        filtered = self.pyre_ignoreWhitespace(client)
        # and process the token stream
        return super().pyre_tokenize(uri=uri, stream=stream, client=filtered)


# end of file
