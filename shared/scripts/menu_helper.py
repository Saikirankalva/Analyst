from __future__ import annotations

from typing import Any

import names

MENUBAR_MENUS = {
    "File": names.mainDialog_file_menu_QMenu,
    "Utilities": names.mainDialog_utilities_menu_QMenu,
    "Drillholes": names.mainDialog_drillholes_menu_QMenu,
    "Geophysics": names.mainDialog_geophysics_menu_QMenu,
    "Geology": names.mainDialog_geology_menu_QMenu,
    "Panels": names.mainDialog_panels_menu_QMenu,
    "Views": names.mainDialog_views_menu_QMenu,
    "Python": names.mainDialog_python_menu_QMenu,
    "Help": names.mainDialog_help_menu_QMenu,
}

"""A dictionary containing names from the main menu bar of the application."""

def action_names(menu, visible_only: bool = True) -> list[str]:
    """Return the list of action names for the given menu.

    :param menu: the menu to get the action names from.
    :param visible_only: if True, only visible actions are returned.

    Note: section titles are captured as actions with empty text
    """
    return [str(i.get("text")) for i in action_properties(menu, visible_only)]


def action_properties(menu, visible_only: bool = True) -> list[dict[str, Any]]:
    """Return a list with a dictionary of properties for each action of the given menu.

    :param menu: the menu to get the action names from.
    :param visible_only: if True, only visible actions are returned.
    """
    action_qlist = menu.actions()
    actions = [action_qlist.at(i) for i in range(0, action_qlist.size())]
    return [
        get_action_properties(i)
        for i in actions
        if (not visible_only or i.visible) and not i.isSeparator()
    ]


def get_action_properties(action) -> dict[str, Any]:
    """Return a dictionary of properties for the given action."""
    return {
        "checkable": action.checkable,
        "checked": action.checked,
        "enabled": action.enabled,
        "iconText": str(action.iconText),
        "iconVisibleInMenu": action.iconVisibleInMenu,
        "objectName": str(action.objectName),
        "shortcut": str(action.shortcut),
        "shortcutVisibleInContextMenu": action.shortcutVisibleInContextMenu,
        "text": str(action.text),
        "toolTip": str(action.toolTip),
    }


def cast_if_bool_property(property: str, value: str) -> bool | str:
    """Cast the given value to a bool if the property is a bool property."""

    if not property in ["enabled", "checkable", "checked", "iconVisibleInMenu"]:
        return value

    if value in ["true", "True", "1"]:
        return True
    if value in ["false", "False", "0"]:
        return False
    raise ValueError(f"Invalid value for bool property '{property}': {value}")
