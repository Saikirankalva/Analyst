import names

@When("the user Pick colour")
def step(context):
    if object.exists(names.points_group_Colour_widget_spinbox_QPushButton):
        clickButton(waitForObject(names.points_group_Colour_widget_spinbox_QPushButton))
    elif object.exists(names.points_group_Colour_widget_spinbox_QPushButton):
        clickButton(waitForObject(names.points_group_Colour_widget_spinbox_QPushButton)) 
    elif object.exists(names.curve_group_Colour_widget_spinbox_QPushButton):
        clickButton(waitForObject(names.curve_group_Colour_widget_spinbox_QPushButton))
    elif object.exists(names.surface_group_Colour_widget_spinbox_QPushButton):
        clickButton(waitForObject(names.surface_group_Colour_widget_spinbox_QPushButton))
    else:
        raise LookupError("No colour button found to click.")

    mouseClick(waitForObject(names.basic_colors_QWellArray), 180, 126, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.select_Color_OK_QPushButton))

@When("the user changes the Node symbol to '|any|' '|any|'")
def step(context, symbol, combobox_name):
    # Determine which combo box to use based on the combobox_name
    if combobox_name == "points_group":
        combobox = waitForObject(names.points_group_Node_symbol_widget_combobox_QComboBox)
    elif combobox_name == "curve_group":
        combobox = waitForObject(names.curve_group_Node_symbol_widget_combobox_QComboBox)
    else:
        raise ValueError("Invalid combobox name provided")
    
    # Click to open the combo box dropdown
    mouseClick(combobox, 40, 10, Qt.NoModifier, Qt.LeftButton)
    
    # Select the desired symbol from the combo box
    mouseClick(waitForObjectItem(combobox, symbol), 30, 5, Qt.NoModifier, Qt.LeftButton)


@When("the user change the node size to '|any|'")
def step(context, Node_size):
    mouseClick(waitForObject(names.params_scroll_area_params_scroll_area_widget_QWidget))
    
    if object.exists(names.curve_group_Node_size_widget_spinbox_QSpinBox):
        edit_Node_Size_value = names.curve_group_Node_size_widget_spinbox_QSpinBox
    elif object.exists(names.points_group_qt_spinbox_lineedit_QLineEdit):
        edit_Node_Size_value = names.points_group_qt_spinbox_lineedit_QLineEdit
    else:
        raise Exception("Neither spinbox nor line edit exists.")
    
    mouseClick(edit_Node_Size_value)
    type(edit_Node_Size_value, "<Ctrl+A>")
    type(edit_Node_Size_value, "<Backspace>")
    type(edit_Node_Size_value, str(Node_size))
    
@When("the user uncheck or check Pseudosections on Visual Parameters")
def step(context):
    sendEvent("QMouseEvent", waitForObject(names.mode_stack_dock_keys_view_QTreeView), QEvent.MouseButtonPress, 21, 133, Qt.LeftButton, 1, 67108864)
    sendEvent("QMouseEvent", waitForObject(names.mode_stack_dock_keys_view_QTreeView), QEvent.MouseButtonRelease, 21, 133, Qt.LeftButton, 0, 67108864)
    clickButton(waitForObject(names.dCIP_group_Pseudo_section_widget_checkbox_QCheckBox))

@When("the user click on Direction 'All' button on Pseudo sections")
def step(context):
    sendEvent("QMouseEvent", waitForObject(names.tree_dock_filter_widget_InSight_ITreeView), QEvent.MouseButtonPress, 5, 203, Qt.LeftButton, 1, 67108864)
    sendEvent("QMouseEvent", waitForObject(names.tree_dock_filter_widget_InSight_ITreeView), QEvent.MouseButtonRelease, 5, 203, Qt.LeftButton, 0, 67108864)
    clickButton(waitForObject(names.dCIP_group_All_QRadioButton))

@When("the user click on Direction 'Up-line Potentials' button on Pseudo sections")
def step(context):
    sendEvent("QMouseEvent", waitForObject(names.tree_dock_filter_widget_InSight_ITreeView), QEvent.MouseButtonPress, 15, 137, Qt.LeftButton, 1, 67108864)
    sendEvent("QMouseEvent", waitForObject(names.tree_dock_filter_widget_InSight_ITreeView), QEvent.MouseButtonRelease, 15, 137, Qt.LeftButton, 0, 67108864)
    clickButton(waitForObject(names.dCIP_group_Up_line_Potentials_QRadioButton))

@When("the user click on Direction 'Down-line Potentials' button on Pseudo sections")
def step(context):
    sendEvent("QMouseEvent", waitForObject(names.tree_dock_filter_widget_InSight_ITreeView), QEvent.MouseButtonPress, 31, 141, Qt.LeftButton, 1, 67108864)
    sendEvent("QMouseEvent", waitForObject(names.tree_dock_filter_widget_InSight_ITreeView), QEvent.MouseButtonRelease, 31, 141, Qt.LeftButton, 0, 67108864)
    clickButton(waitForObject(names.dCIP_group_Down_line_Potentials_QRadioButton))

@When("the user Ignore on '|any|'")
def step_click_button(context, button_name):
    match button_name:
        case "Ignore_A":
            # Click on 'Ignore_A' Radio Button
            sendEvent("QMouseEvent", waitForObject(names.tree_dock_filter_widget_InSight_ITreeView), QEvent.MouseButtonPress, 21, 138, Qt.LeftButton, 1, 67108864)
            sendEvent("QMouseEvent", waitForObject(names.tree_dock_filter_widget_InSight_ITreeView), QEvent.MouseButtonRelease, 21, 138, Qt.LeftButton, 0, 67108864)
            clickButton(waitForObject(names.dCIP_group_A_QRadioButton))
        
        case "Ignore_B":
            # Click on 'Ignore_B' Radio Button
            clickButton(waitForObject(names.dCIP_group_B_QRadioButton))

        case "None":
            # Click on 'None' Radio Button
            clickButton(waitForObject(names.dCIP_group_None_QRadioButton))
        
        case _:
            raise ValueError(f"Unknown button name: {button_name}")