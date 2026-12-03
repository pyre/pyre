# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# support
import journal
import contacts


# the report of what the contact list holds
class Report(contacts.shells.command, family="contacts.cli.report"):
    """
    Report the people with the ways to reach them, the companies with the people in them, and
    the products with what they sell and cost for, as they are in effect today
    """

    # user configurable state
    # the contact list
    book = contacts.protocols.book()
    book.doc = "the contact list"

    # interface
    @contacts.export
    def main(self, plexus, **kwds) -> int:
        """
        Gather the report, and show it
        """
        # gather it
        report = self.book.report()
        # show the people
        self.people(people=report["people"])
        # the companies
        self.companies(companies=report["companies"])
        # and the products
        self.products(products=report["products"])
        # all done
        return 0

    # implementation details
    def people(self, people):
        """
        Show {people}, with the ways to reach them
        """
        # make a channel
        channel = journal.info("contacts.report.people")
        # go through the people
        for person in people:
            # name each one
            channel.line(f"{person['name']} ({person['id']})")
            # indented
            channel.indent()
            # the addresses
            for address1, address2, country in person["addresses"]:
                # with the lines that are there
                lines = ", ".join(line for line in (address1, address2, country) if line)
                # one per line
                channel.line(f"address: {lines}")
            # the emails
            for email in person["emails"]:
                # one per line
                channel.line(f"email: {email}")
            # and the telephones
            for number, extension in person["phones"]:
                # with their extensions
                channel.line(f"phone: {number}" + (f" x{extension}" if extension else ""))
            # back to the margin
            channel.outdent()
        # flush
        channel.log()
        # all done
        return

    def companies(self, companies):
        """
        Show {companies}, with the people in them
        """
        # make a channel
        channel = journal.info("contacts.report.companies")
        # go through the companies
        for company in companies:
            # name each one
            channel.line(f"{company['name']} ({company['id']})")
            # indented
            channel.indent()
            # the employees
            for name, position in company["employees"]:
                # with their positions
                channel.line(f"employee: {name}, {position}")
            # and the representatives
            for name, title in company["representatives"]:
                # with their titles
                channel.line(f"representative: {name}, {title}")
            # back to the margin
            channel.outdent()
        # flush
        channel.log()
        # all done
        return

    def products(self, products):
        """
        Show {products}, with what they sell and cost for
        """
        # make a channel
        channel = journal.info("contacts.report.products")
        # go through the products
        for product in products:
            # name each one
            channel.line(f"{product['name']} ({product['id']})")
            # indented
            channel.indent()
            # the prices
            for price, unit in product["prices"]:
                # with their units
                channel.line(f"price: {price} ({unit})")
            # and the costs
            for supplier, cost, unit in product["costs"]:
                # with their suppliers and units
                channel.line(f"cost: {cost} ({unit}), from {supplier}")
            # back to the margin
            channel.outdent()
        # flush
        channel.log()
        # all done
        return


# end of file
