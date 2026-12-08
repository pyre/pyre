#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The pfg reader refuses a line indented with tabs
"""


def test() -> None:
    """
    Decode text indented with tabs, and check each is refused on the line with the tab
    """
    # support
    import io
    import pyre
    from pyre.config.exceptions import DecodingError

    # get the codec
    codec = pyre.executive.configurator.codec(encoding="pfg")
    # the texts
    cases = [
        # a tab for the whole margin
        "a:\n\tx = 1\n",
        # a tab after some spaces
        "a:\n    \tx = 1\n",
        # a tab in the margin of a continuation line of a value
        "a:\n    x =\n    \t    one\n",
    ]
    # go through them
    for text in cases:
        # carefully
        try:
            # decode the text
            codec.decode(uri="pfg_indentation_tab.pfg", source=io.StringIO(text), locator=None)
        # it must be refused
        except DecodingError as error:
            # with exactly one error
            assert len(error.errors) == 1, (text, [str(fault) for fault in error.errors])
            # get it
            fault = error.errors[0]
            # it is on the line with the tab
            assert fault.locator.line == text.count("\n", 0, text.index("\t")) + 1, str(fault)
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
