# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# support
from .. import primitives

# get the bindings
from ..extensions import libh5

# if they exist
if libh5 is not None:
    # initialize the runtime: refusals are reported through journal, not on stderr
    libh5.init()
    # pull in the subpackages
    from . import disktypes
    from . import memtypes
    from . import schema
    from . import api

    # shortcuts: the reader
    reader = api.reader
    # and the writer
    writer = api.writer

    # convenience
    def read(
        uri: primitives.uri,
        mode: str = "r",
        credentials=None,
        fapl: libh5.properties.fapl | None = None,
        **kwds,
    ):
        """
        Read the data product at {uri}
        """
        # easy enough
        return reader(uri=uri, mode=mode, credentials=credentials, fapl=fapl).read(**kwds)

    def write(uri: primitives.uri, mode: str = "w", **kwds):
        """
        Write the data product to {uri}
        """
        # easy enough
        return writer(uri=uri, mode=mode).write(**kwds)

    def product(spec: schema.descriptor) -> api.object:
        """
        Build the data product that corresponds to {spec} with all data set to
        their default values
        """
        # make an assembler
        assembler = api.assembler()
        # and ask it to concretize the {spec}
        return assembler.visit(descriptor=spec)


# end of file
