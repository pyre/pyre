# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# externals
import io


# declaration
class Codec:
    """
    The base class for readers/writers of the pyre configuration files
    """

    # types
    # exceptions
    from .exceptions import EncodingError, DecodingError, ShelfError, SymbolNotFoundError

    # public data: descendants must specify these
    encoding = None  # the name of the format, which is also the extension of its files

    # public data: descendants may adjust these
    charset = "utf-8-sig"  # the text encoding of my files; a leading byte order mark is dropped

    # interface
    @classmethod
    def open(cls, fileserver, uri):
        """
        Open the source at {uri} through {fileserver}, as text in my {charset}
        """
        # ask for the bytes
        stream = fileserver.open(uri=uri, mode="rb")
        # and hand them off, read as text
        return io.TextIOWrapper(stream, encoding=cls.charset)

    # abstract interface
    @classmethod
    def encode(cls, item, stream):
        """
        Build a representation of {item} in the current encoding and inject it into {stream}
        """
        # my descendants know how
        raise NotImplementedError(f"class {cls.__name__!r} must override 'encode'")

    @classmethod
    def decode(cls, uri, source, locator):
        """
        Parse {source}, the open stream of {uri}, and return the configuration events it holds
        """
        # my descendants know how
        raise NotImplementedError(f"class {cls.__name__!r} must override 'decode'")


# end of file
