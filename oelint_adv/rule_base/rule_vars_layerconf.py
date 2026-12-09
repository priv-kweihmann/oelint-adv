import fnmatch
from typing import List

from oelint_parser.cls_item import Variable
from oelint_parser.cls_stash import Stash
from oelint_parser.rpl_regex import RegexRpl

from oelint_adv.cls_rule import Rule, Classification


class VarsLayerConf(Rule):
    def __init__(self) -> None:
        super().__init__(id='oelint.vars.layerconf',
                         severity='warning',
                         run_on=[Classification.LAYERCONF],
                         message='{var} should not be set as part of a layer configuration')

    def check_release_range(self, release_range: List[str]) -> bool:
        if 'garburn' in release_range:
            self.good = [
                r'LAYERDEPENDS',
                r'LAYERDEPENDS_.*',
                r'LAYERNAME',
                r'LAYERRECOMMENDS',
                r'LAYERRECOMMENDS_.*',
                r'LAYERSERIES_COMPAT',
                r'LAYERSERIES_COMPAT_.*',
                r'LAYERVERSION',
                r'LAYERVERSION_.*',
                r'OE_FRAGMENTS_BUILTIN',
            ]
        else:
            self.good = [
                r'BBFILES',
                r'BBFILES_DYNAMIC',
                r'BBFILE_COLLECTIONS',
                r'BBFILE_PATTERN_.*',
                r'BBFILE_PRIORITY_.*',
                r'BBPATH',
                r'HOSTTOOLS_NONFATAL',
                r'LAYERDEPENDS_.*',
                r'LAYERRECOMMENDS_.*',
                r'LAYERSERIES_COMPAT_.*',
                r'LAYERVERSION_.*',
                r'LICENSE_PATH',
            ]
        return super().check_release_range(release_range)

    def check(self, _file: str, stash: Stash) -> List[Rule.Finding]:
        res = []
        items: List[Variable] = stash.GetItemsFor(filename=_file, classifier=Variable.CLASSIFIER,
                                                  attribute=Variable.ATTR_VAR)

        for i in items:
            if not fnmatch.fnmatch(i.Origin, '*/layer.conf'):
                continue
            if not any(RegexRpl.match(x, i.VarNameCompleteNoModifiers) for x in self.good):
                res += self.finding(_file, i.InFileLine,
                                    self.Msg.format(var=i.VarName))
        return res
