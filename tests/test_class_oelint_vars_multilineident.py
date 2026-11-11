import pytest  # noqa: I900

from .base import TestBaseClass


class TestClassOelintVarsMultilineIdent(TestBaseClass):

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
