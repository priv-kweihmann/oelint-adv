from typing import List

from oelint_parser.cls_item import Variable
from oelint_parser.cls_stash import Stash
from oelint_parser.constants import CONSTANTS

from oelint_adv.cls_rule import Rule


class VarsFeaturesCheck(Rule):
    def __init__(self) -> None:
        super().__init__(id='oelint.vars.featurescheck',
                         severity='inactive',
                         message="'{var}' should be set with ':append', ':prepend' or ':remove'")

    def check(self, _file: str, stash: Stash) -> List[Rule.Finding]:
        res = []
        _vars = CONSTANTS.GetByPath('oelint-featurescheck-vars')
        # an empty attributeValue would match every variable
        if not _vars:
            return res
        for i in stash.GetItemsFor(filename=_file,
                                   classifier=Variable.CLASSIFIER,
                                   attribute=Variable.ATTR_VAR,
                                   attributeValue=_vars):
            if {'append', 'prepend', 'remove'} & set(i.SubItems):
                continue
            res += self.finding(i.Origin, i.InFileLine,
                                override_msg=self.Msg.format(var=i.VarName))
        return res
