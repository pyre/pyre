#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Verify that postgres counts the rows of each group, keeps the groups a restriction allows, and hands
back the counts as integers
"""


def test():
    """
    Count the employees of each company with more than one
    """
    # access the package
    import pyre.db

    # a table of employees
    class Employee(pyre.db.table, id="pyre_aggregate_count"):
        # the person
        person = pyre.db.str()
        # and the company
        company = pyre.db.str()

    # the companies with more than one employee
    class Staff(pyre.db.query, employee=Employee):
        # the company
        company = employee.company
        # and the number of its employees
        staff = pyre.db.count()
        # by company
        group = (company,)
        # with more than one
        having = pyre.db.count() > 1
        # in the order of their names
        order = (company,)

    # connect
    db = pyre.db.postgres(name="aggregates").attach()
    # in a transaction that leaves nothing behind
    db.execute("BEGIN")
    # carefully
    try:
        # make the table
        db.createTable(Employee)
        # with three employees of one company, two of another, and one of a third
        db.insert(
            *(
                Employee.pyre_immutable(person=person, company=company)
                for person, company in (
                    ("alec", "acme"),
                    ("bea", "acme"),
                    ("cyd", "acme"),
                    ("dee", "brix"),
                    ("eli", "brix"),
                    ("fay", "corp"),
                )
            )
        )
        # read the counts
        found = [(row.company, row.staff) for row in db.select(Staff)]
        # of the companies with more than one employee
        assert found == [("acme", 3), ("brix", 2)], found
        # which are integers
        assert all(type(staff) is int for _, staff in found), found
    # either way
    finally:
        # leave nothing behind
        db.execute("ROLLBACK")
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
