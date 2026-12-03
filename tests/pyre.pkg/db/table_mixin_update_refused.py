#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that updating the rows of a table without an id fires a firewall that names it
"""


def test():
    """
    Update the rows of a mixin, and check the mill refuses it
    """
    # access the package
    import pyre.db

    # the period an entry is in effect, for the tables derived from it
    class Temporary(pyre.db.table):
        # when it takes effect
        effective = pyre.db.date()
        # and when it lapses
        until = pyre.db.date()

    # a template that sets when the entries lapse
    template = pyre.db.template(Temporary)
    # to a day
    template.until = "2026-12-01"

    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="mixins")
    # and get the journal
    import journal

    # the refusal is expected, so its report goes nowhere
    journal.firewall("pyre.db").device = journal.trash()

    # attempt to
    try:
        # build the statement
        statement = tuple(mill.updateRecords(template=template, condition=None))
    # which must fail
    except journal.FirewallError as error:
        # with a report that names the mixin
        assert "'Temporary'" in "\n".join(error.page), error.page
    # if it doesn't
    else:
        # the statement was built anyway
        assert False, statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
