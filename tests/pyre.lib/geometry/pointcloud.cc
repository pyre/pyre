// -*- c++ -*-
// -*- coding: utf-8 -*-
//
// michael a.g. aïvázis <michael.aivazis@para-sim.com>
// (c) 1998-2026 all rights reserved


// config
#include <portinfo>
// externals
#include <pyre/journal.h>
#include <pyre/geometry.h>

// main
int
main()
{
    // type alias
    typedef pyre::geometry::cloud_t<> cloud_t;
    // make a cloud
    cloud_t cloud(2);

    // add a couple of points
    cloud[0] = cloud_t::point_type { 0., 0., 1. };
    cloud[1] = cloud_t::point_type { 1., 0., 1. };

    // make a channel
    pyre::journal::debug_t channel("pyre.geometry");
    // show me
    channel << pyre::journal::here();
    // the entire cloud
    for (auto p : cloud) {
        channel << "point: (" << p << ")" << pyre::journal::newline;
    }
    // flush
    channel << pyre::journal::endl;

    // all done
    return 0;
}


// end of file
