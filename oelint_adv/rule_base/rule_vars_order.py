from typing import List

from oelint_parser.cls_item import Comment, Variable
from oelint_parser.cls_stash import Stash
from oelint_parser.constants import CONSTANTS

from oelint_adv.cls_rule import Rule


class VarsOrder(Rule):
    def __init__(self) -> None:
        super().__init__(id='oelint.var.order',
                         severity='warning',
                         message='<FOO>',
                         appendix=[self.__cleanname(x) for x in CONSTANTS.GetByPath('variables/order')])

    def __cleanname(self, _input: str) -> str:
        return _input.replace('$', '').replace('{', '').replace('}', '')

    def fix(self, _file: str, stash: Stash) -> List[str]:
        """Sort adjacent plain assignments without crossing comments or other statements."""
        order = CONSTANTS.GetByPath('variables/order')
        if not order:
            return []

        items = stash.GetItemsFor(filename=_file, nolink=True)
        changed = set()
        block = []
        previous = None
        for item in [*items, None]:
            if (isinstance(item, Variable) and not isinstance(previous, Comment) and
                    item.VarName in order and not item.SubItem and
                    item.VarOp.strip() == '=' and not item.InlineBlocks and
                    item.RealRaw.endswith('\n') and item.RealRaw.count('\n') == 1 and
                    self.finding(_file, item.InFileLine, appendix=self.__cleanname(item.VarName))):
                block.append(item)
            else:
                for slot, source in zip(block, sorted(block, key=lambda x: order.index(x.VarName))):
                    if source is slot:
                        continue
                    # InFileLine is read-only. Move the parsed assignment along with its text.
                    moved = Variable(origin=source.Origin, line=slot.Line, infileline=slot.InFileLine,
                                     rawtext=source.Raw, realraw=source.RealRaw, inline_blocks=source.InlineBlocks,
                                     new_style_override_syntax=source.IsNewStyleOverrideSyntax,
                                     name=source.VarName, value=source.VarValue, operator=source.VarOp)
                    moved.IncludedFrom = source.IncludedFrom
                    stash.Remove(slot)
                    stash.Append(moved)
                    changed.add(_file)
                block = []
            previous = item
        return list(changed)

    def check(self, _file: str, stash: Stash) -> List[Rule.Finding]:
        res = []
        _files = {item.Origin for item in stash.GetItemsFor(filename=_file, classifier=Variable.CLASSIFIER)}
        for _single_file in _files:
            items: List[Variable] = stash.GetItemsFor(filename=_single_file, classifier=Variable.CLASSIFIER, nolink=True)
            for item in items:
                _func_before = sorted(
                    [x for x in items if x.Line < item.Line and x.VarName in CONSTANTS.GetByPath('variables/order')], key=lambda x: x.Line, reverse=True)
                if any(_func_before):
                    _func_before = _func_before[0]
                    if item.VarName not in CONSTANTS.GetByPath('variables/order'):
                        continue
                    if CONSTANTS.GetByPath('variables/order').index(item.VarName) < CONSTANTS.GetByPath('variables/order').index(_func_before.VarName):
                        res += self.finding(item.Origin, item.InFileLine,
                                            "'{a}' should be placed before '{b}'".format(
                                                a=item.VarName, b=_func_before.VarName), appendix=self.__cleanname(item.VarName))
        return res
