import pytest  # noqa: I900

from .base import TestBaseClass


class TestClassOelintVarsMultilineIdent(TestBaseClass):

    def __width(self, width):
        _mod = self._create_tempfile('constmod', '{"oelint-multilineident": {"max-width": [%d]}}' % width)
        return ['--constantmods=+' + _mod]

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('occurrence', [1])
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
                                     A = "a \\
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
                                     A = "\\
                                         a \\
                                       b"
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A[doc] = "\\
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
                                             b \\
                                     "
                                     ''',
                                 },
                             ],
                             )
    def test_bad(self, input_, id_, occurrence):
        self.check_for_id(self._create_args(input_), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('occurrence', [4])
    @pytest.mark.parametrize('input_',
                             [
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     FOO:append = " \\
                                         ${@bb.utils.contains("A", \\
                                             "B", \\
                                             "C", \\
                                             "D", \\
                                             d)} \\
                                     "
                                     ''',
                                 },
                             ],
                             )
    def test_bad_four(self, input_, id_, occurrence):
        self.check_for_id(self._create_args(input_), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('occurrence', [2])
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
                                     A = "\\
                                       a \\
                                      b \\
                                     "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     CONVERSION_CMD:simg = "\\
                                         export LD_LIBRARY_PATH="${STAGING_LIBDIR_NATIVE}:$LD_LIBRARY_PATH" ; \\
                                         ext2simg "${IMGDEPLOYDIR}/${IMAGE_NAME}.${type}" ; \\
                                         ln -sf \\
                                             "${IMAGE_NAME}.${type}.simg" \\
                                             "${IMGDEPLOYDIR}/${IMAGE_LINK_NAME}.${type}.simg" ; \\
                                     "
                                     ''',
                                 },
                             ],
                             )
    def test_bad_two(self, input_, id_, occurrence):
        self.check_for_id(self._create_args(input_), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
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
                                     A = "a \\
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
                                     A = "\\
                                         a \\
                                       b"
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
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A[doc] = "\\
                                       a \\
                                     "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     FOO:append = " \\
                                         ${@bb.utils.contains("A", \\
                                             "B", \\
                                             "C", \\
                                             "D", \\
                                             d)} \\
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
                             ],
                             )
    def test_fix(self, input_, id_):
        self.fix_and_check(self._create_args_fix(input_), id_)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('occurrence', [0])
    @pytest.mark.parametrize('input_',
                             [
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "\\
                                         a \\
                                         b \\
                                         e \\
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
                                     A = "\\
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
                                     A = "a \\
                                          b \\
                                     "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     # nooelint: oelint.vars.multilineident
                                     A = "\\
                                        b \\
                                              c \\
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
                                     DESCRIPTION = "\\
                                         a light subset of \\"Moose\\" \\
                                         optimised.\\
                                     "
                                     ''',
                                 },
                             ],
                             )
    def test_good(self, input_, id_, occurrence):
        self.check_for_id(self._create_args(input_), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('occurrence', [1])
    @pytest.mark.parametrize('input_',
                             [
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     SOME_VAR = "\\
                                                 A \\
                                         B \\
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
                                     A = "a \\
                                       b \\
                                          c \\
                                     "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A:append = "a \\
                                              b \\
                                                 c \\
                                     "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A += "a \\
                                        b \\
                                           c \\
                                     "
                                     ''',
                                 },
                             ],
                             )
    def test_bad_quote_aligned(self, input_, id_, occurrence):
        self.check_for_id(self._create_args(input_), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('occurrence', [2])
    @pytest.mark.parametrize('input_',
                             [
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "\\
                                          a \\
                                         b \\
                                         c \\
                                     "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "a \\
                                     b \\
                                     c \\
                                     "
                                     ''',
                                 },
                             ],
                             )
    def test_bad_quote_aligned_two(self, input_, id_, occurrence):
        self.check_for_id(self._create_args(input_), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('occurrence', [0])
    @pytest.mark.parametrize('input_',
                             [
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     SOME_VAR = "\\
                                         A \\
                                     "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     SOME_VAR = "\\
                                                 A \\
                                     "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     FOO = "this line is \\
                                            long \\
                                     "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A:append = "a \\
                                                 b \\
                                                 c \\
                                     "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A += "a \\
                                           b \\
                                           c \\
                                     "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A[doc] = "\\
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
                                     A = "a \\
                                          some \\"quoted\\" value \\
                                     "
                                     ''',
                                 },
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     DESCRIPTION = "a light subset of \\"Moose\\" \\
                                                    optimised."
                                     ''',
                                 },
                             ],
                             )
    def test_good_quote_aligned(self, input_, id_, occurrence):
        self.check_for_id(self._create_args(input_), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('style', ['auto', 'indent', 'quote'])
    @pytest.mark.parametrize('input_,occurrence',
                             [
                                 ('FOO = "this line is \\\n       long \\\n       "\n', 1),
                                 ('FOO = "this line is \\\n       long \\\n"\n', 0),
                                 ('A[doc] = "a \\\n          b \\\n    "\n', 1),
                                 ('A[doc] = "a \\\n          b \\\n"\n', 0),
                                 ('A = "a \\\n     b \\\n "\n', 1),
                             ],
                             )
    def test_closing_quote(self, id_, style, input_, occurrence):
        _mod = self._create_tempfile('constmod', '{"oelint-multilineident": {"style": ["%s"]}}' % style)
        _args = self._create_args({'oelint_adv_test.bb': input_}, ['--constantmods=+' + _mod])
        self.check_for_id(_args, id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('style', ['auto', 'indent', 'quote'])
    @pytest.mark.parametrize('input_,expected',
                             [
                                 (
                                     'FOO = "this line is \\\n       long \\\n       "\n',
                                     'FOO = "this line is \\\n       long \\\n"\n',
                                 ),
                                 (
                                     'A[doc] = "a \\\n          b \\\n    "\n',
                                     'A[doc] = "a \\\n          b \\\n"\n',
                                 ),
                             ],
                             )
    def test_fix_closing_quote(self, id_, style, input_, expected):
        from oelint_adv.__main__ import run
        _mod = self._create_tempfile('constmod', '{"oelint-multilineident": {"style": ["%s"]}}' % style)
        _extra_opts = [
            '--constantmods=+' + _mod,
            '--rulefile={rf}'.format(rf=self._create_tempfile('rulefile', '{"oelint.vars.multilineident": "info"}'))]
        args = self._create_args_fix({'oelint_adv_test.bb': input_}, _extra_opts)
        run(args)
        with open(args.files[0]) as i:
            assert i.read() == expected
        args.fix = False
        self.check_for_id(args, id_, 0)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('input_,expected',
                             [
                                 (
                                     'SOME_VAR = "\\\n            a \\\n          b \\\n"\n',
                                     'SOME_VAR = "\\\n            a \\\n            b \\\n"\n',
                                 ),
                                 (
                                     'SOME_VAR = "\\\n      a \\\n    b \\\n"\n',
                                     'SOME_VAR = "\\\n    a \\\n    b \\\n"\n',
                                 ),
                                 (
                                     'SOME_VAR = "\\\n          a \\\n          b \\\n"\n',
                                     'SOME_VAR = "\\\n            a \\\n            b \\\n"\n',
                                 ),
                                 (
                                     'A = "a \\\n  b \\\n        c \\\n"\n',
                                     'A = "a \\\n     b \\\n     c \\\n"\n',
                                 ),
                             ],
                             )
    def test_fix_keeps_style(self, input_, expected, id_):
        from oelint_adv.__main__ import run
        _extra_opts = [
            '--rulefile={rf}'.format(rf=self._create_tempfile('rulefile', '{"oelint.vars.multilineident": "info"}'))]
        args = self._create_args_fix({'oelint_adv_test.bb': input_}, _extra_opts)
        run(args)
        with open(args.files[0]) as i:
            assert i.read() == expected
        args.fix = False
        self.check_for_id(args, id_, 0)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('occurrence', [0])
    @pytest.mark.parametrize('prefix', ['', '+'])
    @pytest.mark.parametrize('input_',
                             [
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "\\
                                       a \\
                                       b \\
                                       c \\
                                     "
                                     ''',
                                 },
                             ],
                             )
    def test_good_custom_indent(self, input_, id_, occurrence, prefix):
        __cnt = '''
        {
            "oelint-multilineident": {
                "indent": [2]
            }
        }
        '''
        _extra_opts = [
            '--constantmods={prefix}{mod}'.format(prefix=prefix, mod=self._create_tempfile('constmod', __cnt))]
        _args = self._create_args(input_, extraopts=_extra_opts)

        self.check_for_id(_args, id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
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
                             ],
                             )
    def test_good_remove_indent_uses_default(self, input_, id_, occurrence):
        __cnt = '''
        {
            "oelint-multilineident": {
                "indent": [4]
            }
        }
        '''
        _extra_opts = [
            '--constantmods=-{mod}'.format(mod=self._create_tempfile('constmod', __cnt))]
        _args = self._create_args(input_, extraopts=_extra_opts)

        self.check_for_id(_args, id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('occurrence', [0])
    @pytest.mark.parametrize('indent', ['0', '-2', '"four"', 'true', '[0]', '[-2]', '["four"]', '[true]', '[]'])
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
                             ],
                             )
    def test_good_invalid_indent_uses_default(self, input_, id_, occurrence, indent):
        __cnt = '''
        {
            "oelint-multilineident": {
                "indent": %s
            }
        }
        ''' % indent
        _extra_opts = [
            '--constantmods={mod}'.format(mod=self._create_tempfile('constmod', __cnt))]
        _args = self._create_args(input_, extraopts=_extra_opts)

        self.check_for_id(_args, id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('occurrence,input_',
                             [
                                 (
                                     0,
                                     {
                                         'oelint_adv_test.bb':
                                         '''
                                         A = "\\
                                           a \\
                                              b \\
                                         "
                                         ''',
                                     },
                                 ),
                                 (
                                     0,
                                     {
                                         'oelint_adv_test.bb':
                                         '''
                                         A:append = "\\
                                           a \\
                                         "
                                         A[flag] = "\\
                                           a \\
                                         "
                                         ''',
                                     },
                                 ),
                                 (
                                     1,
                                     {
                                         'oelint_adv_test.bb':
                                         '''
                                         A = "\\
                                           a \\
                                         "
                                         B = "\\
                                           b \\
                                         "
                                         ''',
                                     },
                                 ),
                                 (
                                     1,
                                     {
                                         'oelint_adv_test.bb':
                                         '''
                                         ABC = "\\
                                           a \\
                                         "
                                         ''',
                                     },
                                 ),
                             ],
                             )
    def test_ignore_vars(self, input_, id_, occurrence):
        __cnt = '''
        {
            "oelint-multilineident": {
                "ignore-vars": ["A"]
            }
        }
        '''
        _extra_opts = [
            '--constantmods=+{mod}'.format(mod=self._create_tempfile('constmod', __cnt))]
        self.check_for_id(self._create_args(input_, extraopts=_extra_opts), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('invalid', ['"A"', '1', 'true', '{}'])
    @pytest.mark.parametrize('input_',
                             [
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "\\
                                       a \\
                                     "
                                     ''',
                                 },
                             ],
                             )
    def test_bad_invalid_ignore_vars(self, input_, id_, invalid):
        __cnt = '''
        {
            "oelint-multilineident": {
                "ignore-vars": %s
            }
        }
        ''' % invalid
        _extra_opts = [
            '--constantmods={mod}'.format(mod=self._create_tempfile('constmod', __cnt))]
        self.check_for_id(self._create_args(input_, extraopts=_extra_opts), id_, 1)

    def test_fix_ignore_vars(self):
        from oelint_adv.__main__ import run
        _input = 'A = "\\\n  a \\\n     b \\\n"\nB = "\\\n  b \\\n"\n'
        __cnt = '''
        {
            "oelint-multilineident": {
                "ignore-vars": ["A"]
            }
        }
        '''
        _extra_opts = [
            '--constantmods=+{mod}'.format(mod=self._create_tempfile('constmod', __cnt))]
        args = self._create_args_fix({'oelint_adv_test.bb': _input}, _extra_opts)
        run(args)
        with open(args.files[0]) as i:
            assert i.read() == 'A = "\\\n  a \\\n     b \\\n"\nB = "\\\n    b \\\n"\n'
        args.fix = False
        self.check_for_id(args, 'oelint.vars.multilineident', 0)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('occurrence,input_',
                             [
                                 (
                                     2,
                                     {
                                         'oelint_adv_test.bb':
                                         '''
                                         DESCRIPTION = "\\
                                             The example library allows applications to query the values via a really simple \\
                                             and really fast API. This is re-entrant safe with no threading at all, ever. \\
                                         "
                                         ''',
                                     },
                                 ),
                                 (
                                     1,
                                     {
                                         'oelint_adv_test.bb':
                                         '''
                                         DESCRIPTION:${PN} = "\\
                                             The example library allows applications to query the values via a really simple \\
                                             and fast API. \\
                                         "
                                         ''',
                                     },
                                 ),
                                 (
                                     0,
                                     {
                                         'oelint_adv_test.bb':
                                         '''
                                         SUMMARY = "\\
                                             The example library allows applications to query the values via a really simple \\
                                             and fast API. \\
                                         "
                                         ''',
                                     },
                                 ),
                                 (
                                     0,
                                     {
                                         'oelint_adv_test.bb':
                                         '''
                                         DESCRIPTION = "\\
                                             The example library allows applications to query the values \\
                                             via a simple and really fast API. \\
                                         "
                                         ''',
                                     },
                                 ),
                                 (
                                     0,
                                     {
                                         'oelint_adv_test.bb':
                                         '''
                                         A = "\\
                                             The example library allows applications to query the values via a really simple \\
                                             and really fast API. This is re-entrant safe with no threading at all, ever. \\
                                         "
                                         ''',
                                     },
                                 ),
                                 (
                                     0,
                                     {
                                         'oelint_adv_test.bb':
                                         '''
                                         DESCRIPTION = "\\
                                             https://example.com/some/very/long/path/that/can/not/be/split/anywhere/at/all/ever \\
                                         "
                                         ''',
                                     },
                                 ),
                                 (
                                     0,
                                     {
                                         'oelint_adv_test.bb':
                                         '''
                                         DESCRIPTION = "\\
                                             The example library allows applications to query the values via a really simple \\
                                             and fast API."
                                         ''',
                                     },
                                 ),
                                 (
                                     0,
                                     {
                                         'oelint_adv_test.bb':
                                         '''
                                         DESCRIPTION = "The example library allows applications to query the values via a simple API"
                                         ''',
                                     },
                                 ),
                                 (
                                     0,
                                     {
                                         'oelint_adv_test.bb':
                                         '''
                                         DESCRIPTION = "\\
                                             ${@bb.utils.contains("A", "B", "The example library allows applications to query", "D", d)} \\
                                         "
                                         ''',
                                     },
                                 ),
                             ],
                             )
    def test_max_width(self, input_, id_, occurrence):
        self.check_for_id(self._create_args(input_, self.__width(80)), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('input_',
                             [
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     DESCRIPTION = "\\
                                         The example library allows applications to query the values via a really simple \\
                                           and really fast API. This is re-entrant safe with no threading at all, ever. \\
                                         Users can set the variable A to fake the values. \\
                                     "
                                     SUMMARY = "\\
                                         The example library allows applications to query the values via a simple API \\
                                     "
                                     ''',
                                 },
                             ],
                             )
    def test_fix_max_width(self, input_, id_):
        self.fix_and_check(self._create_args_fix(input_, self.__width(80)), id_)

    def test_fix_max_width_content(self):
        from oelint_adv.__main__ import run
        _input = ('DESCRIPTION = "\\\n'
                  '    The example library allows applications to query the values via a really simple \\\n'
                  '      and really fast API. This is re-entrant safe with no threading at all, ever. \\\n'
                  '    https://example.com/some/very/long/path/that/can/not/be/split/anywhere/at/all/ever \\\n'
                  '"\n'
                  'A = "\\\n'
                  '    The example library allows applications to query the values via a simple API \\\n'
                  '"\n')
        _expected = ('DESCRIPTION = "\\\n'
                     '    The example library allows applications to query the values via a really \\\n'
                     '    simple and really fast API. This is re-entrant safe with no threading at \\\n'
                     '    all, ever. \\\n'
                     '    https://example.com/some/very/long/path/that/can/not/be/split/anywhere/at/all/ever \\\n'
                     '"\n'
                     'A = "\\\n'
                     '    The example library allows applications to query the values via a simple API \\\n'
                     '"\n')
        args = self._create_args_fix({'oelint_adv_test.bb': _input}, self.__width(80))
        run(args)
        with open(args.files[0]) as i:
            assert i.read() == _expected

    def test_fix_max_width_quote_aligned(self):
        from oelint_adv.__main__ import run
        _input = ('DESCRIPTION = "\\\n'
                  '               The example library allows applications to query the values via a really \\\n'
                  '               simple and really fast API. \\\n'
                  '"\n')
        _expected = ('DESCRIPTION = "\\\n'
                     '               The example library allows applications to query the values via \\\n'
                     '               a really simple and really fast API. \\\n'
                     '"\n')
        args = self._create_args_fix({'oelint_adv_test.bb': _input}, self.__width(80))
        run(args)
        with open(args.files[0]) as i:
            assert i.read() == _expected
        args.fix = False
        self.check_for_id(args, 'oelint.vars.multilineident', 0)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('occurrence,input_',
                             [
                                 (
                                     0,
                                     {
                                         'oelint_adv_test.bb':
                                         '''
                                         DESCRIPTION = "\\
                                             The example library allows applications to query the values via a really simple and fast API. \\
                                         "
                                         ''',
                                     },
                                 ),
                                 (
                                     1,
                                     {
                                         'oelint_adv_test.bb':
                                         '''
                                         DESCRIPTION = "\\
                                             The example library allows applications to query the values via a really simple and really fast API, without threads or locks of any kind. \\
                                         "
                                         ''',
                                     },
                                 ),
                             ],
                             )
    def test_max_width_default(self, input_, id_, occurrence):
        self.check_for_id(self._create_args(input_), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('prefix', ['', '+'])
    @pytest.mark.parametrize('input_',
                             [
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     A = "\\
                                         The example library allows applications to query the values via a simple \\
                                         and fast API. \\
                                     "
                                     ''',
                                 },
                             ],
                             )
    def test_wrap_vars(self, input_, id_, prefix):
        __cnt = '''
        {
            "oelint-multilineident": {
                "wrap-vars": ["A"],
                "max-width": [60]
            }
        }
        '''
        _extra_opts = [
            '--constantmods={prefix}{mod}'.format(prefix=prefix, mod=self._create_tempfile('constmod', __cnt))]
        self.check_for_id(self._create_args(input_, extraopts=_extra_opts), id_, 1)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('wrap_vars,width,occurrence',
                             [
                                 ('[]', '[80]', 0),
                                 ('"DESCRIPTION"', '[80]', 1),
                                 ('["DESCRIPTION"]', '[0]', 1),
                                 ('["DESCRIPTION"]', '["wide"]', 1),
                                 ('["DESCRIPTION"]', '[true]', 1),
                                 ('["DESCRIPTION"]', '[]', 1),
                                 ('["DESCRIPTION"]', '[200]', 0),
                                 ('["DESCRIPTION"]', '80', 1),
                             ],
                             )
    @pytest.mark.parametrize('input_',
                             [
                                 {
                                     'oelint_adv_test.bb':
                                     '''
                                     DESCRIPTION = "\\
                                         The example library allows applications to query the values via a really simple and really fast API, without threads or locks of any kind. \\
                                     "
                                     ''',
                                 },
                             ],
                             )
    def test_wrap_vars_invalid(self, input_, id_, wrap_vars, width, occurrence):
        __cnt = '''
        {
            "oelint-multilineident": {
                "wrap-vars": %s,
                "max-width": %s
            }
        }
        ''' % (wrap_vars, width)
        _extra_opts = [
            '--constantmods={mod}'.format(mod=self._create_tempfile('constmod', __cnt))]
        self.check_for_id(self._create_args(input_, extraopts=_extra_opts), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('prefix', ['', '+'])
    @pytest.mark.parametrize('width,occurrence',
                             [
                                 ('[200, 80]', 1),
                                 ('[80, 200]', 0),
                                 ('[80, 0]', 1),
                                 ('[200, "wide"]', 0),
                             ],
                             )
    def test_max_width_last_valid(self, id_, prefix, width, occurrence):
        _input = ('DESCRIPTION = "\\\n'
                  '    The example library allows applications to query the values via a really simple \\\n'
                  '"\n')
        _mod = self._create_tempfile('constmod', '{"oelint-multilineident": {"max-width": %s}}' % width)
        _args = self._create_args({'oelint_adv_test.bb': _input}, ['--constantmods={p}{m}'.format(p=prefix, m=_mod)])
        self.check_for_id(_args, id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('line,occurrence',
                             [
                                 # 40 characters: indent, text, blank and line continuation
                                 ('    aaaa bbbb cccc dddd eeee ffff gggg \\', 0),
                                 ('    aaaa bbbb cccc dddd eeee ffff ggggg \\', 1),
                                 ('               aaa bbbb cccc dddd eeee \\', 0),
                                 ('               aaaa bbbb cccc dddd eeee \\', 1),
                             ],
                             )
    def test_max_width_boundary(self, id_, line, occurrence):
        _input = 'DESCRIPTION = "\\\n{line}\n"\n'.format(line=line)
        self.check_for_id(self._create_args({'oelint_adv_test.bb': _input}, self.__width(40)), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('prefix,occurrence',
                             [
                                 ('', 1),
                                 ('+', 2),
                             ],
                             )
    def test_wrap_vars_prefix(self, id_, prefix, occurrence):
        _input = ('DESCRIPTION = "\\\n'
                  '    The example library allows applications to query the values via a simple \\\n'
                  '"\n'
                  'A = "\\\n'
                  '    The example library allows applications to query the values via a simple \\\n'
                  '"\n')
        _mod = self._create_tempfile('constmod', '{"oelint-multilineident": {"wrap-vars": ["A"], "max-width": [60]}}')
        _args = self._create_args({'oelint_adv_test.bb': _input}, ['--constantmods={p}{m}'.format(p=prefix, m=_mod)])
        self.check_for_id(_args, id_, occurrence)

    def test_fix_max_width_inline_python(self):
        from oelint_adv.__main__ import run
        _input = ('DESCRIPTION = "\\\n'
                  '    The example library allows applications to query the values via a really simple \\\n'
                  '    ${@bb.utils.contains("A", "B", "and really fast API", "", d)} \\\n'
                  '"\n')
        args = self._create_args_fix({'oelint_adv_test.bb': _input}, self.__width(40))
        run(args)
        with open(args.files[0]) as i:
            assert i.read() == _input
        args.fix = False
        self.check_for_id(args, 'oelint.vars.multilineident', 0)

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
                                     'indent',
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
    def test_fix_max_width_style(self, style, expected):
        from oelint_adv.__main__ import run
        _input = ('DESCRIPTION = "\\\n'
                  '    The example library allows applications to query the values via a really simple \\\n'
                  '    and fast API. \\\n'
                  '"\n')
        _mod = self._create_tempfile('constmod', '{"oelint-multilineident": {"style": ["%s"], "max-width": [80]}}' % style)
        _extra_opts = [
            '--constantmods=+' + _mod,
            '--rulefile={rf}'.format(rf=self._create_tempfile('rulefile', '{"oelint.vars.multilineident": "info"}'))]
        args = self._create_args_fix({'oelint_adv_test.bb': _input}, _extra_opts)
        run(args)
        with open(args.files[0]) as i:
            assert i.read() == expected
        # a second run of the fix doesn't change anything
        run(args)
        with open(args.files[0]) as i:
            assert i.read() == expected
        args.fix = False
        self.check_for_id(args, 'oelint.vars.multilineident', 0)

    def test_fix_max_width_continuation_with_blank(self):
        from oelint_adv.__main__ import run
        # BitBake strips the line before looking for the continuation, so '\ ' at the
        # end of a line is a continuation as well, re-arranging the words would make it
        # part of the value
        _input = ('DESCRIPTION = "\\\n'
                  '    The example library allows applications to query the values via a really \\ \n'
                  '    simple and fast API, which is long enough to be re-arranged by the fix. \\\n'
                  '"\n')
        _extra_opts = self.__width(80) + [
            '--rulefile={rf}'.format(rf=self._create_tempfile('rulefile', '{"oelint.vars.multilineident": "info"}'))]
        args = self._create_args_fix({'oelint_adv_test.bb': _input}, _extra_opts)
        run(args)
        with open(args.files[0]) as i:
            assert i.read() == _input
        args.fix = False
        self.check_for_id(args, 'oelint.vars.multilineident', 0)

    @pytest.mark.parametrize('style', ['auto', 'indent', 'quote'])
    def test_ignore_vars_style(self, style):
        from oelint_adv.__main__ import run
        _input = 'A = "\\\n  a \\\n      b \\\n  "\nA:append = "x \\\n y"\n'
        _mod = self._create_tempfile('constmod', '{"oelint-multilineident": {"style": ["%s"], "ignore-vars": ["A"]}}' % style)
        _extra_opts = [
            '--constantmods=+' + _mod,
            '--rulefile={rf}'.format(rf=self._create_tempfile('rulefile', '{"oelint.vars.multilineident": "info"}'))]
        args = self._create_args_fix({'oelint_adv_test.bb': _input}, _extra_opts)
        run(args)
        with open(args.files[0]) as i:
            assert i.read() == _input
        args.fix = False
        self.check_for_id(args, 'oelint.vars.multilineident', 0)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('prefix', ['', '+'])
    @pytest.mark.parametrize('style,input_,occurrence',
                             [
                                 ('auto', 'A = "\\\n    a \\\n    b \\\n"\n', 0),
                                 ('auto', 'A = "\\\n     a \\\n     b \\\n"\n', 0),
                                 ('auto', 'A = "\\\n     a \\\n     b \\\n     "\n', 1),
                                 ('auto', 'A = "a \\\n     b \\\n"\n', 0),
                                 ('auto', 'A = "a \\\n     b \\\n     "\n', 1),
                                 ('auto', 'A = "a \\\n    b \\\n     "\n', 2),
                                 ('auto', 'A = "\\\n    a \\\n    "\n', 1),
                                 ('auto', 'PROVIDES = " \\\n            a \\\n            b \\\n           "\n', 1),
                                 ('auto', 'PROVIDES = " \\\n            a \\\n            b \\\n"\n', 0),
                                 ('indent', 'A = "\\\n    a \\\n    b \\\n"\n', 0),
                                 ('indent', 'A = "\\\n     a \\\n     b \\\n"\n', 2),
                                 ('indent', 'A = "a \\\n     b \\\n"\n', 0),
                                 ('indent', 'A = "a \\\n    b \\\n"\n', 1),
                                 ('quote', 'A = "\\\n    a \\\n    b \\\n"\n', 2),
                                 ('quote', 'A = "\\\n     a \\\n     b \\\n"\n', 0),
                                 ('quote', 'A = "\\\n     a \\\n     b \\\n     "\n', 1),
                                 ('quote', 'FOO = "\\\n       a \\\n"\n', 0),
                                 ('quote', 'FOO = "\\\n       a \\\n       "\n', 1),
                                 ('quote', 'A = "a \\\n     b \\\n"\n', 0),
                                 ('quote', 'A = "a \\\n    b \\\n"\n', 1),
                                 ('quote', 'A = "\\\n     a \\\n    "\n', 1),
                                 ('quote', 'A = "\\\n"\n', 0),
                                 ('quote', 'A = "\\\n     "\n', 1),
                                 ('quote', 'A = "\\\n     a"\n', 0),
                                 ('indent', 'A = "\\\n    a \\\n    "\n', 1),
                                 ('indent', 'A = "a \\\n     b \\\n     "\n', 1),
                                 ('auto', 'A = "\\\n    a \\\n       "\n', 1),
                                 ('auto', 'A = "\\\n"\n', 0),
                                 ('auto', 'A = "\\\n     "\n', 1),
                             ],
                             )
    def test_style(self, id_, prefix, style, input_, occurrence):
        _mod = self._create_tempfile('constmod', '{"oelint-multilineident": {"style": ["%s"]}}' % style)
        _args = self._create_args({'oelint_adv_test.bb': input_}, ['--constantmods={p}{m}'.format(p=prefix, m=_mod)])
        self.check_for_id(_args, id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('style', ['"quote"', '1', 'true', '[]', '[1]', '[true]', '["tabs"]'])
    @pytest.mark.parametrize('input_',
                             [
                                 'A = "\\\n    a \\\n    b \\\n"\n',
                                 'A = "\\\n     a \\\n     b \\\n"\n',
                             ],
                             )
    def test_style_invalid_uses_auto(self, id_, style, input_):
        _mod = self._create_tempfile('constmod', '{"oelint-multilineident": {"style": %s}}' % style)
        _args = self._create_args({'oelint_adv_test.bb': input_}, ['--constantmods=' + _mod])
        self.check_for_id(_args, id_, 0)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('input_,occurrence',
                             [
                                 ('A = "\\\n        a \\\n        b \\\n"\n', 0),
                                 ('A = "\\\n     a \\\n     b \\\n"\n', 2),
                                 ('A = "\\\n    a \\\n    b \\\n"\n', 2),
                             ],
                             )
    def test_style_indent_custom(self, id_, input_, occurrence):
        _mod = self._create_tempfile('constmod', '{"oelint-multilineident": {"style": ["indent"], "indent": [8]}}')
        _args = self._create_args({'oelint_adv_test.bb': input_}, ['--constantmods=+' + _mod])
        self.check_for_id(_args, id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('style,occurrence',
                             [
                                 ('auto', 0),
                                 ('indent', 1),
                                 ('quote', 1),
                             ],
                             )
    def test_style_per_assignment(self, id_, style, occurrence):
        _input = ('OPTION_A = "a \\\n            b \\\n"\n'
                  'OPTION_B = "\\\n            a \\\n"\n'
                  'OPTION_C = "\\\n    a \\\n"\n')
        _mod = self._create_tempfile('constmod', '{"oelint-multilineident": {"style": ["%s"]}}' % style)
        _args = self._create_args({'oelint_adv_test.bb': _input}, ['--constantmods=+' + _mod])
        self.check_for_id(_args, id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('prefix', ['', '+'])
    @pytest.mark.parametrize('style,occurrence',
                             [
                                 ('["indent", "quote"]', 1),
                                 ('["quote", "indent"]', 0),
                                 ('["quote", "tabs"]', 1),
                                 ('["indent", "tabs"]', 0),
                                 ('["quote", 1]', 1),
                             ],
                             )
    def test_style_last_valid(self, id_, prefix, style, occurrence):
        _mod = self._create_tempfile('constmod', '{"oelint-multilineident": {"style": %s}}' % style)
        _args = self._create_args({'oelint_adv_test.bb': 'A = "\\\n    a \\\n"\n'}, ['--constantmods={p}{m}'.format(p=prefix, m=_mod)])
        self.check_for_id(_args, id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('constants,input_,expected',
                             [
                                 (
                                     '{"style": ["quote"]}',
                                     'SOME_VAR = "\\\n    a \\\n    b \\\n"\n',
                                     'SOME_VAR = "\\\n            a \\\n            b \\\n"\n',
                                 ),
                                 (
                                     '{"style": ["quote"]}',
                                     'EXTRA_OECMAKE = "\\\n    -DA=ON \\\n    -DB=OFF \\\n"\n',
                                     'EXTRA_OECMAKE = "\\\n                 -DA=ON \\\n                 -DB=OFF \\\n"\n',
                                 ),
                                 (
                                     '{"style": ["indent"]}',
                                     'SOME_VAR = "\\\n            a \\\n            "\n',
                                     'SOME_VAR = "\\\n    a \\\n"\n',
                                 ),
                                 (
                                     '{"style": ["indent"]}',
                                     'SOME_VAR = "\\\n            a \\\n            b \\\n"\n',
                                     'SOME_VAR = "\\\n    a \\\n    b \\\n"\n',
                                 ),
                                 (
                                     '{"style": ["indent"], "indent": [2]}',
                                     'A = "\\\n     a \\\n    b \\\n"\n',
                                     'A = "\\\n  a \\\n  b \\\n"\n',
                                 ),
                                 (
                                     '{"style": ["indent"]}',
                                     'A = "a \\\n  b \\\n"\n',
                                     'A = "a \\\n     b \\\n"\n',
                                 ),
                             ],
                             )
    def test_fix_style(self, id_, constants, input_, expected):
        from oelint_adv.__main__ import run
        _mod = self._create_tempfile('constmod', '{"oelint-multilineident": %s}' % constants)
        _extra_opts = [
            '--constantmods=+' + _mod,
            '--rulefile={rf}'.format(rf=self._create_tempfile('rulefile', '{"oelint.vars.multilineident": "info"}'))]
        args = self._create_args_fix({'oelint_adv_test.bb': input_}, _extra_opts)
        run(args)
        with open(args.files[0]) as i:
            assert i.read() == expected
        args.fix = False
        self.check_for_id(args, id_, 0)

    # input, then the findings and the fixed content for the styles auto, indent and quote
    STYLE_MATRIX = [
        (
            'A[doc] = "\\\n    a \\\n    b \\\n"\n',
            (0, 'A[doc] = "\\\n    a \\\n    b \\\n"\n'),
            (0, 'A[doc] = "\\\n    a \\\n    b \\\n"\n'),
            (2, 'A[doc] = "\\\n          a \\\n          b \\\n"\n'),
        ),
        (
            'A:append = "\\\n            a \\\n            b \\\n"\n',
            (0, 'A:append = "\\\n            a \\\n            b \\\n"\n'),
            (2, 'A:append = "\\\n    a \\\n    b \\\n"\n'),
            (0, 'A:append = "\\\n            a \\\n            b \\\n"\n'),
        ),
        (
            'A += "\\\n      a \\\n    b \\\n"\n',
            (1, 'A += "\\\n      a \\\n      b \\\n"\n'),
            (1, 'A += "\\\n    a \\\n    b \\\n"\n'),
            (1, 'A += "\\\n      a \\\n      b \\\n"\n'),
        ),
        (
            'A = "\\\n    ${@bb.utils.contains("X", \\\n        "y", "z", "", d)} \\\n"\n',
            (1, 'A = "\\\n    ${@bb.utils.contains("X", \\\n    "y", "z", "", d)} \\\n"\n'),
            (1, 'A = "\\\n    ${@bb.utils.contains("X", \\\n    "y", "z", "", d)} \\\n"\n'),
            (2, 'A = "\\\n     ${@bb.utils.contains("X", \\\n     "y", "z", "", d)} \\\n"\n'),
        ),
        (
            'A = "echo a ; \\\n     echo b"\nB = "echo a ; \\\n    echo b"\n',
            (1, 'A = "echo a ; \\\n     echo b"\nB = "echo a ; \\\n     echo b"\n'),
            (1, 'A = "echo a ; \\\n     echo b"\nB = "echo a ; \\\n     echo b"\n'),
            (1, 'A = "echo a ; \\\n     echo b"\nB = "echo a ; \\\n     echo b"\n'),
        ),
        (
            'A = "\\\n    a \\\n    "\n',
            (1, 'A = "\\\n    a \\\n"\n'),
            (1, 'A = "\\\n    a \\\n"\n'),
            (2, 'A = "\\\n     a \\\n"\n'),
        ),
    ]

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('style,input_,occurrence,expected',
                             [(style, x[0]) + x[1 + index]
                              for x in STYLE_MATRIX
                              for index, style in enumerate(('auto', 'indent', 'quote'))],
                             )
    def test_style_matrix(self, id_, style, input_, occurrence, expected):
        from oelint_adv.__main__ import run
        _mod = self._create_tempfile('constmod', '{"oelint-multilineident": {"style": ["%s"]}}' % style)
        self.check_for_id(self._create_args({'oelint_adv_test.bb': input_}, ['--constantmods=+' + _mod]), id_, occurrence)
        _extra_opts = [
            '--constantmods=+' + _mod,
            '--rulefile={rf}'.format(rf=self._create_tempfile('rulefile', '{"oelint.vars.multilineident": "info"}'))]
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

    @pytest.mark.parametrize('id_', ['oelint.vars.multilineident'])
    @pytest.mark.parametrize('input_,occurrence',
                             [
                                 ('A = "\\\n     a \\\n"\n', 0),
                                 ('A = "\\\n        a \\\n"\n', 1),
                             ],
                             )
    def test_style_quote_ignores_indent(self, id_, input_, occurrence):
        _mod = self._create_tempfile('constmod', '{"oelint-multilineident": {"style": ["quote"], "indent": [8]}}')
        _args = self._create_args({'oelint_adv_test.bb': input_}, ['--constantmods=+' + _mod])
        self.check_for_id(_args, id_, occurrence)
