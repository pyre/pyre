#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The pfg reader reports one error for one fault, rather than one for each line it disturbs
"""


def test() -> None:
    """
    Decode texts whose single fault upsets the lines after it, and check one error is reported
    """
    # support
    import io
    import pyre
    from pyre.config.exceptions import DecodingError

    # get the codec
    codec = pyre.executive.configurator.codec(encoding="pfg")
    # the texts, and the line of their fault
    cases = [
        # a section line that cannot be read, with a block below it
        ("a: x = 1\n    y = 2\n    z = 3\n", 1),
        # a dedent to a level no line is at, and a line back at the level of the block
        ("a:\n    x = 1\n  y = 2\n    z = 3\n", 3),
        # a dedent to a level no line is at, right after a value of several lines
        ("a:\n    x =\n        v\n  y = 2\n    z = 3\n", 4),
        # a value on the line of its setting, continued on the next line
        ("a:\n    x = one\n        two\n    y = 2\n", 3),
        # a stray line with a block below it
        ("hello\n    x = 1\n", 1),
    ]
    # go through them
    for text, line in cases:
        # carefully
        try:
            # decode the text
            codec.decode(uri="pfg_single_error.pfg", source=io.StringIO(text), locator=None)
        # it must be refused
        except DecodingError as error:
            # with exactly one error
            assert len(error.errors) == 1, (text, [str(fault) for fault in error.errors])
            # on the line of the fault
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
