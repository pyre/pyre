# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# metaclass
from .Schemer import Schemer

# superclass
from ... import records

# the indexes over my fields
from .Index import Index

# the references to my fields
from .FieldReference import FieldReference


# declaration
class Table(records.record, metaclass=Schemer):
    """
    Base class for database table declarations
    """

    # constants
    from .literals import default, null
    from ..queries.expressions import IsNull as isNull, IsNotNull as isNotNull

    # interface
    # declaration decorators
    @classmethod
    def pyre_primaryKey(cls, reference):
        """
        Add the field of {reference} to my primary key, after the ones added before it
        """
        # get the field
        field = reference.field
        # a field already in the key
        if any(key is field for key in cls._pyre_primaryKeys):
            # stays where it is
            return cls
        # a table whose columns are marked as its key
        if any(column._primary for column in cls.pyre_fields):
            # has a key already, so a second one is a mistake in its declaration
            cls._pyre_keysClash()
        # the others are added at the end
        cls._pyre_primaryKeys.append(field)
        # and the fields of the key refuse {NULL}
        field.optional = False
        # and return
        return cls

    @classmethod
    def pyre_unique(cls, *references, name=None):
        """
        Require that the fields of {references} be unique together across my rows; each call
        makes a constraint of its own, which goes by {name} when it is given one
        """
        # record the fields, as one constraint, along with its name
        cls._pyre_uniqueKeys.append((tuple(reference.field for reference in references), name))
        # and return
        return cls

    @classmethod
    def pyre_index(cls, *references, unique=False, where=None, name=None):
        """
        Index my rows by the fields of {references}, in order; {unique} forbids two rows to share
        their values, {where} restricts the index to the rows that pass it, and {name} replaces
        the one made of my name and those of the fields; each call makes an index of its own
        """
        # record the index
        cls._pyre_indexes.append(
            Index(
                fields=tuple(reference.field for reference in references),
                unique=unique,
                where=where,
                name=name,
            )
        )
        # and return
        return cls

    @classmethod
    def pyre_foreignKey(cls, field, foreign, name=None, onDelete=None, onUpdate=None):
        """
        Mark {field} as a reference to {foreign}: each is a reference to a field, or a tuple of
        them, of equal length, and the foreign ones are all of one table, whose primary key or
        one of whose unique groups they are; the constraint goes by {name} when it is given one,
        and {onDelete} and {onUpdate} are the actions taken when the rows it refers to go away or
        change their keys
        """
        # my fields that refer to the other table, in order
        fields = cls._pyre_fieldReferences(field)
        # and the fields of the other table they refer to, in the same order
        targets = cls._pyre_fieldReferences(foreign)
        # make sure the reference is one a database can hold
        cls._pyre_checkReference(fields=fields, targets=targets)
        # add an entry to the foreign key list, along with its name and its actions
        cls._pyre_foreignKeys.append((fields, targets, name, onDelete, onUpdate))
        # and return
        return cls

    @classmethod
    def pyre_check(cls, expression, name=None):
        """
        Require my rows to pass {expression}; the constraint goes by {name} when it is given one
        """
        # add {expression} to my pile of constraints, along with its name
        cls._pyre_constraints.append((expression, name))
        # and return
        return cls

    # my key
    @classmethod
    def pyre_key(cls):
        """
        Hand back the fields of my primary key, in order: those {pyre_primaryKey} named, when it
        named any, and the ones marked {primary()} otherwise; a table without a key has none
        """
        # a key declared field by field
        if cls._pyre_primaryKeys:
            # is the key
            return tuple(cls._pyre_primaryKeys)
        # otherwise, the key is made of the marked columns
        return tuple(field for field in cls.pyre_fields if field._primary)

    # landing on the database
    @classmethod
    def pyre_landing(cls, action):
        """
        Make sure i may land on the database, where a statement is about to {action} me: only a
        table declared with an id does; a table without one is a mixin, which contributes its
        fields to the tables derived from it and is never a table of its own
        """
        # a table with an id
        if cls.pyre_id is not None:
            # may land
            return cls
        # what is wrong with the others
        complaint = (
            f"table {cls.pyre_name!r} has no id, so it is a mixin, which cannot be {action}; "
            f"a table lands on the database under the id it is declared with"
        )
        # get the journal
        import journal

        # make a channel
        channel = journal.firewall("pyre.db")
        # and complain
        channel.log(complaint)
        # get the exceptions
        from .. import exceptions

        # past the complaint, the statement is refused, so nothing lands under the name of my
        # class
        raise exceptions.InterfaceError(diagnostic=complaint)

    @classmethod
    def pyre_identifies(cls, fields):
        """
        Decide whether {fields}, a collection of my fields, tell my rows apart: they are my
        primary key, one of my unique groups, a column whose values are unique, or the fields of
        a unique index over all my rows
        """
        # the fields, in no particular order
        fields = set(fields)
        # my primary key
        if fields == set(cls.pyre_key()):
            # tells my rows apart
            return True
        # and so does each of my unique groups
        if any(fields == set(group) for group, _ in cls._pyre_uniqueKeys):
            # so they do
            return True
        # each column whose values are unique
        if any(fields == {column} for column in cls.pyre_fields if column._unique):
            # so they do
            return True
        # and each unique index over all my rows
        return any(
            index.unique and index.where is None and fields == set(index.fields)
            for index in cls._pyre_indexes
        )

    # what i depend on
    @classmethod
    def pyre_referencedTables(cls):
        """
        Build the tables my foreign keys refer to, once each, in the order of their declaration,
        those of my columns first; a reference to myself is left out
        """
        # the tables my columns refer to
        columns = (field._foreign.table for field in cls.pyre_fields if field._foreign)
        # and the ones my own declarations refer to
        declared = (target.table for _, targets, *_ in cls._pyre_foreignKeys for target in targets)
        # the tables, in order, once each
        tables = {}
        # go through both
        for table in (*columns, *declared):
            # a reference to myself
            if table is cls:
                # puts no table before me
                continue
            # and keep the others
            tables[table] = None
        # hand them over
        return tuple(tables)

    # the readers of records
    @classmethod
    def pyre_absent(cls, measure):
        """
        The value of {measure} in the rows of a source that has no column for it: {DEFAULT},
        which leaves the value to the database
        """
        # the column is not given
        return cls.default

    # metaclass decorations; treat as read-only
    pyre_id = None  # the name i land on the database under; a mixin has none

    # implementation details
    @classmethod
    def _pyre_fieldReferences(cls, specification):
        """
        Make a tuple of the references to fields in {specification}, one reference or a sequence
        of them
        """
        # a reference
        if isinstance(specification, FieldReference):
            # makes a tuple of one
            return (specification,)
        # and the others are tuples already
        return tuple(specification)

    @classmethod
    def _pyre_checkReference(cls, fields, targets):
        """
        Report a reference of my {fields} to {targets} that a database cannot hold: one whose
        sides differ in length, one to the fields of several tables, and one to fields that do
        not tell the rows of their table apart; past the reports, the reference is kept as it was
        declared, and the server refuses it
        """
        # get the journal
        import journal

        # the names of my fields
        names = ", ".join(repr(field.field.name) for field in fields)
        # and those of the fields they refer to
        others = ", ".join(repr(target.field.name) for target in targets)
        # the tables of the fields referred to
        tables = {target.table: None for target in targets}
        # sides of different lengths
        if len(fields) != len(targets):
            # make a channel
            channel = journal.firewall("pyre.db")
            # and complain
            channel.log(
                f"table {cls.pyre_name!r} refers with {len(fields)} fields, {names}, to "
                f"{len(targets)}, {others}"
            )
        # fields of several tables
        if len(tables) > 1:
            # make a channel
            channel = journal.firewall("pyre.db")
            # and complain
            channel.log(
                f"table {cls.pyre_name!r} refers with {names} to the fields of the tables "
                f"{', '.join(repr(table.pyre_name) for table in tables)}; a reference is to one "
                f"table"
            )
        # fields of one table
        if len(tables) == 1:
            # get it
            (table,) = tables
            # fields that do not tell its rows apart
            if not table.pyre_identifies(fields=(target.field for target in targets)):
                # make a channel
                channel = journal.firewall("pyre.db")
                # and complain
                channel.log(
                    f"table {cls.pyre_name!r} refers with {names} to {others} of table "
                    f"{table.pyre_name!r}, which are neither its primary key nor one of its "
                    f"unique groups"
                )
        # all done
        return

    @classmethod
    def _pyre_keysClash(cls):
        """
        Report a table that declares its primary key with {pyre_primaryKey} and marks columns as
        {primary()} as well; past the report, the declared key is the key
        """
        # get the journal
        import journal

        # make a channel
        channel = journal.firewall("pyre.db")
        # and complain
        channel.log(
            f"table {cls.pyre_name!r} marks columns as its primary key and declares one with "
            f"'pyre_primaryKey' as well; a table has one primary key, declared one way"
        )
        # all done
        return

    # table attributes that generate the table wide declaration statements; initialized by my
    # metaclass at compile time
    _pyre_primaryKeys = None  # the fields of my primary key, in order
    _pyre_uniqueKeys = None  # the groups of fields whose values are unique across my rows, named
    _pyre_foreignKeys = None  # my references to other tables, named
    _pyre_constraints = None  # the checks my rows must pass, named
    _pyre_indexes = None  # and the indexes over my fields


# end of file
