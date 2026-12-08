# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# externals
import re
import weakref
import operator
import itertools

# primitives, locators
from .. import timers
from .. import primitives
from .. import tracking


#  the class declaration
class Executive:
    """
    The specification of the obligations of the various managers of framework services
    """

    # exceptions
    from .exceptions import PyreError, ComponentNotFoundError

    # types
    from ..schemata import uri
    from .Priority import Priority as priority

    # get the client base class
    from .Dashboard import Dashboard as dashboard

    # constants
    hostmapkey = "pyre.hostmap"  # the key with the nicknames of known hosts
    # the marker of the instance name in a component specification, with the blanks around it
    instanceMarker = re.compile(r"\s*#\s*")

    # public data
    # the managers; patched during boot
    nameserver = None  # entities accessible by name
    fileserver = None  # the URI resolver
    registrar = None  # protocol and component bookkeeping
    configurator = None  # configuration sources and events
    linker = None  # the pyre plug-in manager

    # the runtime environment; patched during discovery
    # the host i am running on
    host = None
    # the user who launched me
    user = None
    # the terminal i am attached to
    terminal = None
    # and the environment variables i was given
    environ = None

    # bookkeeping
    errors = None  # the pile of exceptions raised during booting and configuration
    guesses = None  # the configuration files i guessed at while searching, and did not find
    attributions = None  # the errors in my pile about component classes and instances, by whom

    # high level interface
    def loadConfiguration(self, uri, locator=None, priority=priority.user):
        """
        Load configuration settings from {uri} and insert them in the configuration database
        with the given {priority}.
        """
        # parse the {uri}
        uri = self.uri().coerce(uri)
        # attempt to
        try:
            # find the codec that reads it
            codec = self.configurator.reader(uri=uri, locator=locator)
            # and ask it to open the source, since it knows how its files are read
            source = codec.open(fileserver=self.fileserver, uri=uri)
        # if either fails
        except self.PyreError as error:
            # record it
            self.recordConfigurationError(error=error)
            # and bail out
            return
        # load the settings in it
        self.loadConfigurationSource(uri=uri, source=source, locator=locator, priority=priority)
        # all done
        return

    def loadConfigurationSource(self, uri, source, locator, priority):
        """
        Load the configuration settings in {source}, the open input stream of {uri}, and insert
        them in the configuration database with the given {priority}
        """
        # make sure the stream is closed when its settings are in
        with source:
            # ask the configurator to process the stream
            errors = self.configurator.loadConfiguration(
                uri=uri, source=source, locator=locator, priority=priority
            )
        # go through any errors
        for error in errors:
            # and record each one
            self.recordConfigurationError(error=error)
        # all done
        return

    def loadRecipe(self, recipe, locator=None, priority=priority.user):
        """
        Load the sections of {recipe} into the configuration database with the given
        {priority}, so components built by the names it records get the configuration it
        describes
        """
        # attribute the settings to the recipe, on behalf of {locator}
        where = tracking.chain(this=tracking.simple("while loading a recipe"), next=locator)
        # turn the recipe into configuration events and process them
        errors = self.configurator.processEvents(
            events=recipe.assignments(locator=where), priority=priority
        )
        # go through any errors
        for error in errors:
            # and record each one
            self.recordConfigurationError(error=error)
        # all done
        return

    def recordConfigurationError(self, error, configurable=None):
        """
        Add {error} to my pile, filed under {configurable}, the component class or instance it
        is about, if any, and log it on the {pyre.configuration} warning channel, which an
        application that reports its errors its own way can silence
        """
        # add it to the pile
        self.errors.append(error)
        # if it is about a component
        if configurable is not None:
            # file it under it too
            self.attributions.setdefault(configurable, []).append(error)
        # get the journal
        import journal

        # make a channel
        channel = journal.warning("pyre.configuration")
        # say what went wrong
        channel.report(report=str(error).splitlines())
        # and flush
        channel.log()
        # all done
        return

    def configurationErrors(self, configurable):
        """
        The errors in my pile that are about {configurable}, a component class or instance
        """
        # look them up
        return list(self.attributions.get(configurable, []))

    # other facilities
    def newTimer(self, **kwds):
        """
        Build and return a timer
        """
        # let the timer registry do its thing
        return timers.wall(**kwds)

    # support for internal requests
    def configure(self, namespace, locator, cfgpath=None):
        """
        Locate and load all accessible configuration files for the given {namespace}, from the
        folders in {cfgpath}, or the configuration path when none is given

        Each kind of configuration has two names, a raw one and one in the private folder of
        {namespace}; each folder is searched for both before the next one, so a file in a
        folder that comes later, such as the working folder, overrides the ones in earlier
        folders, such as the ones that ship with a package, whichever of the two names each
        file has
        """
        # first up, package level configuration, in the raw directory and in the private one
        stems = [namespace, f"{namespace}/{namespace}"]
        # locate and load
        self.configureStems(
            stems=stems, cfgpath=cfgpath, locator=locator, priority=self.priority.package
        )

        # next, we look for platform, machine, and user specific settings
        # get the host
        host = self.host
        # if it hasn't been identified yet
        if host is None:
            # none of what follows can be done, so bail
            return

        # we care about the os distribution
        distro = host.distribution
        # and the host nickname
        nickname = host.nickname
        # form the user tag
        user = f"{self.user.username}@{nickname}"

        # look for platform specific settings
        action = tracking.simple("while discovering the platform characteristics")
        # chain to the existing locator
        chain = tracking.chain(action, locator)
        # in the raw directory and in the private one
        stems = [distro, f"{namespace}/platforms/{distro}"]
        # attempt to load any matching configuration files
        self.configureStems(
            stems=stems, cfgpath=cfgpath, locator=chain, priority=self.priority.user
        )

        # look for host specific settings
        action = tracking.simple("while discovering the host characteristics")
        # chain to the existing locator
        chain = tracking.chain(action, locator)
        # in the raw directory and in the private one
        stems = [nickname, f"{namespace}/hosts/{nickname}"]
        # attempt to load any matching configuration files
        self.configureStems(
            stems=stems, cfgpath=cfgpath, locator=chain, priority=self.priority.user
        )

        # finally, look for {user@host} configuration files
        action = tracking.simple("while loading the user specific configuration")
        # chain to the existing locator
        chain = tracking.chain(action, locator)
        # in the raw directory and in the private one
        stems = [user, f"{namespace}/users/{user}"]
        # attempt to load any matching configuration files
        self.configureStems(
            stems=stems, cfgpath=cfgpath, locator=chain, priority=self.priority.user
        )

        # all done
        return

    def configureStem(self, stem, locator, cfgpath=None, priority=priority.package):
        """
        Locate and load all accessible configuration files for the given {stem}
        """
        # search for the one stem
        return self.configureStems(
            stems=[stem], cfgpath=cfgpath, locator=locator, priority=priority
        )

    def configureStems(self, stems, locator, cfgpath=None, priority=priority.package):
        """
        Locate and load all accessible configuration files for the given {stems}; each folder
        of {cfgpath} is searched for all of them, in order, before the next folder
        """
        # show me
        # print("Executive.configureStems:")
        # print(f"    stems={stems}")
        # print(f"    cfgpath={cfgpath}")
        # print(f"    locator={locator}")
        # print(f"    priority={priority}")

        # get the name server
        ns = self.nameserver
        # and the configurator
        cfg = self.configurator

        # if the caller didn't supply a specific path of interest
        if cfgpath is None:
            # use the default
            cfgpath = reversed(ns.configpath)

        # form all possible combinations of filename fragments for the configuration sources,
        # folder by folder, so that the files in later folders override the earlier ones
        scope = itertools.product(cfgpath, stems, cfg.encodings())
        # look for each one
        for root, filename, extension in scope:
            # build the {uri}
            uri = self.uri().coerce(f"{root}/{filename}.{extension}")
            # attempt to
            try:
                # ask the codec of the extension to open the source, since it knows how its
                # files are read
                source = cfg.codec(encoding=extension).open(fileserver=self.fileserver, uri=uri)
            # if there is no such file, the guess missed
            except self.fileserver.SourceNotFoundError as error:
                # so file it with the other misses
                self.guesses.append(error)
                # and move on
                continue
            # if the file is there but could not be opened
            except self.PyreError as error:
                # record it
                self.recordConfigurationError(error=error)
                # and move on
                continue
            # load the settings in it
            self.loadConfigurationSource(uri=uri, source=source, locator=locator, priority=priority)

        # all done
        return

    def specification(self, uri):
        """
        Convert {uri}, which names a component, into a uri the resolvers accept; in text, the
        blanks around the {#} that introduces the name of the instance are dropped, so
        specifications can be spelled readably
        """
        # if {uri} is text
        if isinstance(uri, str):
            # drop the blanks around the marker of the instance name
            uri = self.instanceMarker.sub("#", uri)
        # convert it and hand it off
        return self.uri().coerce(uri)

    def resolve(self, uri, protocol=None, **kwds):
        """
        Interpret {uri} as a component descriptor and attempt to resolve it

        {uri} encodes the descriptor using the URI specification
            scheme://authority/address#name
        where
            {scheme}: the resolution mechanism
            {authority}: the process that will perform the resolution
            {address}: the location of the component descriptor
            {name}: the optional name to use when instantiating the retrieved descriptor

        Currently, there is support for two classes of schemes:

        The "import" scheme requires that the component descriptor is accessible on the python
        path. The corresponding codec interprets {address} as two parts: {package}.{symbol},
        with {symbol} being the trailing part of {address} after the last '.'. The codec then
        uses the interpreter to import the {symbol} using {address} to access the containing
        module. For example, the {uri}

            import:gauss.shapes.box

        is treated as if the following statement had been issued to the interpreter

            from gauss.shapes import box

        Any other scheme specification is interpreted as a request for a file based component
        factory. The {address} is again split into two parts: {path}/{symbol}, where {symbol}
        is the trailing part after the last '/' separator. The codec assumes that {path} is a
        valid path in the physical or logical filesystems managed by the
        {executive.fileserver}, and that it contains executable python code that provides the
        definition of the required symbol.  For example, the {uri}

            vfs:/local/shapes.py/box

        implies that the file server can resolve the address {local/shapes.py} into a valid file
        within the virtual filesystem that forms the application namespace. The referenced
        {symbol} must be a callable that can produce component class records when called. For
        example, the file {shapes.py} might contain

            import pyre
            class box(pyre.component): pass

        which exposes a component class {box} that has the right name and whose constructor can
        be invoked to produce component instances. If you prefer to place such declarations
        inside functions, e.g. to avoid certain name collisions, you can use mark your function
        as a component {foundry} by decorating as follows:

            @pyre.foundry(implements=())
            def box():
                class box(pyre.component): pass
                return box
        """
        # print('pyre.framework.Executive.resolve:')
        # print(f'    uri: {uri}')
        # print(f'    protocol: {protocol}')
        # force a uri
        uri = self.specification(uri=uri)
        # grab my name server
        nameserver = self.nameserver

        # if the {uri} contains a fragment, treat it as the name of the component
        name = uri.fragment
        # is there anything registered under it? check carefully: do not to disturb the symbol
        # table of the name server, in case the name is junk
        if name and name in nameserver:
            # the name is known; attempt to
            try:
                # look up the corresponding entity
                candidate = nameserver[name]
            # if it is unresolved
            except nameserver.UnresolvedNodeError:
                # no worries; someone else has asked for it too, but it has not been realized yet
                pass
            # if it's there
            else:
                # send it off
                yield candidate
                # this is the only acceptable match; we are done
                return

        # if the address part is empty, do not go any further
        if not uri.address:
            # there is nothing to resolve
            return

        # load the component recognizers
        from ..components.Role import Role as role
        from ..components.Actor import Actor as actor
        from ..components.Foundry import Foundry as foundry

        # make a locator
        locator = tracking.simple(f"while resolving '{uri.uri}'")

        # initialize the pile of known candidates
        known = set()

        # the easy things didn't work out; look for matching descriptors
        for candidate in self.retrieveComponentDescriptor(
            uri=uri, protocol=protocol, locator=locator, **kwds
        ):
            # if the candidate is a protocol
            if isinstance(candidate, role):
                # get its default value
                candidate = candidate.pyre_default()
            # if the candidate is a foundry
            if isinstance(candidate, foundry):
                # invoke it
                candidate = candidate()

            # if it is a component class and we have been asked to instantiate it
            if name and isinstance(candidate, actor):
                # build it
                candidate = candidate(name=name, locator=locator)

            # we now have a viable candidate; if it's a known one
            if candidate in known:
                # move on
                continue
            # otherwise, add it to the pile
            known.add(candidate)
            # and hand it to our caller
            yield candidate

        # totally out of ideas
        return

    def retrieveComponents(self, uri):
        """
        Retrieve all component classes from the shelf at {uri}
        """
        # get the shelf
        shelf = self.linker.loadShelf(executive=self, uri=uri)
        # and return its contents
        return shelf.items()

    def retrieveComponentDescriptor(self, uri, protocol, **kwds):
        """
        The component resolution workhorse
        """
        # grab my name server
        nameserver = self.nameserver
        # get the uri scheme
        scheme = uri.scheme
        # and the address
        address = str(uri.address)
        # if no {scheme} was specified, assume it is {import} and look for possible
        # interpretations of the uri that have been loaded previously
        if not scheme:
            # check whether the {address} points to a component that has been loaded
            # previously; if there
            if address and address in nameserver:
                # look it up
                try:
                    # and return it
                    yield nameserver[address]
                # if it is unresolved
                except nameserver.UnresolvedNodeError:
                    # no worries
                    pass
            # try splicing the family name of the {protocol} with the given address
            if protocol:
                # build the new address
                extended = nameserver.join(protocol.pyre_family(), address)
                # does the name server recognize it?
                if extended in nameserver:
                    # look it up
                    try:
                        # and return it
                        yield nameserver[extended]
                    # if it is unresolved
                    except nameserver.UnresolvedNodeError:
                        # no worries
                        pass

        # ask the linker to find descriptors
        yield from self.linker.resolve(executive=self, protocol=protocol, uri=uri, **kwds)

        # all done
        return

    # registration interface for framework objects
    def registerProtocolClass(self, protocol, family, priority=priority.framework):
        """
        Register a freshly minted protocol class
        """
        # make a locator
        pkgloc = tracking.simple(f"while registering protocol '{family}'")
        # get the associated package
        package = self.nameserver.package(executive=self, name=family, locator=pkgloc)
        # associate the protocol with its package
        package.protocols.add(protocol)

        # grab the locator
        locator = protocol.pyre_locator
        # make a priority
        priority = priority()
        # the family belongs to the framework, so check nobody set a value there
        self.nameserver.reserve(name=family)
        # insert the protocol into the model
        key = self.nameserver.configurable(
            name=family, configurable=protocol, priority=priority, locator=locator
        )

        # and return the name server registration key
        return key

    def registerComponentClass(self, component, family, priority=priority.framework):
        """
        Register a freshly minted component class
        """
        # make a locator
        pkgloc = tracking.simple(f"while registering component '{family}'")
        # get the associated package
        package = self.nameserver.package(executive=self, name=family, locator=pkgloc)
        # associate the component with its package
        package.components.add(component)

        # grab the locator
        locator = component.pyre_locator
        # make a priority
        priority = priority()
        # the family belongs to the framework, so check nobody set a value there
        self.nameserver.reserve(name=family)
        # insert the component into the model
        key = self.nameserver.configurable(
            name=family, configurable=component, priority=priority, locator=locator
        )
        # return the key
        return key

    def registerComponentInstance(self, instance, name, priority=priority.package):
        """
        Register a freshly minted component instance
        """
        # the error that records a value the instance sets aside
        from ..components.exceptions import NameClaimedError

        # get the store
        nameserver = self.nameserver
        # get the locator
        locator = instance.pyre_locator
        # make a priority
        priority = priority()
        # decide what the instance does with its name, and find where the value at the name came
        # from, if there is one, before the instance takes over the record of the name; this
        # fires a firewall if the name is a trait's
        decision, setAside = self.assessClaim(name=name, locator=locator)
        # if the name is the slot of the facility that is building the instance
        if decision == "share":
            # the slot holds the instance once it is built, and keeps the rank and the provenance
            # of the setting that decided it, so reading a facility does not act like setting it
            return nameserver.hash(name)
        # otherwise, the instance claims its name, whatever was set there, or competes for it on
        # rank; later assignments compete with its priority as usual
        key, _, old = nameserver.insert(
            name=name,
            value=instance,
            priority=priority,
            locator=locator,
            claim=decision == "claim",
        )
        # if the instance took the place of a value someone set
        if setAside is not None and not isinstance(old, nameserver.node.unresolved):
            # record that the value was set aside, against the instance
            self.recordConfigurationError(
                error=NameClaimedError(name=name, configurable=instance, locator=setAside),
                configurable=instance,
            )
        # return the key
        return key

    def assessClaim(self, name, locator):
        """
        Decide what a component instance built at {locator} does with {name}: "claim" it, whatever
        was there, "share" it with the slot of the facility that is building the instance, or
        "compete" for it on rank; and find where the value at {name} was set, if there is one.
        The slot of any other trait is not the instance's to take
        """
        # the factory of the slots of traits
        from ..traits.SlotFactory import SlotFactory

        # get the store
        nameserver = self.nameserver
        # attempt to
        try:
            # look up what the store records at {name}
            info = nameserver.getInfo(nameserver.hash(name))
        # if it records nothing
        except KeyError:
            # the name is free to claim, and there is no value there
            return "claim", None
        # if the framework registered the node, the name of a package or a family
        if isinstance(info.priority, nameserver.priority.framework):
            # it is not the instance's to take; this is a bug in the code that built it
            self.refuseInstanceName(name=name, kind=nameserver.kind(key=info.key), locator=locator)
            # if the firewall is not fatal, the instance competes for the name on priority, and
            # loses
            return "compete", None
        # the factory of the node there
        factory = info.factory
        # if it is not the factory of the slots of a component's trait: the store makes one for
        # each plain setting, whose trait is named after the setting itself, while a component's
        # trait has the short name its class gave it
        if not isinstance(factory, SlotFactory) or factory.trait.name == info.name:
            # the node holds a value someone set, so claim it and say where the value came from
            return "claim", info.locator
        # if it is the factory of the slots of a facility
        if factory.trait.isFacility:
            # the node is the slot that is building the instance, which holds it once it is built
            return "share", None

        # otherwise, the name is a trait's: instances built at run time must not be named after
        # traits, so this is a bug in the code that built it
        self.refuseInstanceName(name=name, kind="a trait", locator=locator)
        # if the firewall is not fatal, the trait keeps its slot, and the instance competes for it
        # on priority, as it did before instances claimed their names
        return "compete", None

    def refuseInstanceName(self, name, kind, locator):
        """
        Fire the firewall for a component instance built at {locator} with {name}, which names
        {kind}, a package, a family or a trait, none of which an instance may take
        """
        # get the journal
        import journal

        # make a channel
        channel = journal.firewall("pyre.configuration")
        # say what is wrong
        channel.line(f"'{name}' names {kind}, so an instance can't be built with that name")
        # and where the instance was built
        channel.line(f"the instance was built at {locator}")
        # and complain
        channel.log()
        # all done
        return

    def registerPackage(self, name, file):
        """
        Register a {pyre} package
        """
        # build a locator
        locator = tracking.here(level=1)
        # get the name server to build one
        package = self.nameserver.createPackage(name=name, locator=locator)
        # register it
        package.register(executive=self, file=primitives.path(file).resolve())
        # configure it
        package.configure(executive=self)

        # all done
        return package

    # the default factories of all my parts
    def newNameServer(self, **kwds):
        """
        Build a new name server
        """
        # access the factory
        from .NameServer import NameServer

        # build one and return it
        return NameServer(**kwds)

    def newFileServer(self, **kwds):
        """
        Build a new file server
        """
        # access the factory
        from .FileServer import FileServer

        # build one and return it
        return FileServer(**kwds)

    def newComponentRegistrar(self, **kwds):
        """
        Build a new component registrar
        """
        # access the factory
        from ..components.Registrar import Registrar

        # build one and return it
        return Registrar(**kwds)

    def newConfigurator(self, **kwds):
        """
        Build a new configuration event processor
        """
        # access the factory
        from ..config.Configurator import Configurator

        # build one and return it
        return Configurator(**kwds)

    def newLinker(self, **kwds):
        """
        Build a new configuration event processor
        """
        # access the factory
        from .Linker import Linker

        # build one
        linker = Linker(executive=self, **kwds)
        # and return it
        return linker

    def newCommandLineParser(self, **kwds):
        """
        Build a new parser of command line arguments
        """
        # access the factory
        from ..config.CommandLineParser import CommandLineParser

        # build one
        parser = CommandLineParser(**kwds)
        # register the local handlers
        parser.handlers["config"] = self._configurationLoader
        # and return the parser
        return parser

    def newSchema(self, **kwds):
        """
        Build a new schema manager
        """
        # access the factory
        from .Schema import Schema

        # build one and return it
        return Schema(**kwds)

    # meta-methods
    def __init__(self, **kwds):
        # chain up
        super().__init__(**kwds)
        # the pile of errors encountered
        self.errors = []
        # and the pile of configuration files i guessed at and did not find
        self.guesses = []
        # the errors about component classes and instances, by whom
        self.attributions = {}
        # all done
        return

    # implementation details
    def boot(self):
        """
        Perform the final framework initialization step
        """
        # initialize my namespaces
        self.initializeNamespaces()
        # all done
        return self

    def activate(self):
        """
        Turn on the executive
        """
        # nothing to do here, for now...
        return self

    def discover(self, **kwds):
        """
        Discover what is known about the runtime environment
        """
        # grab my name server
        nameserver = self.nameserver
        # and my file server
        fileserver = self.fileserver

        # access the platform protocol
        from ..platforms import platform

        # get the host class record; the default value already contains all we could discover
        # about the type of machine we are running on
        host = platform().default()
        # set up an iterator over the map of known hosts, in priority order
        knownHosts = nameserver.find(pattern=self.hostmapkey, key=operator.attrgetter("priority"))
        # go through them
        for info, slot in knownHosts:
            # get the regular expression from the slot value
            regex = slot.value
            # attempt to
            try:
                # compile the regex
                parser = re.compile(regex)
            # if anything goes wrong
            except re.error as error:
                # get the journal
                import journal

                # make a channel
                channel = journal.warning("pyre.config")
                # say what went wrong
                channel.line(f"{error}")
                # and, indented
                channel.indent()
                # with which regex
                channel.line(f"while compiling the regex '{regex}'")
                # for which nickname
                channel.line(f"for '{info.name}'")
                # and where it was configured
                channel.line(f"in {info.locator}")
                # back at the margin
                channel.outdent()
                # say that the regex is ignored, and flush
                channel.log(f"discarding and moving on...")
                # and move on to the next nickname
                continue
            # if either my hostname or my fully qualified domain name is a match
            if parser.match(host.hostname) or parser.match(host.fqdn):
                # extract the nickname as the last part of the key name
                host.nickname = nameserver.split(info.name)[-1]
                # we are done
                break
        # if there was no match
        else:
            # make the hostname be the nickname
            host.nickname = host.hostname

        # get the host information
        self.host = host(name="pyre.host")

        # now the user and the terminal
        from ..shells import user
        from ..terminals import terminal

        # instantiate them and attach them
        self.user = user(name="pyre.user")
        self.terminal = terminal.pyre_default()(name="pyre.terminal")

        # finally, the environment variables
        from .Environ import Environ

        # instantiate and attach
        self.environ = Environ(executive=self)

        # build weak references to the managers of the runtime environment: the user
        self.dashboard.pyre_user = weakref.proxy(self.user)
        # and the host
        self.dashboard.pyre_host = weakref.proxy(self.host)

        # all done
        return self

    def initializeNamespaces(self):
        """
        Create and initialize the default namespace entries
        """
        # initialize my file server
        self.fileserver.initializeNamespace()
        # initialize my configurator
        self.configurator.initializeNamespace()
        # all done
        return self

    def shutdown(self):
        """
        Clean up
        """
        # my error pile is probably full of circular references
        self.errors = []
        # and so is the pile of missed guesses
        self.guesses = []
        # and the errors filed by whom they are about
        self.attributions = {}
        # all done
        return self

    # helpers and other details not normally useful to end users
    def _configurationLoader(self, key, value, locator):
        """
        Handler for the {config} command line argument
        """
        # if the value is empty
        if not value:
            # form the name of the command line argument
            name = ".".join(key)
            # grab the journal
            import journal

            # issue a warning
            journal.warning("pyre.framework").log(f"{name}: no uri")
            # and go no further
            return
        # go through the specified files
        for source in value.split(","):
            # load the configuration
            self.loadConfiguration(
                uri=source.strip(), locator=locator, priority=self.priority.command
            )
        # and return
        return


# end of file
