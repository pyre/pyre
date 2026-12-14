# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# superclass
from .Renderer import Renderer


# the renderer of user-facing messages
class Alert(Renderer):
    """
    The renderer of user-facing messages
    """

    # implementation details
    def header(self, palette, entry):
        """
        Generate the message header
        """
        # get the page
        page = entry.page

        # if there's nothing to do
        if not page:
            # bail
            return

        # get the notes
        notes = entry.notes
        # get the name of the channel
        channel = notes["channel"]
        # and its severity
        severity = notes["severity"]

        # get the sequence that ends a decoration
        resetColor = palette["reset"]
        # and the one that marks the severity
        severityColor = palette[severity]

        # grab the chronicler
        from . import chronicler

        # the severity tags the entries that have nothing better to show
        tag = severity
        # the user's choice of note comes first, and then the name of the application
        for name in (chronicler.tag, "application"):
            # look for the note in the entry
            value = notes.get(name)
            # if the entry has a value for it
            if value is not None and value != "":
                # it becomes the tag
                tag = str(value)
                # and the search is over
                break
        # generate
        buffer = [
            severityColor,
            tag,
            resetColor,
            " (",
            severityColor,
            channel,
            resetColor,
            "):",
        ]

        # assemble and push
        yield "".join(buffer)

        # all done
        return

    def body(self, palette, entry):
        """
        Generate the message body
        """
        # get the page
        page = entry.page

        # if there's nothing to do
        if not page:
            # bail
            return

        # get the notes
        notes = entry.notes
        # get the metadata
        severity = notes["severity"]

        # get the sequence that ends a decoration
        resetColor = palette["reset"]
        # the one that decorates the text of the message
        bodyColor = palette["body"]
        # and the one that marks the severity
        severityColor = palette[severity]

        # otherwise, go through the page contents
        for line in page:
            # assemble and push
            yield f"{severityColor}{self.bodyMarker}{bodyColor}{line}{resetColor}"

        # all done
        return

    def footer(self, palette, entry):
        """
        Generate the message body
        """
        # get the page
        page = entry.page
        # if there's nothing to do
        if not page:
            # move on
            return

        # get the notes
        notes = entry.notes
        # grab the severity
        severity = notes["severity"]
        # and the name of the channel
        channel = notes["channel"]

        # get the sequence that ends a decoration
        resetColor = palette["reset"]
        # and the one that marks the severity
        severityColor = palette[severity]

        # set up the marker
        marker = self.footerMarker
        # grab the chronicler
        from . import chronicler

        # if the chronicler decoration level is sufficiently high
        if chronicler.decor > 1:
            # get the name of the file
            filename = notes.get("filename")
            # get the line number
            line = str(notes.get("line", ""))
            # get the function name
            function = notes.get("function")
            # consider it an indication that we have location information
            if filename:
                # lookup the longest filename we are going to print
                maxlen = self.maxlen
                # if the filename is too long
                if len(filename) > maxlen:
                    # compute the leading part
                    filenameLeader = filename[: maxlen // 4 - 3]
                    # the ellipsis
                    ellipsis = "..."
                    # and the trailing part of the filename
                    filenameTrailer = filename[-3 * maxlen // 4 :]
                # otherwise
                else:
                    # the leading part is the whole thing
                    filenameLeader = filename
                    # no ellipsis
                    ellipsis = ""
                    # no trailing part
                    filenameTrailer = ""

                # make a buffer
                buffer = [
                    # a marker
                    severityColor,
                    self.footerMarker,
                    resetColor,
                    # introduce the locator
                    "from ",
                    # the filename
                    f"{filenameLeader}{ellipsis}{filenameTrailer}:",
                    # the line number
                    f"{line}:" if line else "",
                ]
                # assemble the line and make it available
                yield "".join(buffer)

                # if we know the function
                if function:
                    # give it a line of its own, since its signature may be long
                    buffer = [
                        # a marker
                        severityColor,
                        self.footerMarker,
                        resetColor,
                        # the function name
                        f"in '{function}'",
                    ]
                    # assemble the line and make it available
                    yield "".join(buffer)

        # if the {chronicler} decoration level is sufficiently high
        if chronicler.decor > 2:
            # render the channel info
            buffer = [
                severityColor,
                marker,
                resetColor,
                "because the ",
                severityColor,
                severity,
                resetColor,
                " channel '",
                severityColor,
                channel,
                resetColor,
                "' is active",
            ]
            # assemble and push
            yield "".join(buffer)

        # now, for the rest of the metadata
        if chronicler.decor > 1:
            # make a pile of the information we have displayed # already
            done = {
                "severity",
                "channel",
                "application",
                "filename",
                "line",
                "function",
            }
            # go through the metadata
            for key, value in notes.items():
                # if this is something we've dealt with
                if key in done:
                    # skip it
                    continue
                # otherwise, render it
                buffer = [
                    palette[severity],
                    marker,
                    palette["reset"],
                    palette[severity],
                    key,
                    palette["reset"],
                    ": ",
                    palette[severity],
                    value,
                    palette["reset"],
                ]
                # assemble and push
                yield "".join(buffer)

        # all done
        return

    # implementation details
    # the width of the page, which bounds how much of a long filename the footer shows
    maxlen = 80
    # what leads the lines of a header
    headerMarker = " >> "
    # what leads each line of the message
    bodyMarker = " -- "
    # what leads each line of the footer
    footerMarker = " .. "


# end of file
