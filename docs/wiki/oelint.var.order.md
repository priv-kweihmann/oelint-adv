# oelint.var.order

severity: warning

## Example

In ``my-recipe_1.0.bb``

```
inherit cmake

SRCREV = "f161ebd29699d93411cec0915c5133c0f3229a28"
SRC_URI = "git://some.repo.com/repo.git"
```

## Why is this bad?

For readability and to avoid situations where immediate variable expansion is used (``:=`` operator), variables should be
set in the defined order.

## Ways to fix it

Use ``--fix`` to sort adjacent single-line ``=`` assignments in the current file.
The rule uses the configured ``variables/order`` list and keeps repeated assignments to the same variable in their original order.
Blank lines, comments, unlisted variables and other statements separate groups.
An assignment immediately after a comment stays in place, as do overrides, inline Python and other assignment operators.
Review any remaining warnings manually.

To disable both the check and the fix, save ``{"variables": {"order": []}}`` in ``order.json``
and pass ``--constantmods=order.json``.

The following order comes from the default ``variables/order`` list in [oelint.json](../../oelint_adv/data/oelint.json).

- SUMMARY
- DESCRIPTION
- AUTHOR
- HOMEPAGE
- BUGTRACKER
- SECTION
- LICENSE
- LIC_FILES_CHKSUM
- DEPENDS
- PROVIDES
- PV
- SRC_URI
- SRCREV
- S
- inherit
- PACKAGECONFIG
- EXTRA_QMAKEVARS_POST
- EXTRA_OECONF
- PACKAGE_ARCH
- PACKAGES
- FILES
- RDEPENDS
- RRECOMMENDS
- RSUGGESTS
- RPROVIDES
- RCONFLICTS
- BBCLASSEXTEND

```
SRC_URI = "git://some.repo.com/repo.git"
SRCREV = "f161ebd29699d93411cec0915c5133c0f3229a28"

inherit cmake
```
