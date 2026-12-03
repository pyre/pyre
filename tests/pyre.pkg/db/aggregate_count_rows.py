#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a count without a field counts the rows of each group
"""


def test():
    """
    Count the employees of each company, and check the statement
    """
    # access the package
    import pyre.db

    # a table of employees
    class Employee(pyre.db.table, id="employees"):
        # the person
        person = pyre.db.str()
        # and the company
        company = pyre.db.str()

    # the number of employees of each company
    class Staff(pyre.db.query, employee=Employee):
        # the company
        company = employee.company
        # and the number of its rows
        staff = pyre.db.count()
        # by company
        group = (company,)

    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="aggregates")
    # build the statement
    statement = tuple(mill.select(Staff))
    # and check it
    assert statement == (
        "SELECT",
        "    employee.company AS company,",
        "    COUNT(*) AS staff",
        "  FROM",
        "    employees AS employee",
        "  GROUP BY",
        "    employee.company;",
    ), statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
