# -*- python -*-
# -*- coding: utf-8 -*-
#
# michael a.g. aïvázis <michael.aivazis@para-sim.com>
# (c) 1998-2026 all rights reserved


# externals
import os
import weakref

# pyre types
from .. import primitives
from .. import schemata

# superclass
from ..filesystem.Filesystem import Filesystem


# class declaration
class FileServer(Filesystem):
    """
    The manager of the virtual filesystem

    Instances of {FileServer} manage hierarchical namespaces implemented as a virtual
    filesystem. The contents of these namespaces are retrieved using URIs, and can be arbitrary
    objects, although they are typically either local or remote files.

    The framework uses a {FileServer} instance to decouple the logical names of resources from
    their physical locations at runtime. For example, during the bootstrapping process the
    framework looks for user preferences for pyre applications. On Unix like machines, these
    are stored in '~/.pyre' and its subfolders. The entire hierarchy is mounted in the virtual
    filesystem under '/__pyre/user'. This has the following advantages:

    * applications can navigate through the contents of '/__pyre/user' as if it were an actual
      filesystem

    * configuration settings that require references to entries in '/__pyre/user' can now be
      expressed portably, since there is no need to hardwire actual paths

    Applications are encouraged to lay out their own custom namespaces. The application
    developer can refer to resources through their standardized logical names, whereas the user
    is free to provide the mapping that reflects their physical location at runtime.
    """

    # constants
    # the XDG compliant fallback for user configuration
    XDG_CONFIG = primitives.path("~/.config")
    # the legacy path of the user configuration directory on the physical filesystem
    DOT_PYRE = primitives.path("~/.pyre")
    # the logical names for the configuration directories: the user's
    USER_DIR = primitives.path("/__pyre/user")
    # the directory the application started in
    STARTUP_DIR = primitives.path("/__pyre/startup")
    # and the one where packages park their configuration
    PACKAGES_DIR = primitives.path("/__pyre/packages")

    # public data
    @property
    def systemFolders(self):
        """
        Return the sequence of uris of the {pyre} system folders
        """
        # first the startup folder
        yield self.STARTUP_DIR
        # next the user folder
        yield self.USER_DIR
        # finally the packages folder
        yield self.PACKAGES_DIR
        # all done
        return

    # interface
    def open(self, uri, **kwds):
        """
        Convert {uri} into an input stream
        """
        # make sure {uri} is a {schemata.uri} instance
        uri = schemata.uri().coerce(uri)
        # get the {uri} scheme
        scheme = uri.scheme

        # if {scheme} is missing, assume it is a file from the local filesystem
        if scheme is None or scheme == "file":
            # so attempt to
            try:
                # open it
                stream = open(uri.address, **kwds)
            # if {uri} maps to a non-existent file, or passes through a file on its way to it
            except (FileNotFoundError, NotADirectoryError):
                # complain
                raise self.SourceNotFoundError(filesystem=self, node=None, uri=uri)
            # if {uri} maps to a folder
            except IsADirectoryError:
                # complain
                raise self.IsFolderError(filesystem=self, node=None, uri=uri)
            # if {uri} maps to a file that is there but cannot be read
            except OSError as error:
                # complain
                raise self.SourceUnreadableError(filesystem=self, node=None, uri=uri, error=error)
            # if all goes well, return the {stream}
            return stream

        # translate application private file space uris
        if scheme == "pfs":
            # find the registered app
            app = self.executive.dashboard.pyre_application
            # adjust the scheme
            scheme = "vfs"
            # and the uri
            uri.scheme = "vfs"
            uri.address = f"{app.pfs.uri}/{uri.address}"

        # if the scheme is {vfs}
        if scheme == "vfs":
            # assuming the uri is within my virtual filesystem
            try:
                # get the node
                node = self[uri.address]
            # if {uri} is not in my logical namespace, or passes through a file on its way to it
            except (self.NotFoundError, self.FolderError) as error:
                # complain
                raise self.SourceNotFoundError(filesystem=self, node=error.node, uri=uri)

            # if the node is a folder
            if node.isFolder:
                # complain
                raise self.IsFolderError(filesystem=self, node=node, uri=uri)
            # otherwise, open it
            return node.open(**kwds)

        # if i didn't recognize the {scheme}, complain
        raise self.URISpecificationError(uri=uri, reason=f"unsupported scheme '{scheme}'")

    # convenience: access to the filesystem factories
    def local(self, root, **kwds):
        """
        Build a local filesystem
        """
        # access the factory
        from .. import filesystem

        # invoke it
        return filesystem.local(root=str(root), **kwds)

    def virtual(self, **kwds):
        """
        Build a virtual filesystem
        """
        # access the factory
        from .. import filesystem

        # invoke it
        return filesystem.virtual(**kwds)

    # framework support
    def initializeNamespace(self):
        """
        Construct the initial layout of my virtual filesystem
        """
        # at boot time, we target two directories: the user's private configuration folder, and
        # the current working directory. mounting either one may fail: the folder may not
        # exist, or it may not have the correct permissions. so we have to be careful. the
        # runtime relies on the existence of the virtual folders, so me mount empty folders on
        # failure

        # get the current working directory; it is guaranteed to be an absolute path so there
        # is no reason to resolve it
        startup = primitives.path.cwd()
        # however, it is possible that it doesn't exist, or it has the wrong permissions; try to
        # mount it, or mount an empty folder if anything goes wrong
        self[self.STARTUP_DIR] = self.retrieveFilesystem(root=startup)

        # mount the user's private folder, if it's there
        self[self.USER_DIR] = self.retrieveFilesystem(root=self.xdg)

        # build the virtual directory where packages park their configuration
        self[self.PACKAGES_DIR] = self.folder()

        # all done
        return

    def registerPackage(self, package):
        """
        Make the package configuration folder accessible in the virtual filesystem
        """
        # This should be done very carefully because multiple packages may share a common
        # installation folder. For example, this is true of the packages that ship with the
        # standard pyre distribution. The registration procedure takes care not to mount
        # redundant local filesystems in the virtual namespace to make sure that {vfs} nodes
        # that are related to each other are resolved by the same local filesystem

        # sign in
        # print("pyre.framework.FileServer:")
        # get the package name
        name = package.name
        # show me
        # print(f"  package name: {name}")

        # attempt to
        try:
            # print(f"  looking for {self.USER_DIR / name}")
            # hunt down the package directory in the user area
            userdir = self[self.USER_DIR / name]
        # if not there
        except self.NotFoundError:
            # print("    not there")
            # nothing to do: the user directory was discovered at level 1 during boot, so the
            # directory really does not exist
            pass
        # if it is there
        else:
            # print("    found it; exploring...")
            # look deeply
            userdir.discover()

        # grab the package prefix
        prefix = package.prefix
        # print(f"  package prefix: {prefix}")
        # not much to do if there isn't one
        if not prefix:
            # so hand the package back
            return package

        # otherwise, mount/get the associated filesystem
        fs = self.retrieveFilesystem(root=prefix)
        # attempt to
        try:
            # print(f"  looking for {package.CONFIG}")
            # look for the configuration folder
            config = fs[package.CONFIG]
        # if not there
        except fs.NotFoundError:
            # print("    not there")
            # nothing else to do
            return package
        # print("    found it")

        # if the configuration folder is empty
        if not config.contents:
            # print("    expanding it")
            # it might be because we haven't explored it yet
            config.discover(levels=1)

        # look for configuration files
        for encoding in self.executive.configurator.encodings():
            # build the configuration file name
            filename = f"{name}.{encoding}"
            # look for
            try:
                # the node that corresponds to the configuration file
                cfgfile = config[filename]
            # if it's not there
            except fs.NotFoundError:
                # bail
                continue
            # print(f"  mounting {self.PACKAGES_DIR / filename}")
            # if it is there, mount it within the package directory
            self[self.PACKAGES_DIR / filename] = cfgfile

        # look for the configuration folder
        try:
            # print(f"  looking for {package.CONFIG}/{name}")
            # get the associated node
            cfgdir = config[name]
        # if it's not there
        except fs.NotFoundError:
            # print("    not there")
            # no problem
            pass
        # if it is there
        else:
            # print("    mounting it")
            # attach it
            self[self.PACKAGES_DIR / name] = cfgdir.discover()

        # all done
        return package

    # meta-methods
    def __init__(self, executive=None, **kwds):
        # chain up
        super().__init__(**kwds)
        # remember my executive
        self.executive = None if executive is None else weakref.proxy(executive)
        # initialize the table of known mount points
        self.mounts = {}

        # figure out where the configuration directory is; first, try looking for an XDG compliant
        # layout, whose configuration folder is named by {XDG_CONFIG_HOME} when it holds an
        # absolute path, and is {~/.config} otherwise
        setting = primitives.path(os.getenv("XDG_CONFIG_HOME", ""))
        # pick the one that applies
        xdgHome = (setting if setting.isAbsolute() else self.XDG_CONFIG).resolve()
        # point to a {pyre} specific subdirectory
        xdg = xdgHome / "pyre"
        # if it is not a real directory
        if not xdg.exists():
            # fall back to the legacy solution
            xdg = self.DOT_PYRE.expanduser().resolve()
        # record
        self.xdg = xdg

        # all done
        return

    # implementation details
    def retrieveFilesystem(self, root, levels=1):
        """
        Retrieve {root} if it is an already mounted filesystem; if not, mount it and return it
        """
        # check whether
        try:
            # i have seen this path before
            fs = self.mounts[root]
        # if i haven't
        except KeyError:
            # no problem
            pass
        # if i have
        else:
            # i promised to look, so do it; we assume that {discover} is safe to call on a
            # previously explored filesystem
            return fs.discover(levels=levels)

        # next, we go through the mount points of all filesystems that have been seen
        # previously and check whether the path supplied by the caller is a child of one of my
        # mounted filesystems; if it is, mount the missing directories to reach the target
        # mount point; if not, mount it as a new filesystem
        for path in self.mounts:
            # attempt to
            try:
                # figure out whether it is contained in the tree rooted at {path}
                diff = root.relativeTo(path)
            # if not
            except ValueError:
                # no problem, grab the next one
                continue

            # we got one; get the associated folder node where we will park {root}
            folder = self.mounts[path]
            # go through each level in the relative path
            for level in diff.parts:
                # explore the folder we are in; perhaps this is the first time we get here
                folder.discover(levels=1)
                # try to
                try:
                    # get the associated folder
                    folder = folder[level]
                # if this fails
                except self.NotFoundError:
                    # {level} does not exist; not much else we can do but punt
                    return self.folder()
            # if we get this far, we have what we are looking for
            return folder.discover(levels=levels)

        # it wasn't there; let's try
        try:
            # to make it
            folder = self.local(root=root).discover(levels=levels)
        # if that fails
        except self.GenericError:
            # make an empty folder
            folder = self.folder()

        # if all goes well; remember it
        self.mounts[root] = folder
        # and return it
        return folder


# end of file
