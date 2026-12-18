from typing import List, Tuple, Union

from oelint_parser.cls_item import FlagAssignment, Variable
from oelint_parser.cls_stash import Stash

from oelint_adv.cls_rule import Rule
from oelint_adv.rule_base.multiline_helper import QUOTES, apply_segments, get_indent, get_items, get_long_lines, get_max_width, get_quote_column, get_segments, get_style, is_ignored, is_wrapped, wrap


class VarMultiLineIndent(Rule):
    def __init__(self) -> None:
        super().__init__(id='oelint.vars.multilineident',
                         severity='info',
                         message='On a multiline assignment, line indent is desirable. {a} set, {b} desirable')

    @staticmethod
    def __indent_of(line: str) -> int:
        return len(line) - len(line.lstrip())

    def __line_stats(self, item: Union[Variable, FlagAssignment], segments: List[str]) -> Tuple[int, List[Tuple[int, int, List[int]]]]:
        """Get the indent to use and the actual and allowed indents of every line to be checked

        Lines are indented by the configured indent or aligned with the opening quote,
        as configured by oelint-multilineident/style.
        If the value starts on the line of the opening quote, only the alignment is valid.
        With the style 'auto' the first line that uses one of them sets the style of the whole value.
        A closing quote on its own line always starts at the beginning of the line.

        Args:
            item (Union[Variable, FlagAssignment]): item the lines belong to
            segments (List[str]): lines of the value, see multiline_helper.get_segments

        Returns:
            Tuple[int, List[Tuple[int, int, List[int]]]]: indent to use, index, actual and allowed indents of the lines
        """
        if len(segments) < 2:
            return (0, [])
        lines = []
        for index, line in enumerate(segments[1:], start=1):
            if not line.strip() or line.strip() in QUOTES:
                continue
            lines.append((index, self.__indent_of(line)))
        style = get_style()
        column = get_quote_column(item, segments)
        res = []
        indent = 0
        if lines:
            if segments[0][1:].strip() or style == 'quote':
                allowed = [column]
            elif style == 'indent':
                allowed = [get_indent()]
            else:
                allowed = [get_indent(), column]
            used = [actual for _, actual in lines if actual in allowed]
            indent = used[0] if used else min(allowed, key=lambda x, a=lines[0][1]: (abs(x - a), x))
            res = [(index, actual, [indent]) for index, actual in lines]
        if segments[-1].strip() in QUOTES:
            res.append((len(segments) - 1, self.__indent_of(segments[-1]), [0]))
        return (indent, res)

    def check(self, _file: str, stash: Stash) -> List[Rule.Finding]:
        res = []
        for i in get_items(stash, _file):
            if is_ignored(i):
                continue
            _, lines = self.__line_stats(i, get_segments(i))
            for index, actual, allowed in lines:
                if actual not in allowed:
                    res += self.finding(i.Origin, i.InFileLine + index,
                                        self.format_message(a=actual, b=' or '.join(str(x) for x in allowed)),
                                        blockoffset=i.InFileLine)
            if is_wrapped(i):
                segments = get_segments(i)
                for index in get_long_lines(segments):
                    res += self.finding(i.Origin, i.InFileLine + index,
                                        f'On a multiline assignment of {i.VarName}, line is {len(segments[index]) + 1} '
                                        f'characters long, {get_max_width()} allowed',
                                        blockoffset=i.InFileLine)
        return res

    def fix(self, _file: str, stash: Stash) -> List[str]:
        res = []
        for i in get_items(stash, _file):
            if is_ignored(i):
                continue
            segments = get_segments(i)
            indent, lines = self.__line_stats(i, segments)
            for index, actual, allowed in lines:
                if actual not in allowed:
                    target = min(allowed, key=lambda x, a=actual: (abs(x - a), x))
                    segments[index] = ' ' * target + segments[index].lstrip()
            if is_wrapped(i) and get_long_lines(segments):
                wrap(segments, indent)
            if apply_segments(i, segments):
                res.append(_file)
        return res
