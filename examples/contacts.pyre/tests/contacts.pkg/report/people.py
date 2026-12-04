#!/usr/bin/env python3
# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


"""
Check the people in the report, with the addresses, emails and telephones in effect
"""


def test():
    """
    Load the sample, and check the people in the report of the day of the ingestion
    """
    # support
    import datetime

    # access the package
    import contacts

    # a contact list in a sqlite file named after this driver, kept for inspection
    store = contacts.stores.sqlite(name="people.store", database="people.sql")
    # and the book that keeps it
    book = contacts.book(name="people", store=store)
    # start from scratch, by removing what an earlier run left
    book.remove()
    # make the database and its tables
    book.init()
    # the folder with the sample data
    data = contacts.primitives.path(__file__).resolve().parent.parent.parent.parent / "data"
    # and the day of the ingestion
    day = datetime.date(2026, 11, 28)
    # load the sample
    book.ingest(paths=[data], day=day)
    # gather the report
    report = book.report(day=day)
    # check the people
    assert report["people"] == [
        {
            "id": "aldo",
            "name": "Aldo Brenner",
            "addresses": [("14 Linden Row", None, "USA")],
            "emails": ["aldo@example.com"],
            "phones": [("+1 555 0101", None)],
        },
        {
            "id": "bea",
            "name": "Beatriz Quiroga",
            "addresses": [("220 Avenida Mirador", "Piso 3", "Spain")],
            "emails": ["bea.quiroga@example.org"],
            "phones": [("+34 555 0102", None)],
        },
        {
            "id": "cyril",
            "name": "Cyril Ashdown",
            "addresses": [("9 Thornbury Close", None, "UK")],
            "emails": ["cyril@example.net"],
            "phones": [],
        },
        {
            "id": "dana",
            "name": "Dana Whitlock",
            "addresses": [("77 Orchard Lane", "Apt 4B", "USA")],
            "emails": ["dana.whitlock@example.com"],
            "phones": [("+1 555 0104", "12")],
        },
        {
            "id": "emil",
            "name": "Emil Varga",
            "addresses": [("3 Kertész utca", None, "Hungary")],
            "emails": ["emil.varga@example.org"],
            "phones": [],
        },
        {
            "id": "farah",
            "name": "Farah Nazari",
            "addresses": [("41 Cedar Court", None, "Canada")],
            "emails": ["farah@example.net"],
            "phones": [("+1 555 0106", None)],
        },
        {
            "id": "goran",
            "name": "Goran Lukic",
            "addresses": [],
            "emails": ["goran.lukic@example.org"],
            "phones": [],
        },
        {
            "id": "hana",
            "name": "Hana Moravec",
            "addresses": [("18 Na Příkopě", None, "Czechia")],
            "emails": ["hana@example.org"],
            "phones": [],
        },
        {
            "id": "ivo",
            "name": "Ivo Petrakis",
            "addresses": [],
            "emails": ["ivo@example.net"],
            "phones": [],
        },
        {
            "id": "june",
            "name": "June Callender",
            "addresses": [],
            "emails": ["june@example.com"],
            "phones": [("+1 555 0110", None)],
        },
        {
            "id": "kenji",
            "name": "Kenji Morioka",
            "addresses": [("2-7 Sakuragaoka", "Unit 12", "Japan")],
            "emails": ["kenji@example.org"],
            "phones": [],
        },
        {
            "id": "lena",
            "name": "Lena Fairweather",
            "addresses": [],
            "emails": ["lena@example.net"],
            "phones": [("+44 555 0112", None)],
        },
    ], report["people"]
    # all done
    return


# main
if __name__ == "__main__":
    # run the test
    test()


# end of file
