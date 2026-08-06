from typing import List

from oelint_parser.cls_item import Variable
from oelint_parser.cls_stash import Stash
from oelint_parser.rpl_regex import RegexRpl

from oelint_adv.cls_rule import Rule


class VarUnpackdir(Rule):
    def __init__(self) -> None:
        super().__init__(id='oelint.vars.unpackdir',
                         severity='error',
                         valid_from_release='styhead',
                         message='Use ${UNPACKDIR} instead of ${WORKDIR}')

    def check(self, _file: str, stash: Stash) -> List[Rule.Finding]:
        res = []
        items: List[Variable] = stash.GetItemsFor(filename=_file, classifier=Variable.CLASSIFIER)
        for i in items:
            # S_<suffix> is a variable of its own, so it can't be filtered by name in GetItemsFor
            if not RegexRpl.match(r'^S(_.+)?$', i.VarName):
                continue
            if '${WORKDIR}' in i.VarValueStripped:
                res += self.finding(i.Origin, i.InFileLine)
        return res
