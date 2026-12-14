#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


def test():
    """
    Verify that an alert is tagged with its severity when the name of the application is empty
    """
    # access
    import journal

    # get the renderer
    from journal.Alert import Alert

    # leave the application without a name
    journal.application(name=None)

    # make a channel whose name differs from its severity, so the two can be told apart
    channel = journal.info(name="tests.journal.tag")
    # put something on the page, without flushing
    channel.line("hello world!")

    # make a palette without decorations, so the header is just the text
    palette = {"reset": "", "info": "", "body": ""}
    # render the header
    header = next(Alert().header(palette=palette, entry=channel.entry))
    # the tag is its first word
    tag = header.split(" ", 1)[0]
    # check it
    assert tag == "info", tag

    # all done
    return


# main
if __name__ == "__main__":
    # prohibit the journal bindings
    journal_no_libjournal = True
    # run the test
    test()


# end of file
