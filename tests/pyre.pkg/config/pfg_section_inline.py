#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The pfg reader refuses text after the colon of a section, other than a comment
"""


def test() -> None:
    """
    Decode sections with text after their colon, and check each is refused on its first line
    """
    # support
    import io
    import pyre
    from pyre.config.exceptions import DecodingError

    # get the codec
    codec = pyre.executive.configurator.codec(encoding="pfg")
    # the texts
    cases = [
        # a setting on the line of its section
        "a: x = 1\n",
        # a value with no key
        "a: = 1\n",
        # a setting on the line of its section, with a block below it that is not reported again
        "a: x = 1\n    y = 2\n",
    ]
    # go through them
    for text in cases:
        # carefully
        try:
            # decode the text
            codec.decode(uri="pfg_section_inline.pfg", source=io.StringIO(text), locator=None)
        # it must be refused
        except DecodingError as error:
            # with exactly one error
            assert len(error.errors) == 1, (text, [str(fault) for fault in error.errors])
            # on the line of the section
            assert error.errors[0].locator.line == 1, (text, str(error.errors[0]))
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
