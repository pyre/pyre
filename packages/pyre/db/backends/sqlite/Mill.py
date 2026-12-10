# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# externals
import sqlite3

# my superclass
from ..standard import Mill as standard

# the local exceptions
from ... import exceptions

# the words my language reserves
from . import keywords

# the type declarators of my columns
from .Columns import Columns

# and the literals of their values
from .Literals import Literals

# and the values of statements that travel beside them
from .Parameters import Parameters


# declaration
class Mill(standard.Mill, family="pyre.db.dialects.sqlite"):
    """
    Generate SQL statements in the dialect of sqlite: standard SQL, except where sqlite departs
    from it
    """

    # the name of my language, for the explanations of refusals
    dialect = "sqlite"
    # the words it reserves, which a name must be quoted to use
    reserved = keywords.reserved
    # the words that make a creation conditional on the absence of what it creates
    ifMissing = "IF NOT EXISTS"
    # and a removal conditional on the presence of what it removes
    ifPresent = "IF EXISTS"
    # sqlite has indexes
    hasIndexes = True
    # and takes the id a row brings without being told to, so it has no words for it
    hasOverriding = False
    # a table gets its references when it is made, since sqlite cannot add one later
    addsReferences = False
    # nor a check
    addsChecks = False
    # the version of the library python talks to, which decides what else it has
    version = sqlite3.sqlite_version_info
    # the versions that bring the features that came late: statements that return the rows they
    # change
    returningSince = (3, 35)
    # and inserts that may meet the rows that are there already
    conflictSince = (3, 24)
    # the renaming of columns
    renameSince = (3, 25)
    # and their removal
    dropSince = (3, 35)

    # what my library has
    @property
    def hasReturning(self):
        """
        Whether my library lets a statement return the rows it changes
        """
        # it does, from the version that brought it on
        return self.version >= self.returningSince

    @property
    def hasConflict(self):
        """
        Whether my library lets an insert meet the rows that are there already
        """
        # it does, from the version that brought it on
        return self.version >= self.conflictSince

    # the visitor that builds the type declarators of my columns
    columns = Columns
    # and the one that renders the literals of their values
    literals = Literals
    # and the one that keeps the values of a statement that travel beside it
    placeholders = Parameters

    # transactions
    def transaction(self):
        """
        Generate the SQL statement that initiates a transaction block
        """
        # every statement starts at the margin
        self.margin()
        # sqlite begins its transactions its own way
        yield self.place("BEGIN TRANSACTION;")
        # all done
        return

    # identities
    def restartIdentity(self, table, field, start):
        """
        Generate the SQL statements that make sqlite assign the values of {field}, the id of the
        rows of {table}, from {start} on: none, since the next id follows the largest there is
        """
        # there is nothing to say
        yield from ()
        # all done
        return

    # changes of tables that exist
    def addColumn(self, table, field, required=True):
        """
        Build the statement that adds {field}, a column of {table}, to the table as it stands in
        sqlite, which adds neither keys nor columns whose values are unique, and a column that
        insists on a value only with a default to give the rows there already
        """
        # a key, or a column whose values are unique
        if field._primary or field._unique:
            # cannot be added
            raise exceptions.NotSupportedError(
                diagnostic=(
                    f"{self.dialect} cannot add the column {table.pyre_name}.{field.name}, whose"
                    f" values are unique, to a table that exists already"
                ),
                table=table.pyre_name,
                column=field.name,
            )
        # a column that insists on a value
        if field._notNull and required and field.default is None:
            # needs a default for the rows there already
            raise exceptions.NotSupportedError(
                diagnostic=(
                    f"{self.dialect} cannot add the column {table.pyre_name}.{field.name}, which"
                    f" insists on a value, without a default"
                ),
                table=table.pyre_name,
                column=field.name,
            )
        # the others are added as standard SQL adds them
        yield from super().addColumn(table=table, field=field, required=required)
        # all done
        return

    def requireColumn(self, table, field):
        """
        Refuse to make {field}, a column of {table}, insist on a value, since sqlite cannot change
        a column
        """
        # say so
        raise exceptions.NotSupportedError(
            diagnostic=(
                f"{self.dialect} cannot make the column {table.pyre_name}.{field.name} insist on"
                f" a value once it exists"
            ),
            table=table.pyre_name,
            column=field.name,
        )

    def dropColumn(self, table, name):
        """
        Build the statement that removes the column {name} from {table}, which my library does
        only from the version that brought it
        """
        # a library that cannot
        if self.version < self.dropSince:
            # says so, and which version it would take
            raise exceptions.NotSupportedError(
                diagnostic=(
                    f"{self._library()} cannot remove a column; it needs"
                    f" {self._release(self.dropSince)}"
                )
            )
        # the others remove it as standard SQL does
        yield from super().dropColumn(table=table, name=name)
        # all done
        return

    def renameColumn(self, table, name, field):
        """
        Build the statement that renames the column {name} of {table} after {field}, which my
        library does only from the version that brought it
        """
        # a library that cannot
        if self.version < self.renameSince:
            # says so, and which version it would take
            raise exceptions.NotSupportedError(
                diagnostic=(
                    f"{self._library()} cannot rename a column; it needs"
                    f" {self._release(self.renameSince)}"
                )
            )
        # the others rename it as standard SQL does
        yield from super().renameColumn(table=table, name=name, field=field)
        # all done
        return

    def addUnique(self, table, fields, name=None):
        """
        Build the statement that requires the values of {fields}, references to columns of
        {table}, to be unique together across its rows; sqlite adds no constraint to a table that
        exists, so the rule is a unique index, named after the table and the fields unless it is
        given {name}
        """
        # the columns the references name
        fields = tuple(reference.field for reference in fields)
        # the name of the index
        name = (
            name
            if name is not None
            else self.uniqueName(table=table, columns=[field.name for field in fields])
        )
        # the fields, in order
        columns = ", ".join(self.identifier(field.name) for field in fields)
        # only a table with an id is on the database
        table.pyre_landing(action="changed")
        # every statement starts at the margin
        self.margin()
        # build the statement
        yield self.place(
            f"CREATE UNIQUE INDEX {self.identifier(name)}"
            f" ON {self.identifier(table.pyre_name)} ({columns});"
        )
        # all done
        return

    def dropConstraint(self, table, name):
        """
        Refuse to remove the constraint {name} from {table}, since sqlite cannot change the
        constraints of a table that exists; a unique rule it added is an index, dropped as one
        """
        # say so
        raise exceptions.NotSupportedError(
            diagnostic=(
                f"{self.dialect} cannot remove the constraint {name} from the table"
                f" {table.pyre_name}, which exists already"
            ),
            table=table.pyre_name,
        )

    # names
    def uniqueName(self, table, columns):
        """
        Name the index that keeps the values of {columns}, names of columns of {table}, unique
        together, when it is added to the table once it exists; postgres names such a
        constraint the same way
        """
        # the table, the columns, and what the rule is
        return "_".join([table.pyre_name, *columns, "key"])

    # implementation details
    def _default(self, table, column):
        """
        Build the declaration of the default of {column} of {table}, if it has one
        """
        # sqlite assigns the values only of the column that is the whole primary key of its
        # table, the id of the row
        alone = table.pyre_key() == (column,)
        # a column whose values the server assigns
        if column._autogenerated:
            # must be it
            if not alone:
                # or sqlite cannot assign its values
                raise exceptions.NotSupportedError(
                    diagnostic=(
                        f"the column {table.pyre_name}.{column.name} is not the whole primary key"
                        f" of its table, so {self.dialect} cannot assign its values"
                    ),
                    table=table.pyre_name,
                    column=column.name,
                )
            # and declares nothing, since being the id of the row is the whole of it
            return ""
        # the others are declared as standard SQL declares them
        return super()._default(table=table, column=column)

    def _paging(self, limit, offset, parameters=None):
        """
        Generate the clause that skips the first {offset} rows of a selection and keeps at most
        {limit} of the rest; sqlite knows only {LIMIT} and {OFFSET}; a bound that is a slot goes
        to {parameters}, when it is given
        """
        # a selection without bounds
        if limit is None and offset is None:
            # needs no clause
            return
        # sqlite has no offset without a limit, and takes a negative one for no limit at all
        clause = f"LIMIT {-1 if limit is None else self._count(value=limit, parameters=parameters)}"
        # skipping rows
        if offset is not None:
            # says how many
            clause += f" OFFSET {self._count(value=offset, parameters=parameters)}"
        # hand it over
        yield clause
        # all done
        return

    def _returning(self, returning):
        """
        Build the clause that returns the columns of {returning} from the rows a statement
        changes, which my library has only from the version that brought it
        """
        # a library without the clause
        if not self.hasReturning:
            # cannot say it, and says which version it would take
            raise exceptions.NotSupportedError(
                diagnostic=(
                    f"{self._library()} has no syntax that returns the rows a statement changes;"
                    f" it needs {self._release(self.returningSince)}"
                )
            )
        # the others write it as standard SQL would
        return super()._returning(returning=returning)

    def _merge(self, records, existing, key, parameters=None, generated=None):
        """
        Refuse to merge {records}: sqlite has no {MERGE}, and a library that gets here has no
        {ON CONFLICT} either
        """
        # say so, and which version it would take
        raise exceptions.NotSupportedError(
            diagnostic=(
                f"{self._library()} has no syntax that keeps or replaces the rows that are there"
                f" already; it needs {self._release(self.conflictSince)}"
            )
        )

    def _library(self):
        """
        Name my library and its version, for the explanations of refusals
        """
        # easy enough
        return f"{self.dialect} {self._release(self.version)}"

    def _release(self, version):
        """
        Render {version}, a tuple of numbers, the way sqlite writes it
        """
        # with dots between the numbers
        return ".".join(str(number) for number in version)

    def _insertColumns(self, table, record):
        """
        Generate the columns of {table} that {record} names in an insert, with their values
        """
        # sqlite has no {DEFAULT} among the values of an insert, so it names only the columns
        # the record gives values for
        yield from self._givenColumns(table=table, record=record)
        # all done
        return


# end of file
