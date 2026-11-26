# oelint.vars.featurescheck

severity: inactive

## Example

In `recipe.bb`

```
REQUIRED_DISTRO_FEATURES = "systemd"
```

## Why is this bad?

The `ANY_OF_*_FEATURES`, `REQUIRED_*_FEATURES` and `CONFLICT_*_FEATURES`
variables (for `DISTRO`, `MACHINE`, `COMBINED`, `IMAGE` and `TUNE`) can be set
from several places, like classes, includes and bbappends. Plain assignments
and operators like `=` or `+=` are applied immediately, so they can overwrite
or be overwritten depending on the inherit order. For example, if a recipe
inherits two classes that both set the variable with `=`, the value set by the
class inherited first is lost, because the second class overwrites it.
`:append`, `:prepend` and `:remove` are deferred until the end of parsing and
don't depend on that order.

Plain assignments are the common style in OE-Core recipes, so this rule is
meant for layers that want to enforce the deferred style as a project policy.

The variables checked can be configured through the constant
`oelint-featurescheck-vars` (list of string) of the
[Constants interface](https://github.com/priv-kweihmann/oelint-adv/tree/master/docs/constants.md).
By default it contains all `ANY_OF_*_FEATURES`, `REQUIRED_*_FEATURES` and
`CONFLICT_*_FEATURES` variables listed above.

E.g. to check a custom variable as well, create a json file

```json
{
    "oelint-featurescheck-vars": [
        "MY_REQUIRED_FEATURES"
    ]
}
```

and pass it with `--constantmods=+<file>`. To stop checking a variable,
pass a file that lists it with `--constantmods=-<file>`.

## Ways to fix it

```
REQUIRED_DISTRO_FEATURES:append = " systemd"
```

or, to remove a value that was set elsewhere

```
REQUIRED_DISTRO_FEATURES:remove = "systemd"
```
