import json

import pytest  # noqa: I900

from .base import TestBaseClass


class TestClassOelintVarsMultilineQuote(TestBaseClass):

    def __rule_file(self):
        return self._create_tempfile('rules.json', json.dumps({'oelint.vars.multilinequote': 'info'}))

    def __create_args_active(self, input_):
        return self._create_args(input_, ['--rulefile=' + self.__rule_file()])

    def __create_args_fix_active(self, input_):
        return self._create_args_fix(input_, ['--rulefile=' + self.__rule_file()])

    @pytest.mark.parametrize('id_', ['oelint.vars.multilinequote'])
    @pytest.mark.parametrize('occurrence', [0])
    @pytest.mark.parametrize('input_',
                             [
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "a \\
                                          b \\
                                     "
                                     ''',
                                 },
                             ],
                             )
    def test_inactive_by_default(self, input_, id_, occurrence):
        self.check_for_id(self._create_args(input_), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilinequote'])
    @pytest.mark.parametrize('occurrence', [1])
    @pytest.mark.parametrize('input_',
                             [
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "a \\
                                         b \\
                                     "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "\\
                                         a \\
                                         b \\
                                         c"
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "\\
                                         a \\
                                         b"
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A:append = "\\
                                         a \\
                                         b \\
                                         c"
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A += "\\
                                         a \\
                                         b"
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = '\\
                                         a \\
                                         b \\
                                         c'
                                     ''',
                                 },
                             ],
                             )
    def test_bad(self, input_, id_, occurrence):
        self.check_for_id(self.__create_args_active(input_), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilinequote'])
    @pytest.mark.parametrize('occurrence', [2])
    @pytest.mark.parametrize('input_',
                             [
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "a \\
                                          b"
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "a \\
                                          b \\
                                          c"
                                     ''',
                                 },
                             ],
                             )
    def test_bad_two(self, input_, id_, occurrence):
        self.check_for_id(self.__create_args_active(input_), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilinequote'])
    @pytest.mark.parametrize('input_',
                             [
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "a \\
                                          b \\
                                     "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "\\
                                         a \\
                                         b \\
                                         "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "\\
                                         a \\
                                         b"
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A:append = "\\
                                         a \\
                                         b \\
                                      "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "a \\
                                          b"
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = '\\
                                         a \\
                                         b \\
                                         '
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "\\
                                         some \\"quoted\\" value \\
                                         "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = \\
                                         "a \\
                                         b"
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = a \\
                                         b
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "a \\
                                         b
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = '\\
                                         a \\
                                         b"
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     B = "single"
                                     A = "a \\
                                       b \\
                                       "
                                     ''',
                                 },
                             ],
                             )
    def test_fix(self, input_, id_):
        self.fix_and_check(self.__create_args_fix_active(input_), id_)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilinequote', 'oelint.vars.multilineident'])
    @pytest.mark.parametrize('input_',
                             [
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "a \\
                                          b \\
                                                c \\
                                          "
                                     B = "\\
                                         a \\
                                         b"
                                     ''',
                                 },
                             ],
                             )
    def test_fix_combined(self, input_, id_):
        _rule_file = self._create_tempfile('rules.json', json.dumps({
            'oelint.vars.multilinequote': 'info',
            'oelint.vars.multilineident': 'info',
        }))
        self.fix_and_check(self._create_args_fix(input_, ['--rulefile=' + _rule_file]), id_)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilinequote'])
    @pytest.mark.parametrize('occurrence', [0])
    @pytest.mark.parametrize('input_',
                             [
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "\\
                                         a \\
                                         b \\
                                     "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A:append = "\\
                                         a \\
                                         b \\
                                     "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A += "\\
                                         a \\
                                         b \\
                                     "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = '\\
                                         a \\
                                         b \\
                                     '
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "\\
                                     "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "\\
                                         a \\
                                         "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "\\
                                         some \\"quoted\\" value \\
                                     "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "a b"
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     CONVERSION_CMD:simg = "\\
                                         export LD_LIBRARY_PATH="${STAGING_LIBDIR_NATIVE}:$LD_LIBRARY_PATH" ; \\
                                         ln -sf \\
                                             "${IMAGE_NAME}.${type}.simg" \\
                                             "${IMGDEPLOYDIR}/${IMAGE_LINK_NAME}.${type}.simg" ; \\
                                     "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     # nooelint: oelint.vars.multilinequote
                                     A = "a \\
                                          b"
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = \\
                                         "a \\
                                         b"
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = a \\
                                         b
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "a \\
                                         b
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = '\\
                                         a \\
                                         b"
                                     ''',
                                 },
                             ],
                             )
    def test_good(self, input_, id_, occurrence):
        self.check_for_id(self.__create_args_active(input_), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilinequote'])
    @pytest.mark.parametrize('occurrence', [1])
    @pytest.mark.parametrize('input_',
                             [
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A[flag] = "\\
                                         a \\
                                         b \\
                                         c"
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A[flag] = "a \\
                                         b \\
                                     "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A += "\\
                                         ${@bb.utils.contains('X', 'y', 'b', '', d)} \\
                                         c \\
                                         d"
                                     ''',
                                 },
                             ],
                             )
    def test_bad_flags_and_inline_python(self, input_, id_, occurrence):
        self.check_for_id(self.__create_args_active(input_), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilinequote'])
    @pytest.mark.parametrize('input_,expected',
                             [
                                 (
                                     'A = "a \\\n          b \\\n            c"\n',
                                     'A = "\\\n    a \\\n    b \\\n      c \\\n"\n',
                                 ),
                                 (
                                     'A = "a \\\n    b \\\n \\\n    c"\n',
                                     'A = "\\\n    a \\\n    b \\\n \\\n    c \\\n"\n',
                                 ),
                                 (
                                     'A[flag] = "\\\n        a \\\n        b"\n',
                                     'A[flag] = "\\\n    a \\\n    b \\\n"\n',
                                 ),
                                 (
                                     'A += "\\\n        a \\\n        ${@bb.utils.contains(\'X\', \'y\', \'b\', \'\', d)} \\\n'
                                     '        c"\n',
                                     'A += "\\\n    a \\\n    ${@bb.utils.contains(\'X\', \'y\', \'b\', \'\', d)} \\\n'
                                     '    c \\\n"\n',
                                 ),
                                 (
                                     'A = "\\\n    a \\\n"\nB = "b \\\n"\n',
                                     'A = "\\\n    a \\\n"\nB = "\\\n    b \\\n"\n',
                                 ),
                             ],
                             )
    def test_fix_content(self, input_, expected, id_):
        from oelint_adv.__main__ import run
        # only run this rule, others fix indentation as well
        _extra_opts = [
            '--rulefile={rf}'.format(rf=self._create_tempfile('rulefile', '{"oelint.vars.multilinequote": "info"}'))]
        args = self._create_args_fix({'oelint_adv_test.bb': input_}, _extra_opts)
        run(args)
        with open(args.files[0]) as i:
            assert i.read() == expected
        args.fix = False
        self.check_for_id(args, id_, 0)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilinequote', 'oelint.vars.multilineident'])
    @pytest.mark.parametrize('input_,expected',
                             [
                                 (
                                     'SRC_URI = "A \\\n    B"\n',
                                     'SRC_URI = "\\\n           A \\\n           B \\\n"\n',
                                 ),
                                 (
                                     'EXTRA_OECMAKE = "\\\n    -DA=ON \\\n    -DB=OFF"\n',
                                     'EXTRA_OECMAKE = "\\\n                 -DA=ON \\\n                 -DB=OFF \\\n"\n',
                                 ),
                             ],
                             )
    def test_fix_style_quote(self, input_, expected, id_):
        from oelint_adv.__main__ import run
        _extra_opts = [
            '--constantmods=+{m}'.format(m=self._create_tempfile('constmod', '{"oelint-multilineident": {"style": ["quote"]}}')),
            '--rulefile={rf}'.format(rf=self._create_tempfile('rulefile', json.dumps({
                'oelint.vars.multilinequote': 'info',
                'oelint.vars.multilineident': 'info',
            })))]
        args = self._create_args_fix({'oelint_adv_test.bb': input_}, _extra_opts)
        run(args)
        with open(args.files[0]) as i:
            assert i.read() == expected
        args.fix = False
        self.check_for_id(args, id_, 0)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilinequote', 'oelint.vars.multilineident'])
    @pytest.mark.parametrize('style', ['auto', 'indent'])
    @pytest.mark.parametrize('input_,expected',
                             [
                                 (
                                     'SRC_URI = "A \\\n    B"\n',
                                     'SRC_URI = "\\\n    A \\\n    B \\\n"\n',
                                 ),
                                 (
                                     'SRC_URI = "A \\\n           B"\n',
                                     'SRC_URI = "\\\n    A \\\n    B \\\n"\n',
                                 ),
                                 (
                                     'A[doc] = "a \\\n          b \\\n          "\n',
                                     'A[doc] = "\\\n    a \\\n    b \\\n"\n',
                                 ),
                             ],
                             )
    def test_fix_style_indent(self, input_, expected, style, id_):
        from oelint_adv.__main__ import run
        _extra_opts = [
            '--constantmods=+{m}'.format(m=self._create_tempfile('constmod', '{"oelint-multilineident": {"style": ["%s"]}}' % style)),
            '--rulefile={rf}'.format(rf=self._create_tempfile('rulefile', json.dumps({
                'oelint.vars.multilinequote': 'info',
                'oelint.vars.multilineident': 'info',
            })))]
        args = self._create_args_fix({'oelint_adv_test.bb': input_}, _extra_opts)
        run(args)
        with open(args.files[0]) as i:
            assert i.read() == expected
        # a second run of the fix doesn't change anything
        run(args)
        with open(args.files[0]) as i:
            assert i.read() == expected
        args.fix = False
        self.check_for_id(args, id_, 0)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilinequote', 'oelint.vars.multilineident'])
    @pytest.mark.parametrize('style,expected',
                             [
                                 (
                                     'auto',
                                     'DESCRIPTION = "\\\n'
                                     '    The example library allows applications to query the values via a really \\\n'
                                     '    simple and fast API. \\\n'
                                     '"\n',
                                 ),
                                 (
                                     'quote',
                                     'DESCRIPTION = "\\\n'
                                     '               The example library allows applications to query the values via \\\n'
                                     '               a really simple and fast API. \\\n'
                                     '"\n',
                                 ),
                             ],
                             )
    def test_fix_wrap(self, id_, style, expected):
        from oelint_adv.__main__ import run
        # the value moved out of the line of the opening quote is re-arranged in the same run
        _input = ('DESCRIPTION = "The example library allows applications to query the values via a really simple \\\n'
                  '               and fast API."\n')
        _extra_opts = [
            '--constantmods=+{m}'.format(m=self._create_tempfile('constmod', json.dumps({
                'oelint-multilineident': {'style': [style], 'max-width': [80]},
            }))),
            '--rulefile={rf}'.format(rf=self._create_tempfile('rulefile', json.dumps({
                'oelint.vars.multilinequote': 'info',
                'oelint.vars.multilineident': 'info',
            })))]
        args = self._create_args_fix({'oelint_adv_test.bb': _input}, _extra_opts)
        run(args)
        with open(args.files[0]) as i:
            assert i.read() == expected
        args.fix = False
        self.check_for_id(args, id_, 0)

    def test_fix_wrap_ignore_vars(self):
        from oelint_adv.__main__ import run
        _input = ('DESCRIPTION = "The example library allows applications to query the values via a really simple \\\n'
                  '               and fast API."\n')
        _extra_opts = [
            '--constantmods=+{m}'.format(m=self._create_tempfile('constmod', json.dumps({
                'oelint-multilineident': {'max-width': [80], 'ignore-vars': ['DESCRIPTION']},
            }))),
            '--rulefile={rf}'.format(rf=self._create_tempfile('rulefile', json.dumps({
                'oelint.vars.multilinequote': 'info',
                'oelint.vars.multilineident': 'info',
            })))]
        args = self._create_args_fix({'oelint_adv_test.bb': _input}, _extra_opts)
        run(args)
        with open(args.files[0]) as i:
            assert i.read() == ('DESCRIPTION = "\\\n'
                                '    The example library allows applications to query the values via a really simple \\\n'
                                '    and fast API. \\\n'
                                '"\n')

    @pytest.mark.parametrize('id_', ['oelint.vars.multilinequote'])
    @pytest.mark.parametrize('input_',
                             [
                                 'SRC_URI = "\\\n    a \\\n    b \\ \n"\n',
                                 'SRC_URI = "a \\\n           b \\ \n           "\n',
                                 'SRC_URI = "a \\ \n           b"\n',
                             ],
                             )
    def test_continuation_with_blank(self, id_, input_):
        from oelint_adv.__main__ import run
        # BitBake strips the line before looking for the continuation, so '\ ' at the
        # end of a line is a continuation as well, the line after it isn't known to the rule
        _extra_opts = [
            '--rulefile={rf}'.format(rf=self._create_tempfile('rulefile', '{"oelint.vars.multilinequote": "info"}'))]
        args = self._create_args_fix({'oelint_adv_test.bb': input_}, _extra_opts)
        run(args)
        with open(args.files[0]) as i:
            assert i.read() == input_
        args.fix = False
        self.check_for_id(args, id_, 0)
