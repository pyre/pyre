#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check that a row of a table derived from mixins carries the values of the fields the mixins
contribute
"""


def test():
    """
    Add a person and one of their telephone numbers, and read the number back
    """
    # support
    import datetime

    # access the package
    import contacts

    # the tables involved
    schema = contacts.schema
    # connect to a database in memory
    db = contacts.db.sqlite(name="realized_rows").attach()
    # make the table of people
    db.createTable(schema.Person)
    # and the table of their telephone numbers
    db.createTable(schema.PersonalPhone)
    # add a person
    db.insert(schema.Person.pyre_immutable(id="dana", name="Dana Whitlock"))
    # and a number that is still in effect, without an extension
    db.insert(
        schema.PersonalPhone.pyre_immutable(
            effective=datetime.date(2022, 5, 1),
            number="+1 555 0104",
            person="dana",
        )
    )
    # read the numbers back
    (row,) = db.select(schema.PersonalPhone)
    # the period comes back from the fields of {Temporary}, with no end
    assert row.effective == datetime.date(2022, 5, 1) and row.until is None, row
    # the number from those of {PhoneNumber}, with no extension
    assert row.number == "+1 555 0104" and row.extension is None, row
    # and the person from the table itself
    assert row.person == "dana", row
    # disconnect
    db.detach()
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
