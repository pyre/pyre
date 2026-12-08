<!--
-*- markdown -*-
-*- coding: utf-8 -*-

michael a.g. aïvázis <michael.aivazis@para-sim.com>
(c) 1998-2026 all rights reserved
-->

# pfg

`pfg` is pyre's own configuration format: a file of settings grouped into sections, with
indentation marking which section holds what. The reader is the codec in
`packages/pyre/config/pfg`, built on the scanner of `packages/pyre/parsing`; the writer is the
`pfg` mill of `pyre.weaver`. This document is the specification of the format; the drivers in
`tests/pyre.pkg/config/pfg_*.py` check each of its rules.

```
; settings for the sample user
sample.user:
    name = michael a.g. aïvázis ; the name of the user
    email = michael.aivazis@orthologue.com
    shell = !

; a conditional section: settings for the instance {gauss} of the family {mc}
mc # gauss:
    samples = 10**6
    ; samples = 10**8
    names =
        uniform,
        gaussian,
```

## Files

A pfg file is text in utf-8; a byte order mark at the start of the file is dropped. Lines end in
any of the usual ways. Every line is one of:

- blank, or holding only a comment;
- a section;
- a setting, possibly followed by the further lines of its value.

A line that is none of these is refused.

## Comments

A comment starts at a semicolon and runs to the end of the line, wherever on the line the
semicolon appears: at the start of a line, after a section, after a value, or in the middle of
what would otherwise be a key. A line whose only content is a comment is blank, whatever else the
comment contains, so a setting is switched off by putting a semicolon in front of it.

A semicolon preceded by a backslash, `\;`, does not start a comment. In a value it stands for a
semicolon; this is the only escape in the format, apart from the one in [unset values](#values).

## Sections

A section is a name followed by a colon, with nothing after the colon but, possibly, a comment:

```
sample.user:
```

The section holds the lines indented below it, and ends at the first line that is at or above its
own level. A section may hold nothing: one whose every setting is commented out, or one followed
directly by a line at its own level, contributes no settings and is not an error. Sections nest,
and the names of the sections that hold a setting are prefixed to its key.

A section name of the form `family # name` makes the settings it holds conditional: they apply to
the instance `name` of the components in `family`. A section name holds at most one `#`.

Text after the colon is refused: `sample.user: name = x` is not a section, and the same setting
is written `sample.user.name = x`.

## Settings

A setting is a key, an equal sign, and a value:

```
name = michael a.g. aïvázis
```

The key is the text before the first equal sign. The value starts after it and runs to the end of
the line, without its comment and without the blanks around it.

## Values

A value with nothing after its equal sign continues on the lines indented below the setting:

```
names =
    uniform,
    gaussian,
```

Each of those lines is trimmed of its comment and its blanks, blank lines are dropped, and the
rest are joined with line breaks. The value ends at the first line that is not indented below the
setting. A value that starts on the line of its setting has no continuation lines; a line
indented below it is refused.

A value that is a single `!`, after its comment and blanks are removed, leaves the trait unset:

```
shell = ! ; use the default
```

To set a trait to the text `!` itself, write `\!` as the whole value. A `!` that is one line of a
value of several lines is text. Independently of this, pyre reads any value that spells `none`, in
any case, as unset, whatever the source of the setting.

## Names

The keys of settings and the names of sections are split into levels at their dots. A level is
any text that contains none of `.`, `=`, `:` and `;`, trimmed of the blanks around it; levels may
hold spaces, since trait aliases may, and letters of any alphabet. The reader refuses a name with
an empty level, such as `a..b`, `a.` or a key of nothing but blanks, and a name with a character
that cannot be seen, such as a byte order mark or a space of zero width.

## Indentation

Indentation is made of spaces. A line indented with any other blank, a tab or a no-break space
among them, is refused. A line must line up with one of the lines above it: indenting below
a line that is not a section, or stepping back out to a level that no line above it is at, is
refused.

## Errors

The reader refuses a file with errors as a whole: none of its settings take effect, and each error
is reported with the file, line and column it is about. A line is refused for one reason, and the
lines that belong to a refused line, such as the block below a section that could not be read,
are not reported again. The errors read:

| condition | message |
|---|---|
| a line that is not a section, a setting, or a comment | `i couldn't make sense of this line: '...'` |
| a line indented below a line that is not a section | `this line is indented, but i couldn't find a section that can contain it` |
| a line that steps out to a level no line above it is at | `this line doesn't line up with any line above it` |
| a margin with a blank other than a space | `this line is indented with something other than spaces` |
| a name with an empty level | `the name '...' has an empty part` |
| a name with a character that cannot be seen | `the name '...' holds a character that can't be seen` |
| a section name with more than one `#` | `the section '...' has more than one '#'` |

## Writing

The `pfg` mill writes values so that they read back as they were: an unset value is written as
`!`, the text `!` as `\!`, and every semicolon as `\;`. Text that spans several lines is written
as a block of lines indented below the name of its trait. Blanks at either end of a value, and
blank lines inside one, do not survive the trip, since the reader trims them.


<!-- end of file -->
