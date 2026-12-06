// -*- c++ -*-
// -*- coding: utf-8 -*-
//
// michael a.g. aïvázis <michael.aivazis@para-sim.com>
// (c) 1998-2026 all rights reserved


// get the journal
#include <pyre/journal.h>


// verify that {at}, the other name of the locator, starts an entry the way {here} does
int
main()
{
    // make an info channel
    pyre::journal::info_t channel("tests.journal.info");

    // send the message to the trash
    channel.device<pyre::journal::trash_t>();

    // set the level of decoration
    pyre::journal::chronicler_t::decor(3);

    // inject something into the channel
    channel
        // location
        << pyre::journal::at()
        // some metadata
        << pyre::journal::note("time", "now")
        // sign on
        << "info channel:"
        << pyre::journal::newline
        // indent
        << pyre::journal::indent
        // a message
        << "hello world!"
        << pyre::journal::newline
        // outdent
        << pyre::journal::outdent
        // flush
        << pyre::journal::endl;

    // all done
    return 0;
}


// end of file
