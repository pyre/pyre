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
        Mark {field} as a reference to {foreign}: {field} is a reference to one of my fields, or
        a tuple of them, and {foreign} is a reference to a field of another table, a tuple of
        them in the same order, or a table, which stands for its primary key; the fields referred
        to are the primary key of their table or one of its unique groups; the constraint goes by
        {name} when it is given one, and {onDelete} and {onUpdate} are the actions taken when the
        rows it refers to go away or change their keys

        The reference is checked when i am made, by which time every table has declared its keys
        """
        # my fields that refer to the other table, in order
        fields = cls._pyre_fieldReferences(field)
        # a table stands for its primary key, which is looked up when the reference is used
        if isinstance(foreign, Schemer):
            # so keep it as it is
            targets = foreign
        # the others name the fields of the other table
        else:
            # in the same order as mine
            targets = cls._pyre_fieldReferences(foreign)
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

    @classmethod
    def pyre_foreignKeys(cls):
        """
        Generate the references {pyre_foreignKey} declared for me, each as my fields, the table
        they refer to, the fields of that table, its name and its actions; a reference to a table
        refers to its primary key as it stands when i am asked
        """
        # go through the declarations
        for fields, foreign, name, onDelete, onUpdate in cls._pyre_foreignKeys:
            # a reference to a table
            if isinstance(foreign, Schemer):
                # refers to its primary key, field by field
                targets = tuple(
                    FieldReference(table=foreign, field=field) for field in foreign.pyre_key()
                )
                # and hand it over
                yield fields, foreign, targets, name, onDelete, onUpdate
                # and move on
                continue
            # the others refer to the table of their first field
            yield fields, foreign[0].table, foreign, name, onDelete, onUpdate
        # all done
        return

    @classmethod
    def pyre_verifyReferences(cls):
        """
        Report each of my references that a database cannot hold, those of my columns and those
        {pyre_foreignKey} declared; a statement that makes me asks, once every table has declared
        its keys, and past the reports the references are kept as they were declared, and the
        server refuses them
        """
        # go through the columns that refer to other tables
        for column in cls.pyre_fields:
            # get the reference
            foreign = column._foreign
            # a column without one
            if foreign is None:
                # has nothing to check
                continue
            # the others refer with themselves to the fields their reference names
            cls._pyre_verifyReference(
                names=(column.name,), table=foreign.table, targets=foreign.targets()
            )
        # and the references declared for the whole table
        for fields, table, targets, *_ in cls.pyre_foreignKeys():
            # refer with their fields to the ones they name
            cls._pyre_verifyReference(
                names=tuple(field.field.name for field in fields), table=table, targets=targets
            )
        # all done
        return cls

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
        declared = (table for _, table, *_ in cls.pyre_foreignKeys())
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
    def _pyre_verifyReference(cls, names, table, targets):
        """
        Report a reference of my fields, named by {names}, to {targets}, the fields of {table},
        that a database cannot hold: one to a table without a primary key, one whose sides differ
        in length, one to the fields of several tables, and one to fields that do not tell the
        rows of their table apart
        """
        # get the journal
        import journal

        # the names of my fields
        mine = ", ".join(repr(name) for name in names)
        # and those of the fields they refer to
        others = ", ".join(repr(target.field.name) for target in targets)
        # the tables of the fields referred to
        tables = {target.table: None for target in targets}
        # a reference to a table without a key
        if not targets:
            # make a channel
            channel = journal.firewall("pyre.db")
            # and complain
            channel.log(
                f"table {cls.pyre_name!r} refers with {mine} to table {table.pyre_name!r}, "
                f"which has no primary key"
            )
            # and move on, since there is nothing else to check
            return
        # sides of different lengths
        if len(names) != len(targets):
            # make a channel
            channel = journal.firewall("pyre.db")
            # and complain
            channel.log(
                f"table {cls.pyre_name!r} refers with {mine} to {others} of table "
                f"{table.pyre_name!r}; a reference pairs each of its fields with one field of "
                f"the table it refers to"
            )
            # and move on, since the sides do not pair up
            return
        # fields of several tables
        if len(tables) > 1:
            # make a channel
            channel = journal.firewall("pyre.db")
            # and complain
            channel.log(
                f"table {cls.pyre_name!r} refers with {mine} to the fields of the tables "
                f"{', '.join(repr(each.pyre_name) for each in tables)}; a reference is to one "
                f"table"
            )
            # and move on, since no one table holds the fields
            return
        # fields that do not tell the rows of their table apart
        if not table.pyre_identifies(fields=(target.field for target in targets)):
            # make a channel
            channel = journal.firewall("pyre.db")
            # and complain
            channel.log(
                f"table {cls.pyre_name!r} refers with {mine} to {others} of table "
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
