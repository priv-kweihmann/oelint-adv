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

For better readability every line of a multiline assignment should use the same indent.

The style of the [Yocto project style guide](https://docs.yoctoproject.org/contributor-guide/recipe-style-guide.html#variable-formatting)
is the alignment with the opening quote (`OPTION_A` and `OPTION_B`).
oelint-adv also supports a fixed indent (default: 4 spaces, `OPTION_C`).
The default style is `auto`, which accepts both.

```
OPTION_A = "a \
            b \
"

OPTION_B = "\
            a \
            b \
"

OPTION_C = "\
    a \
    b \
"
```

If the value starts on the line of the opening quote (`OPTION_A`), the lines have to be aligned with the quote.
Otherwise (`OPTION_B` and `OPTION_C`) the first line that uses one of the two indents sets the style,
all other lines of the value have to use the same one, no additional levels are valid.
That includes the continuation lines of inline python expressions or shell statements.
A closing quote on its own line always starts at the beginning of the line, whatever style is used.
Which of the two styles is valid can be enforced through configuration, see below.

The value of the variable `DESCRIPTION` is limited in line length as well,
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

The `--fix` will move every line to the indent of the style used.
If no line uses a valid indent, the one closest to the indent of the first line is used.
In the value of a variable with limited line length the words are re-arranged, so no line
(indent, text and line continuation) is longer than the configured width. A single word that
is longer than the width is kept on a line of its own.
Values that contain inline python (`${@...}`) or a line continuation followed by blanks are never re-arranged.

## Configuration

The fixed indent can be changed through the constant `oelint-multilineident/indent` (list of integers, default: `[4]`).
The last valid entry (greater than 0) is used, so the value can be overridden, but also be
added with the `+` prefix of `--constantmods`. Entries that aren't a positive integer are ignored.

```json
{
    "oelint-multilineident": {
        "indent": [2]
    }
}
```

Which of the two indents is valid can be set through the constant `oelint-multilineident/style`
(list of strings, default: `["auto"]`, the last valid entry is used)

* `auto`: the style is detected per assignment, the first line that uses the fixed indent or the alignment
  with the opening quote sets it. Different assignments may use different styles,
  set `indent` or `quote` to enforce one of them.
* `indent`: only the fixed indent
* `quote`: only the alignment with the opening quote, as in the example of the style guide

```
FOO = "\
       a \
       b \
"
```

If the value starts on the line of the opening quote, the lines have to be aligned with the quote in any case.
To use the fixed indent for those as well, enable
[oelint.vars.multilinequote](https://github.com/priv-kweihmann/oelint-adv/blob/master/docs/wiki/oelint.vars.multilinequote.md),
which moves the value into a line of its own.

```json
{
    "oelint-multilineident": {
        "style": ["quote"]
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
(list of integers, default: `[130]`, the last valid entry is used). The line length includes the indent
and the line continuation. The variables are listed in the constant `oelint-multilineident/wrap-vars`
(list of variable names, default: `["DESCRIPTION"]`). The name is compared without overrides.
Use the `+` prefix of `--constantmods` to add more variables, or override the list with `[]` to disable the check.

```json
{
    "oelint-multilineident": {
        "max-width": [100],
        "wrap-vars": ["DESCRIPTION", "FOO_DESC"]
    }
}
```
