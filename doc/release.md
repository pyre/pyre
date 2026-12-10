<!--
-*- markdown -*-
-*- coding: utf-8 -*-

michael a.g. aïvázis <michael.aivazis@para-sim.com>
(c) 1998-2026 all rights reserved
-->

# Cutting a release

A release is a git tag on `main`, a GitHub release built on that tag, and the distributions
that follow from it. The version is derived from the tag everywhere: `setuptools_scm` reads it
for the pip distributions, `.cmake/pyre_init.cmake` and `mm` read it through `git describe`, and
the packages get it stamped into their `meta.py`. A tarball made by `git archive`, e.g. the one
GitHub offers for every tag, has no `.git`; git fills in `.git_archival.txt` as it makes the
tarball, and `setuptools_scm` reads the version from there. Nothing in the source tree records the
version, so a release does not begin with a version bump. What follows is the sequence, in the
order it must happen, with the reason for each step and how to check it.

## Before the tag

1. **Main is green.** Every workflow that runs on push (`mm`, `cmake`, `conda`) has passed on
   the tip of `main`. A red run on a runner hiccup is not a blocker, but it must have gone green
   when rerun.

   ```
   gh run list --branch main --limit 6
   ```

2. **No open pull requests are meant for this release.** Anything half landed waits for the
   next one. When cleaning up after a merge, confirm the merge before deleting the branch:
   `gh pr view N --json mergedAt` must show a time, and `git cherry origin/main <branch>` must
   print nothing. A check that prints nothing after a failed fetch has not run; deleting the
   head branch of an unmerged pull request closes it.

3. **The bootstrap pins in this repository name the release about to be cut.** Three scripts
   here download the boot bundle from the GitHub release when `pyre` is not importable, and
   each pins the release it fetches:

   - `bin/mm`: `_pyre_release`
   - `bin/merlin`: `release`
   - `configure`: `_pyre_release`

   All of them must name the tag about to be created. The pins cannot be verified until the
   release exists, so this is the one place a version is written ahead of the tag.

   The fourth pin, `_pyre_release` in `mm` in the `mm` repository (`github.com/aivazis/mm`),
   is different: every CI workflow here clones that repository's `main` and bootstraps from
   its pin on runners where `pyre` is not importable, so a pin that names a release that does
   not exist yet fails every run with a 404. It moves after the release, in step 14. The README's
   release tarball link (`archive/refs/tags/vX.Y.Z.tar.gz`) is the last. A patch release walks
   this item too: the pins name the previous release, which was set moments ago and looks
   current.

   The list is only as good as its last update, so sweep the tree for the previous tag, and for
   the one before it, before trusting it; a pin the list does not name shows up there:

   ```
   git grep -nE "vPREV|vPREVPREV"
   ```

   The sweep comes back empty before the tag. A pin that names the release before the previous
   one means an earlier walk skipped this item, and it moves with the others.

   The make engine under `share/mm`, which the boot bundle's installer and every build from a
   release tarball use, matches the engine on the `main` branch of the `mm` repository, `make`
   there, except for the banner in `mm/rules.mm`, which names merlin; `mm` cuts a release of its
   own right after this one, in step 14, so that the two releases carry the same engine. pyre's
   own build files use what the engine offers, e.g. suite cases, so an engine that lags builds a
   release that silently skips part of its tests:

   ```
   diff -r share/mm/make <mm>/make
   ```

4. **The declared python floor matches what is tested.** `requires-python` and the
   classifiers in `pyproject.toml`, `find_package(Python ...)` in `CMakeLists.txt`, and the
   wheel matrix in `.github/workflows/pypi-wheels.yaml` agree with one another and with the
   interpreters CI exercises (`.github/workflows/mm.yaml`). The wheel matrix must not build
   for interpreters below the floor.

   To check an interpreter CI does not cover, build against it the way the conda-forge recipe
   does and run its `ctest` command: `micromamba create` an environment from
   `~/dv/login/conda/pyre.yaml` with the interpreter pinned, then configure with
   `-DPython_EXECUTABLE`, `-DPYRE_DEST_PACKAGES`, and the recipe's flags. Two things fail on
   this host and mean nothing for the floor: multi-rank mpi cases hang on macOS unless
   openmpi is told `--bind-to none`, which cmake makes opt-in through
   `PYRE_MPI_OVERSUBSCRIBE`, so exclude `_8$` or set the flag; and `externals/live.py`
   probes the host's package manager, which fails when the manager itself is broken, e.g.
   macports awaiting `port migrate` after an OS upgrade.

5. **The pip path builds.** The pull request gate `pr-pypi` builds a wheel for macOS and one
   for linux, and the sdist; `cibuildwheel` installs each wheel in a fresh environment, the sdist
   job installs the sdist in another, and both run `etc/ci/bindings.py` there. Prove the path by
   hand as well before tagging:

   - the sdist that `pypi-testpypi` uploads to TestPyPI, below, is the one these checks use,
     since the same kind of workflow builds the sdist of the release; where `build` is
     installed, `python -m build --sdist` from a clean checkout makes an equivalent one
   - **the sdist installs with its bindings.** `etc/release/wheel-check.sh` takes the sdist as
     well as a wheel: pip builds it in a fresh environment, as it does on a host without a
     matching wheel, and the check fails unless `pyre.libpyre` and `journal.libjournal` are
     loaded. pyre imports without its bindings, quietly, so an install that cannot find its
     libraries looks healthy until the bindings are checked
   - **the repaired wheel installs and imports.** Run the repair tool `cibuildwheel` runs,
     `delocate-wheel` on macOS or `auditwheel repair` on Linux, with the options in
     `pyproject.toml`, on a wheel built from that sdist; install the result into a fresh
     environment that has no pyre; and run `etc/ci/bindings.py` there, and check that
     `pyre.h5.libh5` is not `None`. The repair tools leave `libpyre` and `libjournal` out of the
     wheel's bundle: the wheel installs them in the `lib` folder of the environment, and the
     extension modules, and anything else built against that folder, share that one copy
   - **a tarball made by `git archive` knows its version.** The tarball GitHub offers for the
     tag, which conda-forge builds from, has no `.git`, and `setuptools_scm` takes the version
     from the entries git filled into `.git_archival.txt`. Make one, extract it, and ask
     `setuptools_scm` from inside it, in an environment that has it:

     ```
     git archive --format=tar.gz --prefix=pyre/ -o /tmp/pyre.tar.gz HEAD
     tar xzf /tmp/pyre.tar.gz -C /tmp && cd /tmp/pyre
     python -c "from setuptools_scm import get_version; print(get_version(root='.'))"
     ```

     Before the tag it answers the next patch version with a `devN` suffix; a `LookupError`, or
     a warning that git archive did not support describe output, means the entries were not
     found
   - **every wheel of the matrix builds.** `pypi-wheels` builds the wheels on the runners the
     release uses, and uploads only when a release is published, so a run started by hand
     rehearses the whole matrix without touching PyPI:

     ```
     gh workflow run pypi-wheels.yaml --ref main
     ```

     Its wheels are kept as artifacts of the run. Download one for macOS and one for linux, e.g.
     with `gh run download <run> -n pyre-wheels-cp313-manylinux_x86_64`, and check each on a
     machine of its kind with `etc/release/wheel-check.sh {wheel} {python} {c++ compiler}`: in a
     fresh environment it imports every compiled extension the wheel ships, reports the bindings
     the packages publish and which implementation of the journal answers, checks with
     `etc/ci/bindings.py` that the extensions load one copy of each of our libraries, from the
     `lib` folder of the environment, makes a project with
     `smith.pyre` from the templates, and builds and runs a toy against the headers and libraries
     the wheel installs
   - the `pypi-testpypi` workflow (`workflow_dispatch`, `ref: main`) uploads an sdist to
     TestPyPI; this is the only exercise of the trusted publishing path before the real one

   The uploads authenticate through trusted publishing, so each index must list the workflow
   that publishes to it: on test.pypi.org, `pypi-testpypi.yaml` with environment `testpypi`;
   on pypi.org, `pypi-source.yaml` and `pypi-wheels.yaml` with environment `pypi`. A missing
   entry fails the upload with `invalid-publisher` after the build has succeeded, and only
   the project owner can add one.

   The pypi workflows check out the repository with `fetch-depth: 0` so that `setuptools_scm`
   can see the tag; a shallow checkout yields a `0.1.devN` version. An untagged commit versions
   as `X.Y.Z.devN` with no local `+gHASH` suffix, since the indices refuse local versions; both
   `pyproject.toml` and the `get_version` call in `setup.py` say so, and the two must agree.
   The wheel matrix names runner labels that still exist; GitHub retires macOS labels every
   year or so, and a retired label fails every cell on it.

6. **The release notes are written.** A title of a few words that says what the release is
   about, and a body that describes every change since the previous tag, grouped by area, with
   breaking changes first. The body is documentation for downstream maintainers: floors that
   moved, surfaces that were removed or renamed, and what replaced them. Pull request numbers
   and contributors are credited. Draft the body in a file; the release is created from it.

   ```
   git log --format='%h %s' vPREV..HEAD
   gh pr list --state merged --base main --limit 200
   ```

7. **The checklist itself is current.** If this walk changed the process, update this file
   before the tag so the tag carries the process that produced it.

## The tag

8. **Tag the tip of main.** An annotated tag, `vX.Y.Z`, with the release title as its message.
   Minor releases carry feature work or floor changes; patch releases carry fixes only.

   ```
   git tag -a vX.Y.Z -m "title"
   git push origin vX.Y.Z
   ```

   The tag is the version. Once pushed, it is not moved; a mistake is fixed by a patch release.

## The boot bundle

9. **Build the boot bundle from the tagged tree.** The bundle is the pure python of `pyre`,
   `journal`, `merlin` and `survey` plus the boot entry point, zipped by the `pyre.boot`
   family of `mm` targets. Its version comes from `git describe`, so it must be built after
   the tag exists and from a checkout at the tag.

   ```
   mm pyre.boot
   ```

   The archive lands at `{tmpdir}/release/X.Y.Z/pyre-boot.zip`; `mm builder.info` shows the
   staging directory. Check that `unzip -l` lists `__main__.py` and the four packages, and that
   `python pyre-boot.zip --help` runs.

   Test the bundle before it is uploaded, whether for a new release or as a replacement. With
   every supported python, in an environment where `pyre` is not otherwise importable and from
   a directory outside any source tree, import the four packages from the archive

   ```
   env -i PATH=/usr/bin:/bin HOME=$PWD PYTHONPATH=$PWD/pyre-boot.zip \
       python3.X -B -c "import pyre, journal, merlin, survey; print(pyre.__file__)"
   ```

   and confirm that the path printed is inside `pyre-boot.zip`. The bundle carries no
   bindings, so this is what catches code that assumes them at import time; python 3.14 defers
   the evaluation of annotations, so a bundle that passes there can still fail on the older
   versions.

## The GitHub release

10. **Create the release on the tag**, with the title, the notes, and the boot bundle attached.

    ```
    gh release create vX.Y.Z --title "title" --notes-file notes.md pyre-boot.zip
    ```

    Publishing the release is the event that starts the pip workflows, so the bundle is
    attached in the same command rather than uploaded afterwards. The `mm` bootstrap fetches
    `releases/download/vX.Y.Z/pyre-boot.zip`, so the asset name is fixed.

11. **Verify the bootstrap, both ways.** On a host without `pyre`, or in a fresh environment,
    `bin/mm` from the extracted tag tarball downloads the bundle and runs; that exercises only
    the `sys.path` bootstrap. Its pin names the new release since step 3, while the driver in
    the `mm` repository names the previous one until step 14. The driver finds its make engine
    at `share/mm/make` beside it, so a copy of the script on its own does not run, and it needs
    GNU make 4.4 on `PATH`. The installer is a separate path: in a fresh conda environment with
    what the core needs, and no `pyre` importable

    ```
    conda create -n pyre-installer -c conda-forge python cxx-compiler make git pybind11 pyyaml
    ```

    run the downloaded asset to completion

    ```
    timeout 1800 python pyre-boot.zip --interactive=no --channel=release --tag=vX.Y.Z \
        --target=<dir> --mode=conda
    ```

    and confirm that the bootstrapper's banner appears exactly once, that its audit marks the
    core framework buildable (without pybind11 or the python headers it stops there, before
    staging the source), that the build gets past
    the package database, and that the installed package imports with its extensions loaded
    and `pyre.meta.version` naming the release. Run it under `timeout`, since the failure mode
    of a broken relaunch is unbounded recursion, and stop it by pid, never by a pattern, on a
    machine other people build on.

    A bundle that turns out broken is replaced in place: fix on `main`, rebuild with
    `mm pyre.boot`, and `gh release upload vX.Y.Z pyre-boot.zip --clobber`; the tag does not
    move, both bootstrap paths download by URL, and the release body records the commit the
    replacement was built from. A rebuilt bundle carries the python packages only; the `mm`
    engine under `share/mm` that a release build uses comes from the tarball, so an engine
    fix reaches release builds with the next tag.

## The distributions

12. **PyPI.** Publishing the release triggers `pypi-source` (the sdist) and `pypi-wheels` (one
    wheel per interpreter and platform in the matrix). Both upload through trusted publishing
    in the `pypi` environment. Watch them to completion:

    ```
    gh run list --workflow pypi-source.yaml --limit 1
    gh run list --workflow pypi-wheels.yaml --limit 1
    ```

    Then confirm that `https://pypi.org/project/pyre/` shows the version and the expected
    files, and that `pip install pyre==X.Y.Z` in a fresh environment installs a wheel that
    imports with its extensions loaded, on at least one platform: `pip download pyre==X.Y.Z
    --no-deps` fetches the wheel for the host, and `etc/release/wheel-check.sh` runs the same
    checks on it as on the rehearsal. Check the sdist the same way, on macOS and on linux: `pip
    download pyre==X.Y.Z --no-deps --no-binary :all:` fetches it. A wheel cell that fails
    leaves the others in place; fix the cell and rerun the workflow by hand
    (`workflow_dispatch`); the uploads skip files already present. A wheel that uploaded but
    does not work cannot be replaced under its name: delete the file on pypi.org (each file
    has its own delete, under the release's file list), keep the sdist, and cut a patch
    release.

13. **conda-forge.** The feedstock at `github.com/conda-forge/pyre-feedstock` builds from
    the GitHub tag tarball. The bot opens a version bump pull request within hours of the
    release; if it does not, open one by hand: `recipe/meta.yaml` gets the new version, the
    `sha256` of `https://github.com/pyre/pyre/archive/vX.Y.Z.tar.gz`, and `build: number: 0`.
    Review the recipe against the release: floors that moved (compilers, hdf5, python) belong
    in the requirements; tests that need packages the recipe does not list are excluded from
    the test phase or the packages are added under `test: requires`. The recipe's test phase
    imports `pyre`, `journal` and `pyre.h5` and asserts the extensions loaded, allocates
    through `pyre.memory`, opens a journal channel, and checks the templates under
    `pyre.prefix`; the `ctest` it once ran found no tests and passed vacuously for years.
    Legs fail on the network: the Azure macOS runners on `conda.anaconda.org` timeouts, the
    linux legs on pulling their image from quay.io. Such a leg is rerun, never fixed in the
    recipe; a comment of `@conda-forge-admin, please restart ci` reruns the matrix, and GitHub
    reruns a single failed job. Merge when it is green; the packages appear on
    `api.anaconda.org` within the hour, as many files as the previous release had, and on the
    CDN some time after. micromamba keeps the channel's shard index in its package cache and
    reuses it even with `--repodata-ttl 0`, so a search, or an environment made from the usual
    cache, can miss a version the channel already lists. Read
    `https://conda.anaconda.org/conda-forge/<subdir>/repodata.json.zst` directly to see the
    upload, and make the fresh environment for the recipe's checks with `CONDA_PKGS_DIRS`
    pointing at an empty folder, which gives it an index of its own:

    ```
    CONDA_PKGS_DIRS=<empty dir> micromamba create -p <env> -c conda-forge \
        pyre=X.Y.Z python pyyaml ruamel.yaml
    ```

    Then repeat the recipe's checks by hand in that environment.

## After the release

14. **Update the pins that could not be verified before, and release `mm`.** The pin in the
    `mm` repository names the new release now that its boot bundle is published; check that
    `releases/download/vX.Y.Z/pyre-boot.zip` downloads before merging it. Then cut an `mm`
    release from the commit that carries the pin, so that the latest `mm` release has the engine
    this release ships under `share/mm`. If the bootstrap in either repository needed changes
    discovered in step 11, they land on `main` after the release and ride the next one.

15. **Record what the walk taught.** Anything that surprised, failed, or had to be done by
    hand goes into this file.


<!-- end of file -->
