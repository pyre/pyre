<!--
-*- markdown -*-
-*- coding: utf-8 -*-

michael a.g. aïvázis <michael.aivazis@para-sim.com>
(c) 1998-2026 all rights reserved
-->

# contacts

`contacts` keeps a contact list in a database: people and companies, the addresses, emails,
telephones and web sites that reach them, the positions people hold in companies, the people who
represent companies, and the products companies sell, with what they sell and cost for. It makes
and runs the database, loads the contacts from csv files, and reports what is in effect on a
given day.

It is the reference example of `pyre.db`, and uses most of it: tables composed from mixins,
references, unique groups, checks and indexes; queries with left joins and predicates built from
comparisons and tests for `NULL`; upserts; updates and inserts that hand back the rows they
change; transactions and savepoints; a postgres cluster the application makes and runs on its
own socket; a sqlite file in its place; and the copy of a database from one back end into the
other.

## Layout

- `contacts/schema/`: the tables. `Temporary`, `Location`, `Email`, `PhoneNumber` and `URL` are
  mixins, tables without an `id` that contribute their fields, keys, checks and indexes to the
  tables derived from them (see *Tables without an id* in `doc/db.md` of pyre).
- `contacts/stores/`: where a contact list is kept. `postgres` holds it in a database of its own
  in the cluster `contacts.stores.cluster` makes and runs; `sqlite` holds it in a file.
- `contacts/Book.py`: the contact list. Everything the application does is here: making the
  database, loading files, reporting, copying.
- `contacts/shells/` and `contacts/cli/`: the application `contacts` and its commands, which only
  present what the book does.
- `bin/contacts`: the driver of the application.
- `data/`: a sample of fictional contacts, one csv file per table.
- `tests/contacts.pkg/`: the test suite.

## Building

The example builds with mm against the pyre installed in the same prefix, so pyre is built first
in the same build context. From the top of the example:

```
mm                      # install the package and the application
mm contacts.pkg.tests   # run the test suite
mm builder.info         # show where it all went
```

The driver that runs a postgres cluster of its own, `tests/contacts.pkg/postgres/cycle.py`, needs
`initdb` and `pg_ctl`; the suite finds them on the `PATH`, and skips the driver when they are
missing or the build runs as root.

## The files

Each csv file is named after the table its rows go to, and its first line names the columns.
A column a file leaves out takes its default. An empty cell is a value nobody knows, in every
column; a quoted empty cell, `""`, is empty text.

- `people.csv`, `companies.csv` and `products.csv` give the keys of their rows; loading them
  again writes over the rows with the same keys.
- `employees.csv` gives the position of a person in a company; loading it again writes over the
  position of the person in the company.
- The other files hold entries that are in effect for a while: addresses, emails, telephones,
  faxes and web sites, representatives, prices and costs. Each entry belongs to an owner, the
  person, company or product it is about, and the server assigns its key. `effective` says when
  it takes effect, the day of the load unless the file says otherwise, and `until` when it
  lapsed, empty while it is in effect.

Loading entries again keeps their history: for each owner in the file, the entries in effect that
the file no longer gives lapse on the day the latest of its new entries takes effect, the entries
the database does not have are added, and the rest are left alone. A row that cannot be read, or
that the database refuses, is reported with its file and line, and skipped; each file is loaded
in a transaction of its own. The reports go to the error channel `contacts.ingest`, which the
example's own configuration, `share/contacts/contacts.yaml`, makes not fatal, so a load reports
every bad row and goes on. To stop at the first one instead, make the channel fatal on the
command line, with `--contacts.journal.error.contacts.ingest.fatal=yes`.

## A walk through it

Work in a folder of your own. A contact list in a sqlite file needs no server; say so in a file
`contacts.yaml` in that folder:

```yaml
book:
    store: sqlite
    store.database: contacts.sql
```

Make the database and its tables, and see where it stands:

```
contacts cluster init
contacts cluster status
```

Load the sample, which says what each file did:

```
contacts load ~/dv/pyre/examples/contacts.pyre/data
```

and load it again, which changes nothing. Report what is in effect today:

```
contacts report
```

The report lists the people with their addresses, emails and telephones, the companies with
their employees and representatives, and the products with their price and the cost from each
supplier. One person changed email in 2024, and one company changed representatives at the end
of 2023, so the old entries are in the database but not in the report.

Without `contacts.yaml`, the contact list lives in a postgres cluster of its own, with its data in
`~/.local/share/contacts/cluster` and its server listening on a socket in `~/.local/share/contacts`
only, as the user `contacts`:

```
contacts move              # make the cluster, start its server, and copy contacts.sql into it
contacts report
contacts cluster stop
```

Where the cluster lives is a setting like any other; a `contacts.yaml` that keeps it in the
working folder, with a server that need not survive a crash, reads

```yaml
book:
    store.cluster.data: /path/to/folder/cluster
    store.cluster.socket: /path/to/folder/socket
    store.cluster.durable: no
```

`move` makes the cluster and the database when they are missing, and copies every table, with
its rows, keys and indexes, from the store named by `--source`, the sqlite file `contacts.sql`
unless told otherwise, into the database, which must not have the tables yet.
`contacts cluster init` makes an empty contact list instead, tables and all, and
`contacts cluster remove --disposable=yes` deletes the cluster with everything in it; without the
setting, a cluster that is not marked `disposable` in its own settings is left as it is.
`contacts cluster restart` stops the server and starts it again, on the same cluster.

`contacts` alone lists the commands, and `contacts <command> --help` the settings of each one.


<!-- end of file -->
