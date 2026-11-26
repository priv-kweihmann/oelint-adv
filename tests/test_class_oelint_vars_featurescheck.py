import json

import pytest  # noqa: I900

from .base import TestBaseClass

_KINDS = [f'{p}_{k}_FEATURES' for p in ['ANY_OF', 'REQUIRED', 'CONFLICT']
          for k in ['DISTRO', 'MACHINE', 'COMBINED', 'IMAGE', 'TUNE']]


class TestClassOelintVarsFeaturesCheck(TestBaseClass):

    def __create_args_active(self, input_, extraopts=None):
        _rule_file = self._create_tempfile('rules.json', json.dumps({'oelint.vars.featurescheck': 'warning'}))
        return self._create_args(input_, ['--rulefile=' + _rule_file] + (extraopts or []))

    def __create_constantmod(self, prefix, values):
        _mod_file = self._create_tempfile('constmod', json.dumps({'oelint-featurescheck-vars': values}))
        return ['--constantmods={prefix}{mod}'.format(prefix=prefix, mod=_mod_file)]

    @pytest.mark.parametrize('id_', ['oelint.vars.featurescheck'])
    @pytest.mark.parametrize('occurrence', [1])
    @pytest.mark.parametrize('input_',
                             [
                                 {'oelint_adv_test.bb': 'REQUIRED_DISTRO_FEATURES = "a"'},
                                 {'oelint_adv_test.bb': 'REQUIRED_DISTRO_FEATURES ?= "a"'},
                                 {'oelint_adv_test.bb': 'REQUIRED_DISTRO_FEATURES ??= "a"'},
                                 {'oelint_adv_test.bb': 'REQUIRED_DISTRO_FEATURES := "a"'},
                                 {'oelint_adv_test.bb': 'REQUIRED_DISTRO_FEATURES += "a"'},
                                 {'oelint_adv_test.bb': 'REQUIRED_DISTRO_FEATURES =+ "a"'},
                                 {'oelint_adv_test.bb': 'REQUIRED_DISTRO_FEATURES .= "a"'},
                                 {'oelint_adv_test.bb': 'REQUIRED_DISTRO_FEATURES:class-native = ""'},
                                 {'oelint_adv_test.bbclass': 'REQUIRED_DISTRO_FEATURES = "a"'},
                                 {'oelint_adv_test.bbappend': 'REQUIRED_DISTRO_FEATURES = "a"'},
                             ],
                             )
    def test_bad(self, input_, id_, occurrence):
        self.check_for_id(self.__create_args_active(input_), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.featurescheck'])
    @pytest.mark.parametrize('occurrence', [1])
    def test_bad_included(self, id_, occurrence):
        input_ = {
            'oelint_adv_test.bb': 'require oelint_adv_test.inc',
            'oelint_adv_test.inc': 'REQUIRED_DISTRO_FEATURES = "a"',
        }
        self.check_for_id(self.__create_args_active(input_), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.featurescheck'])
    @pytest.mark.parametrize('occurrence', [0])
    def test_good_included(self, id_, occurrence):
        input_ = {
            'oelint_adv_test.bb': 'require oelint_adv_test.inc',
            'oelint_adv_test.inc': 'REQUIRED_DISTRO_FEATURES:append = " a"',
        }
        self.check_for_id(self.__create_args_active(input_), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.featurescheck'])
    @pytest.mark.parametrize('occurrence', [1])
    @pytest.mark.parametrize('var', _KINDS)
    def test_bad_all_kinds(self, var, id_, occurrence):
        input_ = {'oelint_adv_test.bb': f'{var} = "a"'}
        self.check_for_id(self.__create_args_active(input_), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.featurescheck'])
    @pytest.mark.parametrize('occurrence', [3])
    def test_bad_count(self, id_, occurrence):
        input_ = {'oelint_adv_test.bb': 'REQUIRED_DISTRO_FEATURES = "a"\n'
                                        'CONFLICT_MACHINE_FEATURES += "b"\n'
                                        'ANY_OF_IMAGE_FEATURES ?= "c"\n'}
        self.check_for_id(self.__create_args_active(input_), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.featurescheck'])
    @pytest.mark.parametrize('occurrence', [0])
    @pytest.mark.parametrize('input_',
                             [
                                 {'oelint_adv_test.bb': 'REQUIRED_DISTRO_FEATURES = "a"'},
                                 {'oelint_adv_test.bb': 'REQUIRED_DISTRO_FEATURES += "a"'},
                             ],
                             )
    def test_inactive_by_default(self, input_, id_, occurrence):
        self.check_for_id(self._create_args(input_), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.featurescheck'])
    @pytest.mark.parametrize('occurrence', [0])
    @pytest.mark.parametrize('input_',
                             [
                                 {'oelint_adv_test.bb': 'REQUIRED_DISTRO_FEATURES:append = " a"'},
                                 {'oelint_adv_test.bb': 'REQUIRED_DISTRO_FEATURES:prepend = "a "'},
                                 {'oelint_adv_test.bb': 'REQUIRED_DISTRO_FEATURES:remove = "a"'},
                                 {'oelint_adv_test.bb': 'REQUIRED_DISTRO_FEATURES:append:class-target = " a"'},
                                 {'oelint_adv_test.bb': 'REQUIRED_DISTRO_FEATURES:remove:class-native = "a"'},
                                 {'oelint_adv_test.bb': 'REQUIRED_DISTRO_FEATURES:append += " a"'},
                                 {'oelint_adv_test.bbclass': 'REQUIRED_DISTRO_FEATURES:append = " a"'},
                                 {'oelint_adv_test.bbclass': 'REQUIRED_DISTRO_FEATURES:remove:class-native = "a"'},
                                 {'oelint_adv_test.bb': 'DISTRO_FEATURES = "a"'},
                                 {'oelint_adv_test.bb': 'REQUIRED_DISTRO_FEATURES_FOO = "a"'},
                                 {'oelint_adv_test.bb': 'MY_REQUIRED_DISTRO_FEATURES = "a"'},
                                 {'oelint_adv_test.bb': 'REQUIRED_DISTRO_FEATURES[doc] = "a"'},
                             ],
                             )
    def test_good(self, input_, id_, occurrence):
        self.check_for_id(self.__create_args_active(input_), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.featurescheck'])
    @pytest.mark.parametrize('occurrence', [1])
    def test_bad_constantmod_add(self, id_, occurrence):
        input_ = {'oelint_adv_test.bb': 'MY_REQUIRED_FEATURES = "a"'}
        extraopts = self.__create_constantmod('+', ['MY_REQUIRED_FEATURES'])
        self.check_for_id(self.__create_args_active(input_, extraopts), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.featurescheck'])
    @pytest.mark.parametrize('occurrence', [0])
    def test_good_constantmod_remove(self, id_, occurrence):
        input_ = {'oelint_adv_test.bb': 'REQUIRED_DISTRO_FEATURES = "a"'}
        extraopts = self.__create_constantmod('-', ['REQUIRED_DISTRO_FEATURES'])
        self.check_for_id(self.__create_args_active(input_, extraopts), id_, occurrence)

    @pytest.mark.parametrize('id_', ['oelint.vars.featurescheck'])
    @pytest.mark.parametrize('occurrence', [0])
    def test_good_constantmod_empty(self, id_, occurrence):
        input_ = {'oelint_adv_test.bb': 'REQUIRED_DISTRO_FEATURES = "a"\n'
                                        'A = "b"\n'}
        extraopts = self.__create_constantmod('', [])
        self.check_for_id(self.__create_args_active(input_, extraopts), id_, occurrence)
