#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The pfg reader refuses each line that is not a section, a setting, or a comment
"""


def test() -> None:
    """
    Decode text with stray lines, and check each one is refused on its own
    """
    # support
    import io
    import pyre
    from pyre.config.exceptions import DecodingError

    # get the codec
    codec = pyre.executive.configurator.codec(encoding="pfg")
    # a section with two stray lines among its settings
    text = "a:\n    hello\n    x = 1\n    world\n"
    # carefully
    try:
        # decode the text
        codec.decode(uri="pfg_stray_text.pfg", source=io.StringIO(text), locator=None)
    # it must be refused
    except DecodingError as error:
        # with one error for each stray line
        lines = [fault.locator.line for fault in error.errors]
        # and no others
        assert lines == [2, 4], [str(fault) for fault in error.errors]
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
