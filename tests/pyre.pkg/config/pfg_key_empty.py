#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The pfg reader refuses keys and section names with an empty level
"""


def test() -> None:
    """
    Decode names with empty levels, and check each is refused on its line
    """
    # support
    import io
    import pyre
    from pyre.config.exceptions import DecodingError

    # get the codec
    codec = pyre.executive.configurator.codec(encoding="pfg")
    # the texts, and the line where each goes wrong
    cases = [
        # a key that ends in a dot
        ("a:\n    x. = 1\n", 2),
        # a key with two dots in a row
        ("a:\n    x..y = 1\n", 2),
        # a key that starts with a dot
        ("a:\n    .x = 1\n", 2),
        # a key of nothing but blanks
        ("a:\n    = 1\n", 2),
        # a section that ends in a dot
        ("a.:\n    x = 1\n", 1),
        # a family with no name
        ("a#:\n    x = 1\n", 1),
        # a name with no family
        ("#a:\n    x = 1\n", 1),
    ]
    # go through them
    for text, line in cases:
        # carefully
        try:
            # decode the text
            codec.decode(uri="pfg_key_empty.pfg", source=io.StringIO(text), locator=None)
        # it must be refused
        except DecodingError as error:
            # with exactly one error
            assert len(error.errors) == 1, (text, [str(fault) for fault in error.errors])
            # on the right line
            assert error.errors[0].locator.line == line, (text, str(error.errors[0]))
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
