#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a count of the distinct values of a field takes each value once
"""


def test():
    """
    Count the distinct people employed by each company, and check the expression
    """
    # access the package
    import pyre.db

    # a table of employees
    class Employee(pyre.db.table, id="employees"):
        # the person
        person = pyre.db.str()
        # and the company
        company = pyre.db.str()

    # the count of the distinct people
    count = pyre.db.count(Employee.person, distinct=True)
    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="aggregates")
    # render it
    text = mill.expression(root=count, context=Employee)
    # and check it
    assert text == "COUNT(DISTINCT person)", text
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
