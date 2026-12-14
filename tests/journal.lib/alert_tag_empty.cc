// -*- c++ -*-
// -*- coding: utf-8 -*-
//
// michael a.g. aïvázis <michael.aivazis@para-sim.com>
// (c) 1998-2026 all rights reserved


// get the journal
#include <pyre/journal.h>
// support
#include <cassert>


// type aliases
using alert_t = pyre::journal::alert_t;
using info_t = pyre::journal::info_t;
using chronicler_t = pyre::journal::chronicler_t;


// verify that an alert whose value for the note the user picked is empty is tagged with the name of
// the application
int
main()
{
    // register the name of the application
    pyre::journal::application("app");
    // pick the note that tags the messages
    chronicler_t::tag("phase");

    // make a channel whose name differs from its severity, so the two can be told apart
    info_t channel("tests.journal.tag");
    // attach the note and put something on the page, without flushing
    channel << pyre::journal::note("phase", "") << "hello world!" << pyre::journal::newline;

    // make a palette
    alert_t::palette_type palette;
    // without decorations, so the page is just the text
    palette["reset"] = "";
    palette["info"] = "";
    palette["body"] = "";

    // render the entry
    auto page = alert_t().render(palette, channel.entry());
    // the tag is the first word of the header
    auto tag = page.substr(0, page.find(" "));
    // check it
    assert(tag == "app");

    // all done
    return 0;
}


// end of file
