import pytest  # noqa: I900

from .base import TestBaseClass

VAR_ORDER = [
    'SUMMARY',
    'DESCRIPTION',
    'AUTHOR',
    'HOMEPAGE',
    'BUGTRACKER',
    'SECTION',
    'LICENSE',
    'LIC_FILES_CHKSUM',
    'DEPENDS',
    'PROVIDES',
    'PV',
    'SRC_URI',
    'SRCREV',
    'S',
    'inherit',
    'PACKAGECONFIG',
    'EXTRA_QMAKEVARS_POST',
    'EXTRA_OECONF',
    'PACKAGE_ARCH',
    'PACKAGES',
    'FILES_${PN}',
    'RDEPENDS_${PN}',
    'RRECOMMENDS_${PN}',
    'RSUGGESTS_${PN}',
    'RPROVIDES_${PN}',
    'RCONFLICTS_${PN}',
    'BBCLASSEXTEND',
]


class TestClassOelintVarOrder(TestBaseClass):

    def __fix(self, recipe, extraopts=None):
        """Run just the order rule and collect the exact recipe it would write."""
        from oelint_adv.core import group_files, group_run
        from oelint_adv.rule_base.rule_vars_order import VarsOrder

        args = self._create_args_fix({'recipe.bb': recipe}, extraopts)
        group, = group_files(args.files, args.mode)
        issues, fixed = group_run(group, quiet=True, fix=True, rules=[VarsOrder()],
                                  state=args.state, persistent=False)
        return issues, fixed.get(args.files[0])

    def test_fix_order(self):
        recipe = 'LICENSE = "MIT"\nSUMMARY = "First"\nDESCRIPTION = "Details"\nSUMMARY = "Last"\n'
        ordered = 'SUMMARY = "First"\nSUMMARY = "Last"\nDESCRIPTION = "Details"\nLICENSE = "MIT"\n'
        assert self.__fix(recipe) == ([], ordered)
        assert self.__fix(ordered) == ([], None)

    def test_fix_custom_order(self):
        mod = self._create_tempfile('order.json', '{"variables": {"order": ["LICENSE", "SUMMARY"]}}')
        recipe = 'SUMMARY = "Title"\nLICENSE = "MIT"\n'
        assert self.__fix(recipe, [f'--constantmods={mod}']) == ([], 'LICENSE = "MIT"\nSUMMARY = "Title"\n')

    def test_fix_empty_order(self):
        mod = self._create_tempfile('order.json', '{"variables": {"order": []}}')
        recipe = 'LICENSE = "MIT"\nSUMMARY = "Title"\n'
        assert self.__fix(recipe, [f'--constantmods={mod}']) == ([], None)

    def test_fix_reports_file_once(self):
        from oelint_parser.cls_stash import Stash

        from oelint_adv.rule_base.rule_vars_order import VarsOrder

        recipe = 'DESCRIPTION = "Details"\nSUMMARY = "Title"\n\nSRCREV = "123"\nSRC_URI = "file://foo"\n'
        args = self._create_args_fix({'recipe.bb': recipe})
        path, = args.files
        stash = Stash(quiet=True)
        stash.AddFile(path)
        stash.Finalize()
        rule = VarsOrder()
        rule.set_state(args.state)

        # Check the rule's result before group_run deduplicates filenames.
        assert rule.fix(path, stash) == [path]
        assert rule.fix(path, stash) == []

    @pytest.mark.parametrize('separator', [
        '\n',
        '# Keep this comment with the summary\n',
        'CUSTOM = "unlisted"\n',
        'inherit cmake\n',
        'AUTHOR := "${LICENSE}"\n',
        'AUTHOR += "other"\n',
        'AUTHOR:append = " other"\n',
        'AUTHOR = "one \\\n    two"\n',
        'AUTHOR = "${@d.getVar(\'LICENSE\')}"\n',
    ])
    def test_fix_keeps_boundaries(self, separator):
        issues, fixed = self.__fix('LICENSE = "MIT"\n' + separator + 'SUMMARY = "Title"\n')
        assert issues
        assert fixed is None

    def test_fix_preserves_leading_comment(self):
        issues, fixed = self.__fix('# License terms\nLICENSE = "MIT"\nSUMMARY = "Title"\n')
        assert issues
        assert fixed is None

    def test_fix_suppressed(self):
        recipe = 'LICENSE = "MIT"\nSUMMARY = "Title"\n'
        assert self.__fix(recipe, ['--suppress=oelint.var.order.SUMMARY']) == ([], None)

    def test_fix_inline_suppression(self):
        recipe = 'LICENSE = "MIT"\n# nooelint: oelint.var.order.SUMMARY\nSUMMARY = "Title"\n'
        assert self.__fix(recipe) == ([], None)

    def test_fix_separate_blocks(self):
        recipe = 'DESCRIPTION = "Details"\nSUMMARY = "Title"\n\nSRCREV = "123"\nSRC_URI = "file://foo"\n'
        ordered = 'SUMMARY = "Title"\nDESCRIPTION = "Details"\n\nSRC_URI = "file://foo"\nSRCREV = "123"\n'
        assert self.__fix(recipe) == ([], ordered)

    def test_fix_preserves_missing_newline(self):
        issues, fixed = self.__fix('LICENSE = "MIT"\nSUMMARY = "Title"')
        assert issues
        assert fixed is None

    def __generate_sample_code(self, first, second):
        return '''
            {first} = "foo"
            {second} = "foo"
            '''.format(first=first, second=second)

    @pytest.mark.parametrize('id_', ['oelint.var.order'])
    @pytest.mark.parametrize('occurrence', [1])
    @pytest.mark.parametrize('var', VAR_ORDER)
    def test_bad(self, id_, occurrence, var):
        try:
            id_ += '.{var}'.format(var=var)
            for item in VAR_ORDER[:VAR_ORDER.index(var)]:
                input_ = {
                    'oelint_adv_test.bb': self.__generate_sample_code(item, var),
                }
                self.check_for_id(self._create_args(input_), id_, occurrence)
        except Exception:  # noqa: S110
            pass

    @pytest.mark.parametrize('id_', ['oelint.var.order'])
    @pytest.mark.parametrize('occurrence', [0])
    @pytest.mark.parametrize('var', VAR_ORDER)
    def test_good(self, id_, occurrence, var):
        try:
            id_ += '.{var}'.format(var=var)
            for item in VAR_ORDER[VAR_ORDER.index(var):]:
                input_ = {
                    'oelint_adv_test.bb': self.__generate_sample_code(item, var),
                }
                self.check_for_id(self._create_args(input_), id_, occurrence)
        except Exception:  # noqa: S110
            pass

    @pytest.mark.parametrize('id_', ['oelint.var.order.SRCREV'])
    @pytest.mark.parametrize('occurrence', [0])
    @pytest.mark.parametrize('input_',
                             [
                                 {
                                     'oelint_adv_test.inc':
                                     '''
                                     SUMMARY = "..."
                                     DESCRIPTION = "...
                                     AUTHOR = "..."
                                     HOMEPAGE = "..."
                                     BUGTRACKER = "..."
                                     BBCLASSEXTEND += "nativesdk"
                                     ''',
                                     'oelint_adv_test.bb':
                                     '''
                                     require oelint_adv_test.inc
                                     SRCREV = "..."
                                     ''',
                                 },
                             ],
                             )
    def test_single_file_scope(self, id_, occurrence, input_):
        self.check_for_id(self._create_args(input_), id_, occurrence)
