# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# externals
import os

# publish the package metadata
from . import meta

# load the exception hierarchy, which both implementations share
from . import exceptions

# publish the exceptions: the base of the hierarchy
JournalError = exceptions.JournalError
# what fatal firewalls raise
FirewallError = exceptions.FirewallError
# what fatal debug channels raise
DebugError = exceptions.DebugError
# and what the fatal channels meant for users raise
ApplicationError = exceptions.ApplicationError

# set up a marker about whether we are going to load and publish the bindings
without_libjournal = False
# get the {__main__} module
import __main__

# check whether
try:
    # the user has expressed an opinion
    without_libjournal = __main__.journal_no_libjournal
# if not
except AttributeError:
    # turn the bindings off when the environment asks for it
    without_libjournal = os.environ.get("JOURNAL_LIBJOURNAL") == "off"

# if we are allowed
if not without_libjournal:
    # load the bindings
    from .ext import libjournal

    # if something went wrong
    if libjournal is None:
        # indicate that we don't have access to the bindings
        without_libjournal = True

# if we don't have access to the bindings, rely on the pure python implementation
if without_libjournal:
    # get the keeper of the global settings, without publishing its class
    from . import Chronicler

    # instantiate the singleton and publish the instance
    chronicler = Chronicler.Chronicler()

    # devices
    from .Trash import Trash as trash
    from .File import File as file
    from .Console import Console as cout
    from .ErrorConsole import ErrorConsole as cerr
    from .Splitter import Splitter as splitter
    from .Tee import Tee as tee

    # channels
    # developer facing
    from .Debug import Debug as debug
    from .Firewall import Firewall as firewall

    # user facing
    from .Informational import Informational as info
    from .Warning import Warning as warning
    from .Error import Error as error
    from .Help import Help as help

    # lower level entities that users may want to subclass
    from .Device import Device as device

    # the content of an entry, for those that rebuild entries from records
    from .Entry import Entry as entry

    # the device that ships entries to another process
    from .Courier import Courier as courier

    # convenience function to set the application name
    def application(name):
        """
        Set the application name
        """
        # record the name in the {chronicler} notes
        chronicler.notes["application"] = name
        # all done
        return

    # convenience function to suppress all output
    def quiet():
        """
        Suppress all output
        """
        # ask the chronicler
        chronicler.quiet()
        # all done
        return

    # convenience function to send all output to a log file
    def logfile(path, mode="w"):
        """
        Send all output to a log file
        """
        # make a file
        logfile = file(path=path, mode=mode)
        # set it as the default device
        chronicler.device = logfile
        # all done
        return

    # convenience function to set or report the message decoration level
    def decor(level=None):
        """
        Set the message decoration level to {level}; without one, report the current setting
        """
        # if there is no new setting
        if level is None:
            # report the current one
            return chronicler.decor
        # otherwise, make {level} the default
        chronicler.decor = level
        # all done
        return

    # convenience function to set or report the maximum message detail level
    def detail(level=None):
        """
        Set the maximum message detail level to {level}; without one, report the current setting
        """
        # if there is no new setting
        if level is None:
            # report the current one
            return chronicler.detail
        # otherwise, make {level} the default
        chronicler.detail = level
        # all done
        return

    # convenience function to set or report the margin decorator
    def margin(margin=None):
        """
        Set the margin decoration to {margin}; without one, report the current setting
        """
        # if there is no new setting
        if margin is None:
            # report the current one
            return chronicler.margin
        # otherwise, make {margin} the default
        chronicler.margin = margin
        # all done
        return

    # convenience function to set or report the note that tags the messages meant for users
    def tag(name=None):
        """
        Tag the messages meant for users with the value of the note called {name}; without one,
        report the current setting
        """
        # if there is no new setting
        if name is None:
            # report the current one
            return chronicler.tag
        # otherwise, tag with the value of {name}
        chronicler.tag = name
        # all done
        return


# if we have access to the bindings
else:
    # let the c++ library take over
    # publish the keeper of the global state
    chronicler = libjournal.Chronicler

    # the devices: the one that discards its entries
    trash = libjournal.Trash
    # the one that writes them to a file
    file = libjournal.File
    # the one that prints them on the standard output
    cout = libjournal.Console
    # the one that hands them to any number of other devices
    splitter = libjournal.Splitter
    # the one that hands them to two
    tee = libjournal.Tee
    # and the one that prints them on the standard error
    cerr = libjournal.ErrorConsole

    # the developer facing channels: diagnostics that are off until asked for
    debug = libjournal.Debug
    # and consistency checks
    firewall = libjournal.Firewall
    # the user facing channels: progress reports
    info = libjournal.Informational
    # conditions the user should know about
    warning = libjournal.Warning
    # mistakes the user can correct
    error = libjournal.Error
    # and usage instructions
    help = libjournal.Help

    # lower level entities that users may want to subclass
    device = libjournal.Device
    # the content of an entry, for those that rebuild entries from records
    entry = libjournal.Entry
    # the device that ships entries to another process
    courier = libjournal.Courier
    # renderer = libjournal.Renderer
    # alert = libjournal.Alert
    # memo = libjournal.Memo

    # pull the convenience functions, whose interface is the same as in the pure python
    # implementation: the one that registers the name of the application
    application = libjournal.application
    # the one that suppresses all output
    quiet = libjournal.quiet
    # the one that sends all output to a file
    logfile = libjournal.logfile
    # and the ones that set or report the decoration level
    decor = libjournal.decor
    # the maximum level of detail
    detail = libjournal.detail
    # the decoration of indented lines
    margin = libjournal.margin
    # and the note that tags the messages meant for users
    tag = libjournal.tag


# entries in transit, whichever implementation is active
# the wire form of an entry
from .Record import Record as record

# an instruction to a channel in another process
from .Control import Control as control

# the channel factories, by severity, for those that rebuild entries from records
severities = {
    "debug": debug,
    "firewall": firewall,
    "info": info,
    "warning": warning,
    "error": error,
    "help": help,
}


# deliver an entry that another process produced
def replay(record):
    """
    Hand the entry in {record} to the device a channel of its severity and name resolves to

    The channel's own state does not apply: the entry exists because its channel was active
    where it was flushed, and a fatal severity has already done its work there. The notes
    arrive as the courier shipped them, origin included, so the device can tell where the
    entry came from
    """
    # find the channel factory for the severity
    factory = severities.get(record.severity)
    # if there isn't one
    if factory is None:
        # the record is not one of ours
        raise exceptions.RecordError(reason=f"unknown severity '{record.severity}'")
    # make the channel, so per-channel and per-severity device installations are honored
    channel = factory(record.channel or "journal.replay")
    # and resolve its device
    device = channel.device
    # rebuild the entry
    body = entry(page=list(record.page), notes=dict(record.notes))
    # and deliver it through the sink its severity implies
    getattr(device, record.sink)(entry=body)
    # all done
    return


# pyre calls this once the framework is up, whichever journal implementation is active
def bootComplete():
    """
    Install a real console and flush any entries buffered while pyre was booting
    """
    # the c++ journal builds and manages its own device, so there is nothing to hand off
    if not without_libjournal:
        # nothing to do
        return
    # otherwise this is the pure-python journal; reach the boot device type
    from .BootDevice import BootDevice

    # the device journal is currently writing to
    device = chronicler.device
    # if it is still the bootstrap buffer
    if isinstance(device, BootDevice):
        # build the real console now that the terminal is available
        console = cout()
        # replay everything it collected into the console
        device.replay(console)
        # and make the console the default device from here on
        chronicler.device = console
    # all done
    return


# publish the color generator
from .ANSI import ANSI as ansi

# and the ascii symbolic names
from .ASCII import ASCII as ascii


# administrative
def copyright():
    """
    Return the journal copyright note
    """
    # print it
    return print(meta.header)


def license():
    """
    Print the journal license
    """
    # print it
    return print(meta.license)


def version():
    """
    Return the journal version
    """
    # hand off what the build recorded
    return meta.version


def credits():
    """
    Print the acknowledgments
    """
    # print it
    return print(meta.acknowledgments)


# end of file
