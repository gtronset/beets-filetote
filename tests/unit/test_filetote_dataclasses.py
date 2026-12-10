"""Test for functions in `filetote_dataclasses`, esp. TypeError validations."""
# ruff: file-ignore[private-member-access]

from __future__ import annotations

from typing import Any

import pytest

from tests.pytest_beets_plugin import load_plugin_source

filetote_dataclasses = load_plugin_source("filetote_dataclasses")


class TestTypeErrorFunctions:
    """Test for functions in `filetote_dataclasses`, esp. TypeError validations."""

    def test__validate_types_instance(self) -> None:
        """Ensure the instance function correctly checks for the types."""
        # Ensure basic type check
        self._test_instance_validation(["test"], {}, dict, str)

        # Ensure Class type checks
        pairing_dataclass = filetote_dataclasses.FiletotePairingData()

        self._test_instance_validation(
            ["test"],
            pairing_dataclass,
            filetote_dataclasses.FiletotePairingData,
            filetote_dataclasses.FiletoteConfig,
        )

    def _test_instance_validation(
        self,
        field_name: list[str],
        field_value: Any,
        field_type: Any,
        expected_type: Any,
    ) -> None:
        """Helper function to test that the instance function correctly checks for the
        types.
        """
        filetote_dataclasses._validate_types_instance(
            field_name, field_value, field_type
        )

        with pytest.raises(TypeError) as assert_test_message:
            filetote_dataclasses._validate_types_instance(
                field_name, field_value, expected_type
            )

        assertion_msg: str = (
            "Value for Filetote config key"
            f' "{filetote_dataclasses._format_config_hierarchy(field_name)}" should be'
            f" of type {expected_type}, got `{type(field_value)}`"
        )

        assert str(assert_test_message.value) == assertion_msg

    def test__validate_types_dict(self) -> None:
        """Ensure the dict function correctly checks for the types."""
        # Test the positive outcome of dict comparison
        filetote_dataclasses._validate_types_dict(["test"], {"key": "value"}, str)

        # Fail if the key isn't a string
        with pytest.raises(TypeError) as non_string_key_test:
            filetote_dataclasses._validate_types_dict(["test"], {123: "value"}, str)

        assert (
            str(non_string_key_test.value)
            == 'Key "123" for Filetote config key "[test]" should be of type string'
            " (`str`), got `<class 'int'>`"
        )

        # Fail the value doesn't match the type
        with pytest.raises(TypeError) as wrong_value_type_test:
            filetote_dataclasses._validate_types_dict(["test"], {"key": []}, str)

        assert (
            str(wrong_value_type_test.value)
            == 'Key "key"\'s Value for Filetote config key "[test]" should be of type'
            " string (`str`), got `<class 'list'>`"
        )

        # Fail the value isn't a list, when a list is expected
        with pytest.raises(TypeError) as wrong_value_type_test:
            filetote_dataclasses._validate_types_dict(
                ["test"], {"key": "*.*"}, list, list_subtype=str
            )

        assert (
            str(wrong_value_type_test.value)
            == 'Key "key"\'s Value for Filetote config key "[test]" should be of type'
            " list of strings (`list[str]`), got `<class 'str'>`"
        )

        # Fail the inner list value isn't a string
        with pytest.raises(TypeError) as wrong_value_type_test:
            filetote_dataclasses._validate_types_dict(
                ["test"], {"key": [123]}, list, list_subtype=str
            )

        assert (
            str(wrong_value_type_test.value)
            == 'Value for Filetote config key "[test]" should be of type (inner'
            " element of the list) <class 'str'>, got `<class 'int'>`"
        )

    def test__validate_types_str_seq(self) -> None:
        """Ensure the str_seq correctly checks for the types."""
        # Test the positive outcome of a `list[str]`
        filetote_dataclasses._validate_types_str_seq(["test"], ["string"], '""')

        # Fail if the value isn't a List
        with pytest.raises(TypeError) as non_list_test:
            filetote_dataclasses._validate_types_str_seq(["test"], dict, '""')

        assert (
            str(non_list_test.value)
            == 'Value for Filetote config key "[test]" should be of type literal `""`,'
            " an empty list, or sequence/list of strings (type `list[str]`), got"
            " `<class 'type'>`"
        )

        # Fail the inner list value isn't a string
        with pytest.raises(TypeError) as non_string_item_test:
            filetote_dataclasses._validate_types_str_seq(["test"], [123], '""')

        assert (
            str(non_string_item_test.value)
            == 'Value for Filetote config key "[test]" should be of type'
            " sequence/list of strings (type `list[str]`), got `<class 'int'>`"
        )

    def test__raise_type_validation_error(self) -> None:
        """Tests that the formatting for the TypeErrors matches depending on whether
        just a value is specified or also dict keys.
        """
        with pytest.raises(TypeError) as value_test:
            filetote_dataclasses._raise_type_validation_error(
                ["test"], dict, value="value"
            )

        assert (
            str(value_test.value)
            == 'Value for Filetote config key "[test]" should be of type <class'
            " 'dict'>, got `<class 'str'>`"
        )

        with pytest.raises(TypeError) as key_test:
            filetote_dataclasses._raise_type_validation_error(
                ["test"], "<class 'str'>", "dict-value", 12345
            )

        assert (
            str(key_test.value)
            == 'Key "12345" for Filetote config key "[test]" should be of type <class'
            " 'str'>, got `<class 'int'>`"
        )

        with pytest.raises(TypeError) as keys_value_test:
            filetote_dataclasses._raise_type_validation_error(
                ["test"], "<class 'str'>", [], 12345, True
            )

        assert (
            str(keys_value_test.value)
            == 'Key "12345"\'s Value for Filetote config key "[test]" should be of type'
            " <class 'str'>, got `<class 'list'>`"
        )

    def test__format_config_hierarchy(self) -> None:
        """Tests that the output matches the format `[level1][level2][level3]`, etc."""
        single = filetote_dataclasses._format_config_hierarchy(["config"])
        assert single == "[config]"

        multiple = filetote_dataclasses._format_config_hierarchy([
            "top",
            "middle",
            "end",
        ])
        assert multiple == "[top][middle][end]"
