#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
The pfg reader describes what is wrong with a line in words a user can act on
"""


def test() -> None:
    """
    Decode a malformed source of each kind, and check the description of its error
    """
    # support
    import io
    import pyre
    from pyre.config.exceptions import DecodingError

    # get the codec
    codec = pyre.executive.configurator.codec(encoding="pfg")
    # the texts, and the description of the error in each
    cases = [
        # a line that is not a section, a setting, or a comment
        ("a:\n    hello\n", "i couldn't make sense of this line: 'hello'"),
        # a line indented with no section above it
        (
            "x = 1\n    y = 2\n",
            "this line is indented, but i couldn't find a section that can contain it",
        ),
        # a line that steps out to a level no line is at
        ("a:\n    x = 1\n  y = 2\n", "this line doesn't line up with any line above it"),
        # a margin with a tab
        ("a:\n\tx = 1\n", "this line is indented with something other than spaces"),
        # a name with an empty level
        ("a:\n    x. = 1\n", "the name 'x.' has an empty part"),
        # a name with a character that can't be seen
        ("a:\n    x\u200by = 1\n", "the name 'x\\u200by' holds a character that can't be seen"),
        # a section with more than one family
        ("a#b#c:\n", "the section 'a#b#c' has more than one '#'"),
    ]
    # go through them
    for text, description in cases:
        # carefully
        try:
            # decode the text
            codec.decode(uri="pfg_messages.pfg", source=io.StringIO(text), locator=None)
        # it must be refused
        except DecodingError as error:
            # with exactly one error
            assert len(error.errors) == 1, (text, [str(fault) for fault in error.errors])
            # that says what is wrong
            assert str(error.errors[0]).endswith(description), (text, str(error.errors[0]))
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
