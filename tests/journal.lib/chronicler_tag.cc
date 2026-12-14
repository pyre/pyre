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


// verify that the chronicler tags messages with the name of the application until it is given
// the name of another note
int
main()
{
    // the messages are tagged with the name of the application
    assert(chronicler_t::tag() == "application");
    // pick another note
    chronicler_t::tag("severity");
    // and verify that the choice sticks
    assert(chronicler_t::tag() == "severity");

    // all done
    return 0;
}


// end of file
