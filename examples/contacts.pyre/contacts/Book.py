# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# support
import datetime
import functools
import operator
import journal
import contacts


# a contact list
class Book(contacts.component, family="contacts.books.book", implements=contacts.protocols.book):
    """
    A contact list kept in a database: the people and the companies in it, the ways to reach
    them, the roles people play in companies, and the products companies sell

    Its rows come from csv files, one for each table and named after it, whose first line names
    the columns. People, companies, products and the positions people hold are written over when
    they are loaded again. The other tables hold entries that are in effect for a while: an entry
    that a file no longer gives lapses on the day the entries that replace it take effect, so the
    contact list keeps its history
    """

    # user configurable state
    # where the contact list is kept
    store = contacts.protocols.store()
    store.doc = "where the contact list is kept"

    # the tables, each after the ones it refers to
    tables = contacts.schema.tables
    # and their history
    history = contacts.migrations.history

    # obligations
    @contacts.export
    def init(self, **kwds):
        """
        Make whatever the contact list is missing, from its database to its tables, and leave it
        ready to take connections
        """
        # make the store, unless it is there
        self.store.init()
        # if it does not take connections
        if not self.store.ready():
            # the store has said why
            return self
        # connect
        server = self.store.server().attach()
        # a database without any of my tables
        fresh = all(server.describe(table=table) is None for table in self.tables)
        # go through my tables, each after the ones it refers to
        for table in self.tables:
            # and make each one that is missing
            server.createTable(table=table, existOk=True)
        # tables made from nothing
        if fresh:
            # are at the version of their declarations
            self.history.stamp(server=server)
        # let go
        server.detach()
        # all done
        return self

    @contacts.export
    def start(self, **kwds):
        """
        Start the server of my database
        """
        # my store knows how
        self.store.start()
        # all done
        return self

    @contacts.export
    def stop(self, **kwds):
        """
        Stop the server of my database
        """
        # my store knows how
        self.store.stop()
        # all done
        return self

    @contacts.export
    def restart(self, **kwds):
        """
        Stop the server of my database, and start it again
        """
        # my store knows how
        self.store.restart()
        # all done
        return self

    @contacts.export
    def remove(self, disposable=False, **kwds):
        """
        Delete my database, with everything in it; with {disposable}, a database whose settings
        do not allow it to go is deleted as well
        """
        # my store knows how
        self.store.remove(disposable=disposable)
        # all done
        return self

    @contacts.export
    def status(self, **kwds):
        """
        Describe where my database lives, and whether it takes connections
        """
        # my store knows
        return self.store.status()

    @contacts.export
    def version(self, **kwds):
        """
        The version of my tables my database records, and the one their declarations reach
        """
        # connect
        server = self.store.server().attach()
        # carefully
        try:
            # ask the history
            recorded = self.history.recorded(server=server)
        # whatever happens
        finally:
            # let go
            server.detach()
        # the two versions
        return {"recorded": recorded, "declared": self.history.version}

    @contacts.export
    def draft(self, **kwds):
        """
        Write the module of the step that would take my tables to their declarations
        """
        # connect
        server = self.store.server().attach()
        # carefully
        try:
            # ask the history
            return self.history.draft(server=server)
        # whatever happens
        finally:
            # let go
            server.detach()

    @contacts.export
    def migrate(self, **kwds):
        """
        Take my tables to the version of their declarations, a step at a time; a database that
        records no version is adopted when it holds them as they are declared; hand back the
        versions reached, or {None} when the database cannot be taken there
        """
        # connect
        server = self.store.server().attach()
        # carefully
        try:
            # a database that records no version
            if self.history.recorded(server=server) is None:
                # is adopted at the version of the declarations
                return (self.history.adopt(server=server),)
            # the others take the steps they miss
            return self.history.migrate(server=server)
        # if the database cannot be taken there
        except contacts.db.exceptions.VersionError as error:
            # make a channel
            channel = journal.error("contacts.migrate")
            # say why
            channel.log(error.diagnostic)
            # and give no answer
            return None
        # whatever happens
        finally:
            # let go
            server.detach()

    @contacts.export
    def ingest(self, paths, day=None, **kwds):
        """
        Load the rows of the csv files among {paths}, and in the folders among them, into the
        tables the files are named after; an entry whose file does not say when it takes effect
        takes effect on {day}, the day of the ingestion unless given

        Each file is loaded in a transaction of its own; a row that cannot be read, or that the
        database refuses, is reported and skipped, and the rest of its file is loaded. The
        summary of each file is handed back
        """
        # the day entries take effect, when their files do not say
        day = datetime.date.today() if day is None else day
        # find the files, by the table they are named after
        files = self.locate(paths=paths)
        # the summaries, by file
        summaries = {}
        # connect
        server = self.store.server().attach()
        # carefully
        try:
            # go through my tables, each after the ones it refers to, so that the rows a file
            # refers to are in by the time it is loaded
            for table in self.tables:
                # load each of the files named after it
                for path in files.get(table, ()):
                    # and keep its summary
                    summaries[path] = self.load(server=server, table=table, path=path, day=day)
        # whatever happens
        finally:
            # let go
            server.detach()
        # hand off the summaries
        return summaries

    @contacts.export
    def report(self, day=None, **kwds):
        """
        Gather what is in effect on {day}, today unless given: the people with the ways to reach
        them, the companies with the people in them, and the products with what they sell and
        cost for
        """
        # the day of the report
        day = datetime.date.today() if day is None else day
        # connect
        server = self.store.server().attach()
        # carefully
        try:
            # gather the people
            people = self.people(server=server, day=day)
            # the companies
            companies = self.companies(server=server, day=day)
            # and the products
            products = self.products(server=server, day=day)
        # whatever happens
        finally:
            # let go
            server.detach()
        # hand off the report
        return {"day": day, "people": people, "companies": companies, "products": products}

    @contacts.export
    def move(self, source, **kwds):
        """
        Copy the contact list kept in {source}, another store, into mine, which is made if it is
        missing and must not have the tables yet
        """
        # make my store, unless it is there
        self.store.init()
        # if it does not take connections
        if not self.store.ready():
            # it has said why
            return self
        # if there is no contact list to copy
        if not source.ready():
            # make a channel
            channel = journal.error("contacts.move")
            # say what is wrong
            channel.log(f"there is no contact list in {source.status()['database']}")
            # and do nothing
            return self
        # connect to the source
        origin = source.server().attach()
        # and to my store
        target = self.store.server().attach()
        # carefully
        try:
            # make my tables, with the rows, keys and indexes they have in the source
            target.reproduce(source=origin, tables=self.tables)
            # the version of the tables the source records
            version = self.history.recorded(server=origin)
            # when it records one
            if version is not None:
                # is mine too
                self.history.stamp(server=target, version=version)
        # whatever happens
        finally:
            # let go of my store
            target.detach()
            # and of the source
            origin.detach()
        # all done
        return self

    # ingestion
    def locate(self, paths):
        """
        Sort the csv files among {paths}, and in the folders among them, by the table each one is
        named after; the others are reported and left out
        """
        # the tables, by name
        tables = {table.pyre_name: table for table in self.tables}
        # the files, by table
        files = {}
        # go through the paths
        for path in map(contacts.primitives.path, paths):
            # a path that is not there
            if not path.exists():
                # make a channel
                channel = journal.error("contacts.ingest")
                # say what is wrong
                channel.log(f"'{path}' does not exist")
                # and move on
                continue
            # a folder contributes its csv files, in the order of their names, and the rest are
            # files to load
            candidates = (
                sorted(entry for entry in path.contents if entry.suffix == ".csv")
                if path.isDirectory()
                else [path]
            )
            # go through them
            for candidate in candidates:
                # find the table it is named after
                table = tables.get(candidate.stem)
                # if there is none
                if table is None:
                    # make a channel
                    channel = journal.error("contacts.ingest")
                    # say what is wrong
                    channel.log(f"'{candidate}' is named after none of the tables")
                    # and move on
                    continue
                # otherwise, file it under its table
                files.setdefault(table, []).append(candidate)
        # hand off the files
        return files

    def load(self, server, table, path, day):
        """
        Load the rows of {table} in the csv file {path}, in a transaction of its own, through
        {server}; entries whose file does not say when they take effect take effect on {day}
        """
        # the summary of the file: the rows written over, the entries added, those that lapsed,
        # and those in effect already, along with the rows that were skipped
        summary = {"written": 0, "added": [], "closed": [], "kept": 0, "skipped": 0}
        # read the rows that can be read
        records = self.read(table=table, path=path, day=day, summary=summary)
        # in a transaction of its own
        with server:
            # a table of entries that are in effect for a while
            if issubclass(table, contacts.schema.Temporary):
                # keeps its history
                self.settle(server=server, table=table, path=path, records=records, summary=summary)
            # and the others
            else:
                # are written over
                self.write(server=server, table=table, path=path, records=records, summary=summary)
        # hand off the summary
        return summary

    def read(self, table, path, day, summary):
        """
        Read the rows of {table} in the csv file {path}, each paired with its line; a row that
        cannot be read is reported, and counted in {summary}
        """
        # the rows, with their lines
        records = []
        # make a reader
        reader = contacts.records.csv()
        # carefully
        try:
            # go through the rows, counting the lines after the one with the headers
            for line, row in enumerate(reader.read(layout=table, uri=str(path)), start=2):
                # turn the row into a record
                record = self.convert(table=table, path=path, line=line, row=row, day=day)
                # a row that cannot be read
                if record is None:
                    # is counted
                    summary["skipped"] += 1
                    # and skipped
                    continue
                # the others are kept, along with their line
                records.append((line, record))
        # a file whose headers do not fit the table
        except contacts.records.exceptions.RecordError as error:
            # make a channel
            channel = journal.error("contacts.ingest")
            # say what is wrong
            channel.log(f"{path}: {error}")
        # hand off the rows
        return records

    def convert(self, table, path, line, row, day):
        """
        Turn {row}, the values of the columns of {table} on {line} of {path}, as the reader made
        them, into a record; a column the file lacks takes the default of its field, since the
        book compares its records with the rows it holds, a default of {NULL} is a value nobody
        knows, and an entry that does not say when it takes effect takes effect on {day}
        """
        # the values, by field
        values = {}
        # go through the fields and the values of their columns
        for field, text in zip(table.pyre_measures, row):
            # a column the file lacks
            if text is contacts.db.default:
                # takes the default of its field
                text = field.default
            # the default {NULL}
            if text is contacts.db.null:
                # holds a value nobody knows
                text = None
            # carefully
            try:
                # convert the text into the type of the field
                values[field.name] = field.process(text)
            # if it cannot be converted
            except (
                contacts.schemata.exceptions.SchemaError,
                contacts.constraints.exceptions.ConstraintViolationError,
            ) as error:
                # make a channel
                channel = journal.error("contacts.ingest")
                # say where the problem is, and what it is
                channel.log(f"{path}, line {line}, column '{field.name}': {error}; skipped")
                # and skip the row
                return None
        # an entry that is in effect for a while, whose file does not say when it takes effect
        if issubclass(table, contacts.schema.Temporary) and values["effective"] is None:
            # takes effect on the day of the ingestion
            values["effective"] = day
        # make the record
        return table.pyre_immutable(**values)

    def write(self, server, table, path, records, summary):
        """
        Write {records} of {table}, read from {path}, over the rows they match, or add them; a row
        matches the record whose owners it shares, or, for a table without owners, its key
        """
        # the fields that find the row a record matches, or the primary key when there are none
        key = tuple(getattr(table, name) for name in table.owners) or None
        # go through the records
        for line, record in records:
            # carefully
            try:
                # in a block of its own, so that a refusal leaves the rest of the file alone
                with server:
                    # write the record over the row it matches, or add it
                    server.insert(record, existing="replace", key=key)
            # if the database refuses it
            except contacts.db.exceptions.DatabaseError as error:
                # report it
                self.refused(path=path, lines=(line,), error=error)
                # count it
                summary["skipped"] += 1
                # and move on
                continue
            # count the rows that made it
            summary["written"] += 1
        # all done
        return summary

    def settle(self, server, table, path, records, summary):
        """
        Bring the entries of {table} in line with {records}, read from {path}, one owner at a
        time: the entries in effect that the records no longer give lapse, and the records that
        are not in the table are added
        """
        # the records, by owner, in the order of the file
        owners = {}
        # go through them
        for line, record in records:
            # and file each one under its owner
            owners.setdefault(self.owner(table=table, record=record), []).append((line, record))
        # go through the owners
        for owner, entries in owners.items():
            # carefully
            try:
                # in a block of its own, so that a refusal leaves the other owners alone
                with server:
                    # bring the entries of the owner in line
                    closed, added, kept = self.reconcile(
                        server=server, table=table, owner=owner, entries=entries
                    )
            # if the database refuses them
            except contacts.db.exceptions.DatabaseError as error:
                # report it
                self.refused(path=path, lines=[line for line, record in entries], error=error)
                # count the rows that did not make it
                summary["skipped"] += len(entries)
                # and move on
                continue
            # record the entries that lapsed
            summary["closed"] += closed
            # the ones that were added
            summary["added"] += added
            # and count the ones that were there already
            summary["kept"] += kept
        # all done
        return summary

    def reconcile(self, server, table, owner, entries):
        """
        Bring the entries of {table} that belong to {owner} in line with {entries}, its records
        paired with their lines: the ones in effect that {entries} no longer give lapse on the day
        the latest of the new ones takes effect, and the ones the table lacks are added; the
        entries that lapsed, the ones added, and the number of the ones that were there already
        are handed back
        """
        # the records of the entries in effect
        current = [record for line, record in entries if record.until is None]
        # and of the ones that lapsed already
        lapsed = [record for line, record in entries if record.until is not None]
        # the entries that lapse
        closed = []
        # if the owner has entries in effect
        if current:
            # an update that sets the day the replaced entries lapse
            template = contacts.db.template(table)
            # which is the latest day one of the entries that replace them takes effect
            template.until = max(record.effective for record in current)
            # the entries of the owner that are in effect
            condition = self.belongs(table=table, owner=owner) & contacts.db.isNull(table.until)
            # and that none of the current records gives
            for record in current:
                # hold anything but what it says
                condition = condition & contacts.db.negation(self.says(table=table, record=record))
            # close them, and keep them
            closed = server.update((template, condition), returning=table)
        # the entries added
        added = []
        # and the number of those that were there
        kept = 0
        # go through the records
        for record in current + lapsed:
            # a record that is in the table already
            if self.recorded(server=server, table=table, record=record):
                # is counted
                kept += 1
                # and left alone
                continue
            # the others are added, and come back with the key the server assigned them
            added += server.insert(record, returning=table)
        # hand off the outcome
        return closed, added, kept

    def owner(self, table, record):
        """
        The values of the fields of {table} that say whose entry {record} is
        """
        # read them off the record
        return tuple(getattr(record, name) for name in table.owners)

    def belongs(self, table, owner):
        """
        Build the predicate that holds for the entries of {table} that belong to {owner}, the
        values of its owners
        """
        # the entry has each of the owner's values
        return self.conjunction(
            self.holds(field=getattr(table, name), value=value)
            for name, value in zip(table.owners, owner)
        )

    def says(self, table, record):
        """
        Build the predicate that holds for the entries of {table} that belong to the owner of
        {record} and say what it says
        """
        # the entry has each of the values of the owners and the contents of the record
        return self.conjunction(
            self.holds(field=getattr(table, name), value=getattr(record, name))
            for name in table.owners + table.contents
        )

    def recorded(self, server, table, record):
        """
        Check whether {table} has the entry {record}: one that says what it says and is in
        effect, when the record is in effect, or one that says what it says over the same
        period, when the record has lapsed
        """
        # an entry that says what the record says
        condition = self.says(table=table, record=record)
        # a record in effect
        if record.until is None:
            # matches the entry that is in effect, whenever it took effect
            condition = condition & contacts.db.isNull(table.until)
        # and one that lapsed
        else:
            # matches the entry that took effect on the same day
            condition = condition & (table.effective == record.effective)
            # and lapsed on the same day
            condition = condition & (table.until == record.until)
        # look for it
        return bool(self.entries(server=server, table=table, condition=condition))

    def entries(self, server, table, condition):
        """
        Select the days the entries of {table} that satisfy {condition} take effect
        """

        # a query that names the table after itself, so the references to its fields in
        # {condition} read as they are
        class Entries(contacts.db.query, **{table.pyre_name: table}):
            """
            The entries that satisfy the condition
            """

            # the day each one takes effect
            effective = table.effective
            # and the condition they satisfy
            where = condition

        # run it
        return list(server.select(Entries))

    def holds(self, field, value):
        """
        Build the predicate that holds for the rows whose {field} holds {value}, which is the
        absence of a value when {value} is {None}
        """
        # an unknown value
        if value is None:
            # is held by the rows that have none
            return contacts.db.isNull(field)
        # and the others by the rows that have it
        return field == value

    def conjunction(self, predicates):
        """
        Build the predicate that holds when every one of {predicates} does
        """
        # fold them together
        return functools.reduce(operator.and_, predicates)

    def refused(self, path, lines, error):
        """
        Report that the database refused the rows on {lines} of {path}, for the reason in {error}
        """
        # one line, or several
        label = "line" if len(lines) == 1 else "lines"
        # in order
        numbers = ", ".join(str(line) for line in lines)
        # make a channel
        channel = journal.error("contacts.ingest")
        # say which rows, and why
        channel.log(f"{path}, {label} {numbers}: {error.diagnostic}; skipped")
        # all done
        return

    # the report
    def current(self, entry, day):
        """
        Build the predicate that holds for the rows of {entry} that are in effect on {day}
        """
        # an entry that has taken effect, and has not lapsed yet
        return (entry.effective <= day) & (contacts.db.isNull(entry.until) | (entry.until > day))

    def people(self, server, day):
        """
        Gather the people, each with the addresses, emails and telephones in effect on {day}
        """
        # the tables
        schema = contacts.schema
        # the people, by key, in order
        people = {}
        # and what the report lists for each one
        lists = ("addresses", "emails", "phones")

        # each person with the addresses in effect
        class Addresses(contacts.db.query, person=schema.Person, entry=schema.PersonalLocation):
            """
            The people, with their addresses
            """

            # the key of the person
            id = person.id
            # the name
            name = person.name
            # the street address
            address1 = entry.address1
            # the rest of it
            address2 = entry.address2
            # and the country
            country = entry.country
            # of the addresses of the person that are in effect
            joins = contacts.db.leftJoin(
                entry, on=(entry.person == person.id) & self.current(entry=entry, day=day)
            )
            # in the order of the people and their addresses
            order = (id, address1)

        # each person with the emails in effect
        class Emails(contacts.db.query, person=schema.Person, entry=schema.PersonalEmail):
            """
            The people, with their emails
            """

            # the key of the person
            id = person.id
            # the name
            name = person.name
            # and the address
            email = entry.email
            # of the emails of the person that are in effect
            joins = contacts.db.leftJoin(
                entry, on=(entry.person == person.id) & self.current(entry=entry, day=day)
            )
            # in the order of the people and their emails
            order = (id, email)

        # each person with the telephones in effect
        class Phones(contacts.db.query, person=schema.Person, entry=schema.PersonalPhone):
            """
            The people, with their telephones
            """

            # the key of the person
            id = person.id
            # the name
            name = person.name
            # the number
            number = entry.number
            # and the extension
            extension = entry.extension
            # of the telephones of the person that are in effect
            joins = contacts.db.leftJoin(
                entry, on=(entry.person == person.id) & self.current(entry=entry, day=day)
            )
            # in the order of the people and their numbers
            order = (id, number)

        # go through the people with their addresses
        for row in server.select(Addresses):
            # make room for each person
            found = self.entry(table=people, key=row.id, name=row.name, lists=lists)
            # and add the address the person has, if any
            if row.address1 is not None:
                # as its lines
                found["addresses"].append((row.address1, row.address2, row.country))
        # go through the people with their emails
        for row in server.select(Emails):
            # find each person
            found = self.entry(table=people, key=row.id, name=row.name, lists=lists)
            # and add the email the person has, if any
            if row.email is not None:
                # as it is
                found["emails"].append(row.email)
        # go through the people with their telephones
        for row in server.select(Phones):
            # find each person
            found = self.entry(table=people, key=row.id, name=row.name, lists=lists)
            # and add the telephone the person has, if any
            if row.number is not None:
                # with its extension
                found["phones"].append((row.number, row.extension))
        # hand off the people, in order
        return list(people.values())

    def companies(self, server, day):
        """
        Gather the companies, each with its employees and the representatives in effect on {day}
        """
        # the tables
        schema = contacts.schema
        # the companies, by key, in order
        companies = {}
        # and what the report lists for each one
        lists = ("employees", "representatives")

        # each company with its employees
        class Employees(
            contacts.db.query,
            company=schema.Company,
            position=schema.Employee,
            person=schema.Person,
        ):
            """
            The companies, with their employees
            """

            # the key of the company
            id = company.id
            # the name
            name = company.name
            # the name of the employee
            employee = person.name
            # and the position
            title = position.position
            # of the positions in the company, and the people who hold them
            joins = (
                contacts.db.leftJoin(position, on=position.company == company.id),
                contacts.db.leftJoin(person, on=person.id == position.person),
            )
            # in the order of the companies and their employees
            order = (id, employee)

        # each company with the representatives in effect
        class Representatives(
            contacts.db.query,
            company=schema.Company,
            entry=schema.Representative,
            person=schema.Person,
        ):
            """
            The companies, with their representatives
            """

            # the key of the company
            id = company.id
            # the name
            name = company.name
            # the name of the representative
            representative = person.name
            # and the title
            title = entry.title
            # of the representatives of the company that are in effect, and who they are
            joins = (
                contacts.db.leftJoin(
                    entry, on=(entry.company == company.id) & self.current(entry=entry, day=day)
                ),
                contacts.db.leftJoin(person, on=person.id == entry.person),
            )
            # in the order of the companies and their representatives
            order = (id, representative)

        # go through the companies with their employees
        for row in server.select(Employees):
            # make room for each company
            found = self.entry(table=companies, key=row.id, name=row.name, lists=lists)
            # and add the employee, if any
            if row.employee is not None:
                # with the position
                found["employees"].append((row.employee, row.title))
        # go through the companies with their representatives
        for row in server.select(Representatives):
            # find each company
            found = self.entry(table=companies, key=row.id, name=row.name, lists=lists)
            # and add the representative, if any
            if row.representative is not None:
                # with the title
                found["representatives"].append((row.representative, row.title))
        # hand off the companies, in order
        return list(companies.values())

    def products(self, server, day):
        """
        Gather the products, each with its price and its cost from each supplier in effect on
        {day}
        """
        # the tables
        schema = contacts.schema
        # the products, by key, in order
        products = {}
        # and what the report lists for each one
        lists = ("prices", "costs")

        # each product with the prices in effect
        class Prices(contacts.db.query, product=schema.Product, entry=schema.Price):
            """
            The products, with their prices
            """

            # the key of the product
            id = product.sku
            # the name
            name = product.name
            # the price
            price = entry.price
            # and its unit
            unit = entry.unit
            # of the prices of the product that are in effect
            joins = contacts.db.leftJoin(
                entry, on=(entry.product == product.sku) & self.current(entry=entry, day=day)
            )
            # in the order of the products
            order = (id, price)

        # each product with the costs in effect
        class Costs(
            contacts.db.query,
            product=schema.Product,
            entry=schema.Cost,
            supplier=schema.Company,
        ):
            """
            The products, with what their suppliers charge for them
            """

            # the key of the product
            id = product.sku
            # the name
            name = product.name
            # the name of the supplier
            company = supplier.name
            # the cost
            cost = entry.cost
            # and its unit
            unit = entry.unit
            # of the costs of the product that are in effect, and who supplies it
            joins = (
                contacts.db.leftJoin(
                    entry, on=(entry.product == product.sku) & self.current(entry=entry, day=day)
                ),
                contacts.db.leftJoin(supplier, on=supplier.id == entry.supplier),
            )
            # in the order of the products and their suppliers
            order = (id, company)

        # go through the products with their prices
        for row in server.select(Prices):
            # make room for each product
            found = self.entry(table=products, key=row.id, name=row.name, lists=lists)
            # and add the price, if any
            if row.price is not None:
                # with its unit
                found["prices"].append((row.price, row.unit))
        # go through the products with their costs
        for row in server.select(Costs):
            # find each product
            found = self.entry(table=products, key=row.id, name=row.name, lists=lists)
            # and add the cost, if any
            if row.cost is not None:
                # with its supplier and unit
                found["costs"].append((row.company, row.cost, row.unit))
        # hand off the products, in order
        return list(products.values())

    def entry(self, table, key, name, lists):
        """
        Find the entry of the report under {key} in {table}, making one named {name}, with an
        empty list under each of the names in {lists}, when there is none
        """
        # if it is there
        if key in table:
            # hand it off
            return table[key]
        # otherwise, make one
        entry = {"id": key, "name": name}
        # with its lists
        entry.update((label, []) for label in lists)
        # file it
        table[key] = entry
        # and hand it off
        return entry


# end of file
