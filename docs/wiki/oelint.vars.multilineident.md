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

The `--fix` will move every line to the base indent.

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
