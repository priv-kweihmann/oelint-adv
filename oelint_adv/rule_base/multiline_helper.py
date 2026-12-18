import re
from typing import List, Union

from oelint_parser.cls_item import FlagAssignment, Variable
from oelint_parser.cls_stash import Stash
from oelint_parser.constants import CONSTANTS

QUOTES = ('"', "'")
LINE_SEP = '\x1b'
LINE_CONT = '\\\n'
DEFAULT_INDENT = 4
DEFAULT_MAX_WIDTH = 130
DEFAULT_WRAP_VARS = ['DESCRIPTION']
STYLES = ('auto', 'indent', 'quote')
DEFAULT_STYLE = 'auto'


def get_indent() -> int:
    """Get the configured indent of multiline assignments

    Returns:
        int: number of spaces
    """
    values = CONSTANTS.GetByPath('oelint-multilineident/indent')
    if not isinstance(values, list):
        return DEFAULT_INDENT
    valid = [x for x in values if isinstance(x, int) and not isinstance(x, bool) and x > 0]
    return valid[-1] if valid else DEFAULT_INDENT


def get_style() -> str:
    """Get the configured indent style of multiline assignments

    Returns:
        str: 'indent' for the configured indent, 'quote' for the alignment
             with the opening quote, 'auto' to detect it per assignment
    """
    values = CONSTANTS.GetByPath('oelint-multilineident/style')
    if not isinstance(values, list):
        return DEFAULT_STYLE
    valid = [x for x in values if x in STYLES]
    return valid[-1] if valid else DEFAULT_STYLE


def has_blank_continuation(segments: List[str]) -> bool:
    """Check if a line ends with a line continuation followed by blanks

    BitBake strips a line before looking for the line continuation, so it is a line continuation
    as well. The lines are only split at a line continuation without blanks, see get_segments,
    so the line after it isn't known to the rules, moving the lines would make the line continuation
    part of the value.

    Args:
        segments (List[str]): lines of the value, see get_segments

    Returns:
        bool: True if a line ends with a line continuation followed by blanks
    """
    return any(re.search(r'\\[ \t]+\n', x) for x in segments)


def get_max_width() -> int:
    """Get the configured maximum line length of wrapped assignments

    Returns:
        int: number of characters, including indent and line continuation
    """
    values = CONSTANTS.GetByPath('oelint-multilineident/max-width')
    if not isinstance(values, list):
        return DEFAULT_MAX_WIDTH
    valid = [x for x in values if isinstance(x, int) and not isinstance(x, bool) and x > 0]
    return valid[-1] if valid else DEFAULT_MAX_WIDTH


def is_wrapped(item: Union[Variable, FlagAssignment]) -> bool:
    """Check if the lines of an item are limited in length by configuration

    Args:
        item (Union[Variable, FlagAssignment]): item to check

    Returns:
        bool: True if the name of the item is in oelint-multilineident/wrap-vars
    """
    values = CONSTANTS.GetByPath('oelint-multilineident/wrap-vars')
    if not isinstance(values, list):
        values = DEFAULT_WRAP_VARS
    return item.VarName in values


def is_wrappable(segments: List[str]) -> bool:
    """Check if the lines of a value can be re-wrapped without changing the content

    Args:
        segments (List[str]): lines of the value, see get_segments

    Returns:
        bool: True if the quotes are on their own lines, no inline python is used
              and no line ends with a line continuation followed by blanks
    """
    if len(segments) < 3 or segments[0].strip() not in QUOTES or segments[-1].strip() not in QUOTES:
        return False
    if has_blank_continuation(segments):
        return False
    return not any('${@' in x for x in segments)


def get_long_lines(segments: List[str]) -> List[int]:
    """Get the lines that are longer than allowed and could be shortened

    Args:
        segments (List[str]): lines of the value, see get_segments

    Returns:
        List[int]: indexes of the lines. A line that consists of a single word is never returned
    """
    if not is_wrappable(segments):
        return []
    width = get_max_width()
    return [i for i, x in enumerate(segments[1:-1], start=1) if len(x) + 1 > width and len(x.split()) > 1]


def wrap(segments: List[str], indent: int) -> None:
    """Fill the content lines up to the configured width

    Args:
        segments (List[str]): lines of the value, changed in place, has to be wrappable
        indent (int): indent of the content lines
    """
    prefix = ' ' * indent
    width = get_max_width()
    lines: List[str] = []
    for word in ' '.join(segments[1:-1]).split():
        # indent, a blank in front of the line continuation and the continuation itself
        if lines and len(lines[-1]) + len(word) + 3 <= width:
            lines[-1] += f' {word}'
        else:
            lines.append(prefix + word)
    segments[1:-1] = [f'{x} ' for x in lines]


def is_ignored(item: Union[Variable, FlagAssignment]) -> bool:
    """Check if an item is excluded from the indent check by configuration

    Args:
        item (Union[Variable, FlagAssignment]): item to check

    Returns:
        bool: True if the name of the item is in oelint-multilineident/ignore-vars
    """
    values = CONSTANTS.GetByPath('oelint-multilineident/ignore-vars')
    return isinstance(values, list) and item.VarName in values


def get_items(stash: Stash, _file: str) -> List[Union[Variable, FlagAssignment]]:
    """Get all variables and flag assignments of a file

    Args:
        stash (Stash): the stash
        _file (str): file to look at

    Returns:
        List[Union[Variable, FlagAssignment]]: items that can be multiline assignments
    """
    items = []
    for classifier in (Variable.CLASSIFIER, FlagAssignment.CLASSIFIER):
        items.extend(stash.GetItemsFor(filename=_file, classifier=classifier))
    return items


def get_segments(item: Union[Variable, FlagAssignment]) -> List[str]:
    """Split the value of a variable or a flag assignment into its physical lines

    The lines are taken from RealRaw, as Raw has inline python expanded.

    Args:
        item (Union[Variable, FlagAssignment]): item to split

    Returns:
        List[str]: lines, the first one starts with the opening quote
                   and the last one ends with the closing quote.
                   Empty if the value can't be determined
    """
    value = getattr(item, 'VarValue', None)
    quote = (item.Value if value is None else value)[:1]
    if quote not in QUOTES:
        return []
    begin = item.RealRaw.find(quote)
    end = item.RealRaw.rfind(quote)
    if begin < 0 or end <= begin:
        return []
    return item.RealRaw[begin:end + 1].split(LINE_CONT)


def get_quote_column(item: Union[Variable, FlagAssignment], segments: List[str]) -> int:
    """Get the column right after the opening quote

    Args:
        item (Union[Variable, FlagAssignment]): item the lines belong to
        segments (List[str]): lines of the value, see get_segments

    Returns:
        int: column of the first character after the opening quote on its line
    """
    begin = item.RealRaw.find(segments[0][0])
    return begin - item.RealRaw.rfind('\n', 0, begin)


def reindent(segments: List[str], first: int, indent: int) -> None:
    """Indent content lines, keeping their relative indentation

    Args:
        segments (List[str]): lines of the value, changed in place
        first (int): index of the first content line
        indent (int): indent of the least indented content line
    """
    lines = range(first, len(segments) - 1)
    indents = [len(segments[i]) - len(segments[i].lstrip(' \t')) for i in lines if segments[i].strip()]
    if not indents:
        return
    common = min(indents)
    for i in lines:
        if segments[i].strip():
            segments[i] = ' ' * indent + segments[i][common:]


def apply_segments(item: Union[Variable, FlagAssignment], segments: List[str]) -> bool:
    """Write changed lines back into the item

    Args:
        item (Union[Variable, FlagAssignment]): item to change
        segments (List[str]): new lines

    Returns:
        bool: True if the item was changed
    """
    old = LINE_CONT.join(get_segments(item))
    new = LINE_CONT.join(segments)
    if not old or old == new or old not in item.RealRaw:
        return False

    def _rreplace(in_: str) -> str:
        head, found, tail = in_.rpartition(old)
        return head + new + tail if found else in_

    if hasattr(item, 'VarValue'):
        item.VarValue = new.replace(LINE_CONT, LINE_SEP).replace('\\"', f'{LINE_SEP}"')
    item.Raw = _rreplace(item.Raw)
    item.RealRaw = _rreplace(item.RealRaw)
    return True
