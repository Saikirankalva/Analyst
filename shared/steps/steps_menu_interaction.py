import names
import menu_helper
from squish import *

@Then("the menubar is visible")
def step(context):
    menubar = waitForObject(names.mainDialog_main_menu_QMenuBar)
    context.userData = {
        "menubar": menubar,
        "_menubar": names.mainDialog_main_menu_QMenuBar,
    }

@When("user clicks on '|word|' menu in this `|word|`")
def step(context, user_data_key, menu_name):
    snooze(1)
    
    if f"_{user_data_key}" in context.userData:
        actions_container = context.userData[f"_{user_data_key}"]
        menu_action = waitForObject(
            {
                "container": actions_container,
                "text": menu_name,
                "unnamed": 1,
                "type": "QAction",
                "visible": True,
            }
        )
        mousePress(menu_action)
    else:
        # fallback to main menu bar
        activateItem(waitForObjectItem(names.mainDialog_main_menu_QMenuBar, user_data_key))

@Then("this `|word|` has menu text '|word|'")
def step(context, user_data_key, item_text):
    menu = context.userData[user_data_key]
    test.verify(item_text in menu_helper.action_names(menu)) 
       
@Then("the '|word|' menu is opened from menubar")
def step(context, menu_name):
    # Fetch the menu object from the dictionary
    menu = waitForObject(menu_helper.MENUBAR_MENUS[menu_name])
    
    # Store in context if needed for further steps
    context.userData = {
        "menu": menu,
        "_menu": menu_helper.MENUBAR_MENUS[menu_name],
    }
    
    # Verify that the menu is opened (visible and enabled)
    if not menu.visible or not menu.enabled:
        raise AssertionError(f"The '{menu_name}' menu is not opened.")

@Then("menu items of this `|word|` are:")
def step(context, user_data_key):
    action_properties = menu_helper.action_properties(context.userData[user_data_key])
    table_header = context.table[0]
    expected = [
        {
            table_header[i]: menu_helper.cast_if_bool_property(table_header[i], row[i])
            for i in range(len(table_header))
        }
        for row in context.table[1:]
    ]
    trimmed_action_properties = [
        {k: v for k, v in i.items() if k in table_header} for i in action_properties
    ]
    test.compare(trimmed_action_properties, expected)

@Then("all menu items of this `|word|` are enabled")
def step(context, user_data_key):
    visible_action_properties = menu_helper.action_properties(
        context.userData[user_data_key]
    )
    for i in visible_action_properties:
        test.compare(i["enabled"], True)

@Then("this `|word|` matches '|word|' visual")
def step(context, user_data_key, visual_name):
    snooze(5)
    test.vpWithObject(f"VP_{visual_name}_visual", context.userData[f"_{user_data_key}"])

@When("the user select the Option for - Menu  '|any|' '|any|'")
def step_click_menu_options(context,Menu_bar_Option,Menu_Option):
    activateItem(waitForObjectItem(names.mainDialog_main_menu_QMenuBar, Menu_bar_Option))
    activateItem(waitForObjectItem(getattr(names, f'mainDialog_{Menu_bar_Option.lower()}_menu_QMenu'), Menu_Option))
    snooze(1)


@When("the user click and verify the Option for - Menu '|any|' '|any|'")
def step_click_menu_options(context, Menu_bar_Option, Menu_Option):
    # Check if the dock widget exists, if it does, exit without clicking the menu
    try:
        waitForObject(names.mainDialog_colortable_dock_QDockWidget, 2000)
        return  # Exit the function early since dock exists
    except LookupError:
        # If the dock is not found, proceed with clicking the menu options
        activateItem(waitForObjectItem(names.mainDialog_main_menu_QMenuBar, Menu_bar_Option))

        # Get the submenu object properly using waitForObject
        menu = waitForObject(getattr(names, f'mainDialog_{Menu_bar_Option.lower()}_menu_QMenu'))

        # Check if the menu is visible, if not, click again
        if not menu.visible:
            activateItem(waitForObjectItem(names.mainDialog_main_menu_QMenuBar, Menu_bar_Option))

        # Activate the desired submenu option
        activateItem(waitForObjectItem(menu, Menu_Option))




@When("the user select the Option for-Menu  '|any|' '|any|' '|any|' '|any|'")
def step_click_menu_options(context, Menu_bar_Option, Menu_Option, Sub_Menu_Option="", Subsub_Menu_Option=""):
    try:
        # First level menu click (QMenuBar -> QMenu)
        activateItem(waitForObjectItem(names.mainDialog_main_menu_QMenuBar, Menu_bar_Option))
        print(f"Activated first-level menu: {Menu_bar_Option}")

        # Second level menu hover (if it's a QMenu, use mouseMove instead of activateItem)
        second_level_menu = (names.file_menu_menuImport_QMenu_2, Menu_Option)
        second_level_menu_object = waitForObject(second_level_menu)

        if isinstance(second_level_menu_object, QMenu):
            # Hover over the menu (mouseMove)
            mouseMove(waitForObjectItem(second_level_menu, Menu_Option))
            print(f"Hovered over second-level menu: {Menu_Option}")
        else:
            # If it's not a QMenu, it might be a QAction
            activateItem(waitForObjectItem(second_level_menu, Menu_Option))
            print(f"Activated second-level menu: {Menu_Option}")

        # Third level menu click if Sub_Menu_Option is provided
        if Sub_Menu_Option:
            third_level_menu = getattr(names, f"file_menu_{Menu_Option.lower()}_QMenu")
            third_level_menu_object = waitForObject(third_level_menu)

            if isinstance(third_level_menu_object, QMenu):
                mouseMove(waitForObjectItem(third_level_menu, Sub_Menu_Option))
                print(f"Hovered over third-level menu: {Sub_Menu_Option}")
            elif isinstance(third_level_menu_object, QAction):
                activateItem(waitForObjectItem(third_level_menu, Sub_Menu_Option))
                print(f"Activated third-level menu: {Sub_Menu_Option}")
            else:
                print(f"Third-level menu not found: {Sub_Menu_Option}")

        # Fourth level menu click if Subsub_Menu_Option is provided
        if Subsub_Menu_Option:
            fourth_level_menu = getattr(names, f"menuImport_{Sub_Menu_Option.replace(' ', '_').upper()}_QMenu")
            fourth_level_menu_object = waitForObject(fourth_level_menu)

            if isinstance(fourth_level_menu_object, QMenu):
                mouseMove(waitForObjectItem(fourth_level_menu, Subsub_Menu_Option))
                print(f"Hovered over fourth-level menu: {Subsub_Menu_Option}")
            elif isinstance(fourth_level_menu_object, QAction):
                activateItem(waitForObjectItem(fourth_level_menu, Subsub_Menu_Option))
                print(f"Activated fourth-level menu: {Subsub_Menu_Option}")
            else:
                print(f"Fourth-level menu not found: {Subsub_Menu_Option}")

    except LookupError as e:
        print(f"LookupError: {e}")

@When("the user selects a '|any|' to import for GA")
def step(context,file_name):
    from pathlib import Path
    mouseClick(waitForObject(names.fileNameEdit_QLineEdit))
    test_file = Path(__file__).resolve().parents[1] /"shared"/"testdata"/"Upload files"/file_name
    type(waitForObject(names.fileNameEdit_QLineEdit), f"{test_file}")
    clickButton(waitForObject(names.qFileDialog_Open_QPushButton))
