// -*- c++ -*-
// -*- coding: utf-8 -*-
//
// michael a.g. aïvázis <michael.aivazis@para-sim.com>
// (c) 1998-2026 all rights reserved


// get the journal
#include <pyre/journal.h>
// support
#include <cassert>


// alias
using chronicler_t = pyre::journal::chronicler_t;


// verify that the command line can name the note that tags the messages
int
main(int argc, char * argv[])
{
    // register the command line with the {chronicler}
    chronicler_t::init(argc, argv);
    // we expect the messages to be tagged with their severity
    assert(chronicler_t::tag() == "severity");

    // all done
    return 0;
}


// end of file
