// -*- c++ -*-
// -*- coding: utf-8 -*-
//
// michael a.g. aïvázis <michael.aivazis@para-sim.com>
// (c) 1998-2026 all rights reserved


// externals
#include "external.h"
// namespace setup
#include "forward.h"


// add bindings for the chronicler, the object that holds the journal global state
void
pyre::journal::py::chronicler(py::module & m)
{
    // the chronicler interface
    auto cls = py::class_<chronicler_t>(m, "Chronicler");
    // accessors
    // decor
    cls.def_property_static(
        "decor",
        // the getter
        [](py::object) -> chronicler_t::detail_type {
            // ask {chronicler_t}
            return chronicler_t::decor();
        },
        // the setter
        [](py::object, chronicler_t::detail_type decor) -> void {
            // set the new value
            chronicler_t::decor(decor);
            // all done
            return;
        },
        // the docstring
        "access the message decoration level");

    // detail
    cls.def_property_static(
        "detail",
        // the getter
        [](py::object) -> chronicler_t::detail_type {
            // ask {chronicler_t}
            return chronicler_t::detail();
        },
        // the setter
        [](py::object, chronicler_t::detail_type detail) -> void {
            // set the new value
            chronicler_t::detail(detail);
            // all done
            return;
        },
        // the docstring
        "access the maximum detail level");

    // device
    cls.def_property_static(
        "device",
        // the getter
        [](py::object) -> chronicler_t::device_type {
            // ask {chronicler_t}
            return chronicler_t::device();
        },
        // the setter
        [](py::object, chronicler_t::device_type device) -> void {
            // set the new device
            chronicler_t::device(device);
            // all done
            return;
        },
        // the docstring
        "access the default device");

    // margin
    cls.def_property_static(
        "margin",
        // the getter
        [](py::object) -> chronicler_t::margin_type {
            // ask {chronicler_t}
            return chronicler_t::margin();
        },
        // the setter
        [](py::object, chronicler_t::margin_type margin) -> void {
            // set the new margin
            chronicler_t::margin(margin);
            // all done
            return;
        },
        // the docstring
        "access the default margin");

    // tag
    cls.def_property_static(
        "tag",
        // the getter
        [](py::object) -> chronicler_t::tag_type {
            // ask {chronicler_t}
            return chronicler_t::tag();
        },
        // the setter
        [](py::object, chronicler_t::tag_type tag) -> void {
            // set the new tag
            chronicler_t::tag(tag);
            // all done
            return;
        },
        // the docstring
        "access the name of the note that tags the messages meant for users");

    // global metadata
    cls.def_property_readonly_static(
        "notes",
        // the getter
        [](py::object) -> chronicler_t::notes_type & {
            // ask {chronicler_t}
            return chronicler_t::notes();
        },
        // the docstring
        "access the global metadata");

    // send output to a trash can
    cls.def_static(
        "quiet",
        // the implementation
        &chronicler_t::quiet,
        // the docstring
        "suppress all output from all channels");

    // forget the foreign devices
    cls.def_static(
        "detachForeign",
        // the implementation
        &chronicler_t::detachForeign,
        // the docstring
        "detach every device implemented in python from the journal; the default device "
        "becomes a console, and the channels fall back on the devices above them");

    // all done
    return;
}


// end of file
