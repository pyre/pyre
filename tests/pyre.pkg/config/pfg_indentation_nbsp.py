#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The pfg reader refuses a line indented with no-break spaces, which look like spaces
"""


def test() -> None:
    """
    Decode text indented with no-break spaces, and check it is refused on that line
    """
    # support
    import io
    import pyre
    from pyre.config.exceptions import DecodingError

    # get the codec
    codec = pyre.executive.configurator.codec(encoding="pfg")
    # a section whose setting is indented with no-break spaces
    text = "a:\n\u00a0\u00a0\u00a0\u00a0x = 1\n"
    # carefully
    try:
        # decode the text
        codec.decode(uri="pfg_indentation_nbsp.pfg", source=io.StringIO(text), locator=None)
    # it must be refused
    except DecodingError as error:
        # with exactly one error
        assert len(error.errors) == 1, [str(fault) for fault in error.errors]
        # on the indented line
        assert error.errors[0].locator.line == 2, str(error.errors[0])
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
