# oelint.vars.multilineident

severity: info

## Example

On every multiline variable or flag assignment

```
A = "\
    a \
b \
        c \
"
```

## Why is this bad?

For better readability the [Yocto project style guide](https://docs.yoctoproject.org/contributor-guide/recipe-style-guide.html#variable-formatting)
suggests to use a common indent (4 spaces) on every line of a multiline assignment.

Every line of the value has to use the base indent (default: 4 spaces), no additional
levels are valid. That includes the continuation lines of inline python expressions
or shell statements.

The value of the variables `DESCRIPTION` and `SUMMARY` is limited in line length as well,
see the configuration below.

The position of the opening and closing quotes is checked by
[oelint.vars.multilinequote](https://github.com/priv-kweihmann/oelint-adv/blob/master/docs/wiki/oelint.vars.multilinequote.md)

## Ways to fix it

```
A = "\
    a \
    b \
    c \
"
```

The `--fix` will move every line to the base indent. In the value of a variable with limited line length
the words are re-arranged, so no line (indent, text and line continuation) is longer than the
configured width. A single word that is longer than the width is kept on a line of its own.
Values that contain inline python (`${@...}`) are never re-arranged.

## Configuration

The base indent can be changed through the constant `oelint-multilineident/indent` (list of integers, default: `[4]`).
The last valid entry (greater than 0) is used, so the value can be overridden, but also be
added with the `+` prefix of `--constantmods`. Entries that aren't a positive integer are ignored.

```json
{
    "oelint-multilineident": {
        "indent": [2]
    }
}
```

Variables whose value can't be indented, because the indent is part of the content,
can be excluded through the constant `oelint-multilineident/ignore-vars` (list of variable names, default: empty).
Ignored variables are neither reported nor changed by `--fix`.
The name is compared without overrides, so `FOO:${PN}` is covered as well.

```json
{
    "oelint-multilineident": {
        "ignore-vars": ["FOO"]
    }
}
```

Lines of the listed variables must not be longer than the constant `oelint-multilineident/max-width`
(list of integers, default: `[80]`, the last valid entry is used). The line length includes the indent
and the line continuation. The variables are listed in the constant `oelint-multilineident/wrap-vars`
(list of variable names, default: `["DESCRIPTION", "SUMMARY"]`). The name is compared without overrides.
Use the `+` prefix of `--constantmods` to add more variables, or override the list with `[]` to disable the check.

```json
{
    "oelint-multilineident": {
        "max-width": [100],
        "wrap-vars": ["DESCRIPTION", "SUMMARY", "FOO_DESC"]
    }
}
```
