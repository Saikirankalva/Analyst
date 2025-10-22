#!/usr/bin/env python3

from __future__ import annotations

import argparse
import logging
import winreg
from typing import Any

"""
Manage registry entries of Geoscience ANALYST.
"""

GA_ROOT_KEY = r"Software\Mira Geoscience\Geoscience ANALYST"
"""The root registry key for all Geoscience ANALYST sub-keys and entries."""

GA_APP_GENERAL_KEY = rf"{GA_ROOT_KEY}\APP_GENERAL"
"""The registry key for Geoscience ANALYST user preferences."""

GA_APP_USAGE_INFO_KEY = rf"{GA_ROOT_KEY}\APP_USAGE_INFO"
"""The registry key for Geoscience ANALYST usafge information."""

GA_ROOT_BKP_KEY = r"Software\Mira Geoscience\Geoscience ANALYST BKP"
"""The root registry key for the backup of all Geoscience ANALYST sub-keys and
entries."""

GA_APP_GENERAL_BKP_KEY = rf"{GA_ROOT_BKP_KEY}\APP_GENERAL"
"""The registry key for the backup of Geoscience ANALYST user preferences."""

GA_LANGUAGE_VALUES = {"en": "English", "fr": "French", "sp": "Spanish"}


def set_language(language: str) -> None:
    """Set the language of Geoscience ANALYST.

    :param language: The language to set, in short form ("en", "fr", "sp"), or full name
        ("English", "French", "Spanish"). Full name is case-insensitive.
    """
    language_value = next(
        (v for k, v in GA_LANGUAGE_VALUES.items() if v.lower() == language.lower()),
        None,
    )

    if language_value is None:
        language_value = GA_LANGUAGE_VALUES.get(language, None)

    if language_value is None:
        raise ValueError(f"Language not supported: {language}")

    set_registry_entries([f"Languages={language_value}"])


def hide_whats_new_popup(on: bool = True) -> None:
    """Hide or show the "What's New" popup."""
    entries_count = _count_registry_key_entries(GA_APP_USAGE_INFO_KEY)

    with winreg.OpenKey(
        winreg.HKEY_CURRENT_USER,
        GA_APP_USAGE_INFO_KEY,
        0,
        winreg.KEY_WRITE | winreg.KEY_READ,
    ) as key:
        for i in range(entries_count):
            name, value, type = winreg.EnumValue(key, i)
            if name.startswith("HIDE_") and name.endswith("_FEATURES"):
                if on and value == "false":
                    winreg.SetValueEx(key, name, 0, type, "true")
                    logging.info(f"Entry set: {name} => true")
                if not on and value == "true":
                    winreg.SetValueEx(key, name, 0, type, "false")
                    logging.info(f"Entry set: {name} => false")


def reset_window() -> None:
    """Reset the application window layout and state."""
    delete_registry_entries(["WINDOW_GEOMETRY", "WINDOW_STATE"], warn_if_missing=False)


def set_registry_entries(key_values: list[str]) -> None:
    """Set the given pair(s) of key and value in registry.

    Pairs are given in the form: key=value
    """
    with winreg.OpenKey(
        winreg.HKEY_CURRENT_USER,
        GA_APP_GENERAL_KEY,
        0,
        winreg.KEY_WRITE,
    ) as key:
        for name_value in key_values:
            name, value = name_value.split("=", 1)
            winreg.SetValueEx(key, name, 0, winreg.REG_SZ, value)
            logging.info(f"Entry set: {name} => {value}")


def backup_registry_entries(names: list[str]) -> None:
    """Backup the given entry(ies) from the registry under a backup key.

    :param names: The names of the keys to backup.
    """
    with winreg.OpenKey(
        winreg.HKEY_CURRENT_USER,
        GA_APP_GENERAL_KEY,
        0,
        winreg.KEY_READ,
    ) as key, winreg.CreateKeyEx(
        winreg.HKEY_CURRENT_USER, GA_APP_GENERAL_BKP_KEY, 0, winreg.KEY_WRITE
    ) as bkp_key:
        for name in names:
            try:
                (value, type) = winreg.QueryValueEx(key, name)
                winreg.SetValueEx(bkp_key, name, 0, type, value)
                logging.info(f"Entry backed up: {name}")
            except FileNotFoundError:
                logging.warning(
                    f"Entry not found under Geoscience ANALYST registry key: {name}"
                )


def _count_registry_key_entries(key: str) -> int:
    """Return the number of entries under the given registry key."""
    try:
        with winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            key,
            0,
            winreg.KEY_READ,
        ) as k:
            return winreg.QueryInfoKey(k)[1]
    except FileNotFoundError:
        return 0


def _count_backup_entries() -> int:
    """Return the number of entries under the backup key."""
    return _count_registry_key_entries(GA_APP_GENERAL_BKP_KEY)


def restore_backup_entries() -> None:
    """Restore all entries from their previous backup, and delete the backup entries."""
    entries_count = _count_backup_entries()
    if entries_count == 0:
        logging.info("No entries in backup.")
        return

    with winreg.OpenKey(
        winreg.HKEY_CURRENT_USER,
        GA_APP_GENERAL_KEY,
        0,
        winreg.KEY_WRITE,
    ) as key, winreg.OpenKey(
        winreg.HKEY_CURRENT_USER,
        GA_APP_GENERAL_BKP_KEY,
        0,
        winreg.KEY_READ,
    ) as bkp_key:
        for i in range(entries_count):
            name, value, type = winreg.EnumValue(bkp_key, i)
            winreg.SetValueEx(key, name, 0, type, value)
            logging.info(f"Entry restored: {name}")

    logging.debug("Deleting backup key.")
    winreg.DeleteKey(winreg.HKEY_CURRENT_USER, GA_APP_GENERAL_BKP_KEY)
    winreg.DeleteKey(winreg.HKEY_CURRENT_USER, GA_ROOT_BKP_KEY)


def delete_registry_entries(names: list[str], warn_if_missing: bool = True) -> None:
    """Delete the given key(s) from the registry.

    :param names: The names of the keys to delete.
    :param warn_if_missing: Whether to log a warning if a key is not found.
    """
    with winreg.OpenKey(
        winreg.HKEY_CURRENT_USER,
        GA_APP_GENERAL_KEY,
        0,
        winreg.KEY_WRITE,
    ) as key:
        for name in names:
            try:
                winreg.DeleteValue(key, name)
                logging.info(f"Entry deleted: {name}")
            except FileNotFoundError:
                if warn_if_missing:
                    logging.warning(
                        f"Entry not found under Geoscience ANALYST registry key: {name}"
                    )


def _collect_modified_entries(options: dict[str, Any]) -> list[str]:
    """Collect the entries to modify from the given options."""
    keys = []
    if options.get("language"):
        keys.append("Languages")
    if set_keys := options.get("set"):
        keys.extend([key for key, _ in map(lambda x: x.split("=", 1), set_keys)])
    if delete_keys := options.get("delete"):
        keys.extend(delete_keys)
    if options.get("reset_window"):
        keys.extend(["WINDOW_GEOMETRY", "WINDOW_STATE"])

    # make entries unique
    return list(set(keys))


def apply_changes(options: dict[str, Any], backup: bool = False):
    """Edit the registry according to options.

    :param options: The options to apply. See help for details.
       Example:
       ```
       {
           "language": "en",
           "set": ["mykey1=myvalue1", "mykey2=myvalue2"],
           "delete": ["mykey3", "mykey4"],
           "reset_window": True
        )
        ```
    :param backup: Whether to backup the registry before applying changes.
    """
    if backup:
        entries = _collect_modified_entries(options)
        if len(entries) == 0:
            logging.warning("No changes specified: nothing to backup.")
            return
        backup_registry_entries(entries)

    if delete_keys := options.get("delete"):
        delete_registry_entries(delete_keys)
    if set_keys := options.get("set"):
        set_registry_entries(set_keys)
    if language := options.get("language"):
        set_language(language)
    if options.get("reset_window"):
        reset_window()
    if (hide_whats_new := options.get("hide_whats_new")) is not None:
        hide_whats_new_popup(hide_whats_new)


def main():
    parser = argparse.ArgumentParser(
        description="Set the registry values for Geoscience ANALYST."
    )

    parser.add_argument(
        "--log-level",
        choices=["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"],
        default="INFO",
        help="Set the logging level (default: INFO).",
    )

    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "-l",
        "--language",
        choices=["en", "fr", "sp"],
        nargs="?",
        const="en",
        required=False,
        help="Set the preferred language.",
    )

    parser.add_argument(
        "-s",
        "--set",
        metavar="key=value",
        nargs="+",
        help="Set the given pair(s) of key and value.",
    )

    parser.add_argument(
        "-d",
        "--delete",
        metavar="key",
        nargs="+",
        help="Delete the given key(s) from the registry.",
    )

    parser.add_argument(
        "-w",
        "--reset-window",
        action="store_true",
        help="Reset the application layout.",
    )

    parser.add_argument(
        "--hide-whats-new",
        type=lambda x: (str(x).lower() == "true"),
        nargs="?",
        const=True,
        help="Hide or unhide the what's new popup.",
    )

    backup_restore_group = parser.add_mutually_exclusive_group()
    backup_restore_group.add_argument(
        "--backup",
        action="store_true",
        help="Backup current key values before changing them.",
    )

    backup_restore_group.add_argument(
        "--restore",
        action="store_true",
        help="Restore backed up key values.",
    )

    args = parser.parse_args()
    logging.basicConfig(format="%(levelname)s: %(message)s", level=args.log_level)
    delattr(args, "log_level")

    args_dict = vars(args)
    if args.restore:
        if len(_collect_modified_entries(args_dict)) > 0:
            parser.error("The --restore option cannot be used with any other option.")
        restore_backup_entries()
        return

    if all(arg is None for arg in args_dict.values()):
        parser.print_help()
        exit(1)

    apply_changes(args_dict, args.backup)


if __name__ == "__main__":
    main()
