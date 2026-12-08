#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The pfg reader refuses keys that hold a colon, a semicolon, or a character that can't be seen
"""


def test() -> None:
    """
    Decode keys with characters a name cannot hold, and check each is refused on its line
    """
    # support
    import io
    import pyre
    from pyre.config.exceptions import DecodingError

    # get the codec
    codec = pyre.executive.configurator.codec(encoding="pfg")
    # the texts
    cases = [
        # a colon, which marks a section
        "a:\n    x:y = 1\n",
        # a semicolon, which starts a comment, so the line has no equal sign
        "a:\n    x;y = 1\n",
        # a semicolon at the end of the key
        "a:\n    x ; = 1\n",
        # a space of zero width, as text copied from the web carries
        "a:\n    x\u200by = 1\n",
        # a byte order mark that was not removed when the file was read
        "a:\n    \ufeffx = 1\n",
    ]
    # go through them
    for text in cases:
        # carefully
        try:
            # decode the text
            codec.decode(uri="pfg_key_characters.pfg", source=io.StringIO(text), locator=None)
        # it must be refused
        except DecodingError as error:
            # with exactly one error
            assert len(error.errors) == 1, (text, [str(fault) for fault in error.errors])
            # on the line of the key
            assert error.errors[0].locator.line == 2, (text, str(error.errors[0]))
        # if it is accepted
        else:
            # complain
            assert False, f"decoding {text!r} succeeded"

    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
