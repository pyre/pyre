#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that the restriction of the groups of a query follows its grouping, and is not one of its
fields
"""


def test():
    """
    Keep the companies with more than one employee, and check the statement
    """
    # access the package
    import pyre.db

    # a table of employees
    class Employee(pyre.db.table, id="employees"):
        # the person
        person = pyre.db.str()
        # and the company
        company = pyre.db.str()

    # the companies with more than one employee
    class Staff(pyre.db.query, employee=Employee):
        # the company
        company = employee.company
        # and the number of its employees
        staff = pyre.db.count(employee.person)
        # by company
        group = (company,)
        # with more than one
        having = pyre.db.count(employee.person) > 1
        # in the order of their names
        order = (company,)

    # the restriction is not a field
    assert [field.name for field in Staff.pyre_fields] == ["company", "staff"], Staff.pyre_fields
    # make a mill that speaks standard SQL
    mill = pyre.db.backends.standard.mill(name="aggregates")
    # build the statement
    statement = tuple(mill.select(Staff))
    # and check it
    assert statement == (
        "SELECT",
        "    employee.company AS company,",
        "    COUNT(employee.person) AS staff",
        "  FROM",
        "    employees AS employee",
        "  GROUP BY",
        "    employee.company",
        "  HAVING",
        "    ((COUNT(employee.person)) > (1))",
        "  ORDER BY",
        "    employee.company;",
    ), statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
