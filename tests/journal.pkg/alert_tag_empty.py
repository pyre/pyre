#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


def test():
    """
    Verify that an alert whose value for the note the user picked is empty is tagged with the name of the
    application
    """
    # access
    import journal

    # get the renderer
    from journal.Alert import Alert

    # register the name of the application
    journal.application(name="app")
    # pick the note that tags the messages
    journal.tag(name="phase")

    # make a channel whose name differs from its severity, so the two can be told apart
    channel = journal.info(name="tests.journal.tag")
    # attach the note
    channel.notes["phase"] = ""
    # put something on the page, without flushing
    channel.line("hello world!")

    # make a palette without decorations, so the header is just the text
    palette = {"reset": "", "info": "", "body": ""}
    # render the header
    header = next(Alert().header(palette=palette, entry=channel.entry))
    # the tag is its first word
    tag = header.split(" ", 1)[0]
    # check it
    assert tag == "app", tag

    # all done
    return


# main
if __name__ == "__main__":
    # prohibit the journal bindings
    journal_no_libjournal = True
    # run the test
    test()


# end of file
