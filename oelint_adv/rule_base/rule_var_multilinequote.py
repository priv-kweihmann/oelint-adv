from typing import List

from oelint_parser.cls_stash import Stash

from oelint_adv.cls_rule import Rule
from oelint_adv.rule_base.multiline_helper import QUOTES, apply_segments, get_indent, get_items, get_long_lines, get_quote_column, get_segments, get_style, has_blank_continuation, is_ignored, is_wrapped, reindent, wrap


class VarMultiLineQuote(Rule):
    def __init__(self) -> None:
        super().__init__(id='oelint.vars.multilinequote',
                         severity='inactive',
                         message='{msg}')

    @staticmethod
    def __is_applicable(segments: List[str]) -> bool:
        return len(segments) > 1 and segments[0][:1] in QUOTES and segments[-1].endswith(segments[0][0]) \
            and not has_blank_continuation(segments)

    def check(self, _file: str, stash: Stash) -> List[Rule.Finding]:
        res = []
        for i in get_items(stash, _file):
            segments = get_segments(i)
            if not self.__is_applicable(segments):
                continue
            if segments[0][1:].strip():
                res += self.finding(i.Origin, i.InFileLine,
                                    self.format_message(msg='Multiline assignment must start with a quote '
                                                            'and a line continuation, without any value'),
                                    blockoffset=i.InFileLine)
            if segments[-1].strip() != segments[0][0]:
                res += self.finding(i.Origin, i.InFileLine + len(segments) - 1,
                                    self.format_message(msg='Closing quote must be on its own line'),
                                    blockoffset=i.InFileLine)
        return res

    def fix(self, _file: str, stash: Stash) -> List[str]:
        res = []
        for i in get_items(stash, _file):
            segments = get_segments(i)
            if not self.__is_applicable(segments):
                continue
            quote = segments[0][0]
            # with the style 'quote' the moved value is aligned with the opening quote
            indent = get_quote_column(i, segments) if get_style() == 'quote' else get_indent()
            _opening = segments[0][1:].strip()
            changed = False
            first = 1
            if _opening:
                segments[0] = quote
                segments.insert(1, ' ' * indent + _opening + ' ')
                first = 2
                changed = True
            if segments[-1].strip() != quote:
                segments[-1] = segments[-1][:-1].rstrip() + ' '
                segments.append(quote)
                changed = True
            if changed:
                reindent(segments, first, indent)
                segments[-1] = quote
                # the value moved out of the line of the opening quote can be re-arranged now
                if is_wrapped(i) and not is_ignored(i) and get_long_lines(segments):
                    wrap(segments, indent)
            if apply_segments(i, segments):
                res.append(_file)
        return res
