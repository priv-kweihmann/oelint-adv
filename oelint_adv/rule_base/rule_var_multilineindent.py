from typing import List, Tuple

from oelint_parser.cls_stash import Stash

from oelint_adv.cls_rule import Rule
from oelint_adv.rule_base.multiline_helper import QUOTES, apply_segments, get_indent, get_items, get_long_lines, get_max_width, get_segments, is_ignored, is_wrapped, wrap


class VarMultiLineIndent(Rule):
    def __init__(self) -> None:
        super().__init__(id='oelint.vars.multilineident',
                         severity='info',
                         message='On a multiline assignment, line indent is desirable. {a} set, {b} desirable')

    @staticmethod
    def __indent_of(line: str) -> int:
        return len(line) - len(line.lstrip())

    def __line_stats(self, segments: List[str]) -> List[Tuple[int, int, List[int]]]:
        """Get indent information for every line to be checked

        Args:
            segments (List[str]): lines of the value, see multiline_helper.get_segments

        Returns:
            List[Tuple[int, int, List[int]]]: index of the line, actual indent, allowed indents
        """
        res = []
        if len(segments) < 2:
            return res
        indent = get_indent()
        for index, line in enumerate(segments[1:], start=1):
            if not line.strip() or line.strip() in QUOTES:
                continue
            res.append((index, self.__indent_of(line), [indent]))
        return res

    def check(self, _file: str, stash: Stash) -> List[Rule.Finding]:
        res = []
        for i in get_items(stash, _file):
            if is_ignored(i):
                continue
            for index, actual, allowed in self.__line_stats(get_segments(i)):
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
            for index, actual, allowed in self.__line_stats(segments):
                if actual in allowed:
                    continue
                target = min(allowed, key=lambda x, a=actual: (abs(x - a), x))
                segments[index] = ' ' * target + segments[index].lstrip()
            if is_wrapped(i) and get_long_lines(segments):
                wrap(segments)
            if apply_segments(i, segments):
                res.append(_file)
        return res
