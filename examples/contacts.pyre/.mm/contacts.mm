# -*- makefile -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# the contact manager is a python package, which runs on the pyre installed in the same prefix
contacts.packages := contacts.pkg
# and a test suite
contacts.tests := contacts.pkg.tests

# the package sits at the top of the example, and has no metadata of its own
contacts.pkg.root := contacts/
contacts.pkg.meta :=
# its application is in {bin}
contacts.pkg.drivers := contacts
# and its configuration is in {share}
contacts.pkg.defaults := share/


# get the test suites
include $(contacts.tests)


# end of file
