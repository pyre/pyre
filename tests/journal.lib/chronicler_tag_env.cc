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


// verify that the chronicler tags messages with the note that {JOURNAL_TAG} names, which the
// test harness also gives me on the command line
int
main(int argc, char * argv[])
{
    // make sure we get one command line argument
    assert(argc == 2);
    // interpret it as the name of the note
    chronicler_t::tag_type expected = argv[1];
    // verify that the chronicler got the same name from the environment
    assert(chronicler_t::tag() == expected);

    // all done
    return 0;
}


// end of file
