from typing import List, Set

from oelint_parser.cls_item import Variable
from oelint_parser.cls_stash import Stash
from oelint_parser.constants import CONSTANTS
from oelint_parser.rpl_regex import RegexRpl

from oelint_adv.cls_rule import Rule, Classification


class VarPnBpnUsage(Rule):
    def __init__(self) -> None:
        super().__init__(id='oelint.vars.specific',
                         severity='error',
                         message="'{a}' is set specific to ['{b}'], but isn't known from PACKAGES, MACHINE, DISTRO or resources",
                         run_on=[Classification.RECIPE, Classification.BBCLASS])

    @staticmethod
    def __get_names(path: str) -> Set[str]:
        """Get a list of names from the constants

        Args:
            path (str): path of the constant

        Returns:
            Set[str]: the names, empty if the constant isn't a list
        """
        values = CONSTANTS.GetByPath(path)
        return set(values) if isinstance(values, list) else set()

    def check(self, _file: str, stash: Stash) -> List[Rule.Finding]:
        res = []
        items: List[Variable] = stash.GetItemsFor(
            filename=_file, classifier=Variable.CLASSIFIER)
        _comp = ''.join(x.VarValueStripped for x in stash.Reduce(items, classifier=Variable.CLASSIFIER, attribute=Variable.ATTR_VAR,
                                                                 attributeValue='COMPATIBLE_MACHINE'))
        _packages = stash.GetValidPackageNames(_file)
        _named_res = sorted(stash.GetValidNamedResources(
            _file), key=len, reverse=True)
        _machines = CONSTANTS.MachinesKnown
        _distros = CONSTANTS.DistrosKnown
        _builtin_classes = ['class-native', 'class-target',
                            'class-nativesdk', 'class-cross']
        _operations = ['append', 'prepend', 'remove']
        _fstypes = self.__get_names('oelint-vars-specific/image-fstypes')
        _fstype_vars = self.__get_names('oelint-vars-specific/image-fstype-variables')
        _pkg_suffixes = self.__get_names('oelint-vars-specific/package-suffixes')
        _ignore_vars = self.__get_names('oelint-vars-specific/ignore-vars')
        for i in items:
            if i.VarName in _ignore_vars:
                continue
            subs = [(x, stash.ExpandTerm(_file, x)) for x in i.SubItems]
            if i.VarName.startswith('SRCREV_') and not i.VarName.startswith('SRCREV_FORMAT'):
                _split = '_'.join(i.VarName.split('_')[1:])
                subs = [(_split, stash.ExpandTerm(_file, _split))] + subs
            for subitem in subs:
                sub, expanded = subitem
                if sub in _named_res:
                    continue  # pragma: nocover_3.9 - coverage looks buggy on 3.9
                if (expanded in _builtin_classes) or (sub in _builtin_classes):
                    continue  # pragma: nocover_3.9 - coverage looks buggy on 3.9
                if (expanded in _packages) or (sub in _packages) or stash.IsDynamicPackage(_file, sub):
                    continue  # pragma: nocover_3.9 - coverage looks buggy on 3.9
                if (expanded in _operations) or (sub in _operations):
                    continue  # pragma: nocover_3.9 - coverage looks buggy on 3.9
                if (expanded in _distros) or (sub in _distros):
                    continue  # pragma: nocover_3.9 - coverage looks buggy on 3.9
                if (expanded in _machines) or (sub in _machines):
                    continue  # pragma: nocover_3.9 - coverage looks buggy on 3.9
                if _comp and (RegexRpl.match(_comp, expanded) or RegexRpl.match(_comp, sub)):
                    continue  # pragma: nocover_3.9 - coverage looks buggy on 3.9
                if i.VarName in _fstype_vars and sub in _fstypes:
                    continue
                if sub.startswith(('${PN}-', '${BPN}-')) and sub.split('-', 1)[1] in _pkg_suffixes:
                    continue
                if expanded.startswith('task-'):
                    continue
                if expanded.startswith('pn-'):
                    continue
                res += self.finding(i.Origin, i.InFileLine,
                                    override_msg=self.Msg.format(a=i.VarName, b=sub))
        return res
