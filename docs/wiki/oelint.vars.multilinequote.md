# oelint.vars.multilinequote

severity: inactive

## Example

On every multiline variable assignment

```
A = "a \
    b \
    "
```

or

```
A = "\
    a \
    b"
```

## Why is this bad?

This rule enforces a stricter layout than the
[Yocto project style guide](https://docs.yoctoproject.org/contributor-guide/recipe-style-guide.html#variable-formatting),
which allows a value on the line of the opening quote. Having

* no value in the line of the assignment, only the opening quote followed by the line continuation
* the closing quote alone on the last line

makes every line of the value look the same, so lines can be added, removed or sorted easily.

The rule is inactive by default and has to be enabled through a
[rule file](https://github.com/priv-kweihmann/oelint-adv#defining-a-ruleset)

```json
{
    "oelint.vars.multilinequote": "info"
}
```

The indent of the values in between and of the closing quote, which always starts at the beginning
of the line, is checked by
[oelint.vars.multilineident](https://github.com/priv-kweihmann/oelint-adv/blob/master/docs/wiki/oelint.vars.multilineident.md)

## Ways to fix it

```
A = "\
    a \
    b \
"
```

The `--fix` will move the value of the first line into its own line,
and the closing quote into a line on its own, at the beginning of the line.
With the style `quote` of `oelint-multilineident/style` the moved value is aligned with the opening quote.
Values with a line continuation followed by blanks (`\ ` at the end of a line) are neither reported nor changed,
BitBake treats it as a line continuation, but the lines can't be told apart, so moving them could change the value.

The indent used for the moved value can be changed through the constant `oelint-multilineident/indent`
(see [oelint.vars.multilineident](https://github.com/priv-kweihmann/oelint-adv/blob/master/docs/wiki/oelint.vars.multilineident.md))
