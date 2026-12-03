# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# access the package
import contacts


# the period an entry is in effect
class Temporary(contacts.db.table):
    """
    A mixin for entries that are in effect for a while: the tables derived from it record when
    each of their rows takes effect, and when it lapses

    The tables derived from it name the fields that say whose entry a row is, its {owners}, and
    the fields that hold what it says, its {contents}: an owner has one entry in effect for each
    of the contents it has at a time
    """

    # the fields that say whose entry it is
    owners = ()
    # and the fields that hold what it says
    contents = ()

    # the day the entry takes effect
    effective = contacts.db.date()
    # and the day it lapses, which is unknown while it is still in effect
    until = contacts.db.date().setDefault(contacts.db.null)


# an entry lapses after it takes effect, if it lapses at all
Temporary.pyre_check(contacts.db.isNull(Temporary.until) | (Temporary.until >= Temporary.effective))
# and the entries are looked up by the period they are in effect
Temporary.pyre_index(Temporary.effective, Temporary.until)


# end of file
