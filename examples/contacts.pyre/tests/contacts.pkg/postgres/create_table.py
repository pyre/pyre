#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check the statement postgres gets for a table derived from mixins: the columns, the key, the check
and the indexes of the mixins, under the name of the table
"""


def test():
    """
    Build the statement that makes the table of the email addresses of people, and check it
    """
    # access the package
    import contacts

    # make a mill that speaks the dialect of postgres
    mill = contacts.db.backends.postgres.mill(name="create_table")
    # build the statement
    statement = tuple(mill.createTable(contacts.schema.PersonalEmail))
    # and check it
    assert statement == (
        "CREATE TABLE personal_email",
        "  --",
        "  -- The email addresses of people",
        "  --",
        "(",
        # the period, from {Temporary}
        "  effective DATE,",
        "  until DATE DEFAULT NULL,",
        # the key, which the server assigns, and the address, from {Email}
        "  id INTEGER GENERATED ALWAYS AS IDENTITY,",
        "  email TEXT,",
        # the person, from the table itself
        "  person TEXT",
        "    NOT NULL",
        "    REFERENCES people (id),",
        "",
        # the primary key {Email} declares
        "  PRIMARY KEY (id),",
        # and the check {Temporary} declares
        "  CHECK ((until IS NULL) OR ((until) >= (effective)))",
        ");",
        "COMMENT ON TABLE personal_email IS 'The email addresses of people';",
        # the index {Temporary} declares
        "CREATE INDEX personal_email_effective_until_index ON personal_email (effective, until);",
        # and the one {Email} declares
        "CREATE INDEX personal_email_email_index ON personal_email (email);",
    ), statement
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
