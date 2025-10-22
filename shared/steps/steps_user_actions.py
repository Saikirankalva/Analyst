import names
from squish import *
import identifiers_helper
class U_min_data:
    def __init__(self):
        self.U_min = None

class U_max_data:
    def __init__(self):
        self.U_max = None

class V_min_data:
    def __init__(self):
        self.V_min = None

class V_max_data:
    def __init__(self):
        self.V_max = None

class Z_min_data:
    def __init__(self):
        self.Z_min = None

class Z_max_data:
    def __init__(self):
        self.Z_max = None
        
@When("the user click on '|any|' checkbox")
def step(context, checkbox_name):
    from identifiers_helper import CHECKBOX_MAPPING, OCTREE_CHECKBOX_MAPPING, SECTIONS_CHECKBOX_MAPPING
    checkbox_mappings = [CHECKBOX_MAPPING, OCTREE_CHECKBOX_MAPPING, SECTIONS_CHECKBOX_MAPPING]
    
    if checkbox_name == "all":
        clickButton(waitForObject(names.block_Model_group_Show_cage_widget_checkbox_QCheckBox))
        clickButton(waitForObject(names.block_Model_group_Show_grid_widget_checkbox_QCheckBox))
        clickButton(waitForObject(names.block_Model_group_Show_axis_widget_checkbox_QCheckBox))
        clickButton(waitForObject(names.block_Model_group_Smooth_widget_checkbox_QCheckBox))
        return
    elif checkbox_name == "oall":
        clickButton(waitForObject(names.octree_Grid_group_Show_cage_widget_checkbox_QCheckBox))
        clickButton(waitForObject(names.octree_Grid_group_Show_grid_widget_checkbox_QCheckBox))
        clickButton(waitForObject(names.octree_Grid_group_Show_axis_widget_checkbox_QCheckBox))
        clickButton(waitForObject(names.octree_Grid_group_Smooth_widget_checkbox_QCheckBox))
        return
    elif checkbox_name == "UVZ_Sections":
        mouseClick(waitForObject(names.sections_group_U_Section_enable_checkbox_QCheckBox))
        mouseClick(waitForObject(names.sections_group_V_Section_enable_checkbox_QCheckBox))   
        mouseClick(waitForObject(names.sections_group_Z_Section_enable_checkbox_QCheckBox))
        return
    
    for mapping in checkbox_mappings:
        waitForObjectExists(names.params_scroll_area_Sections_group_QGroupBox)
        if checkbox_name in mapping:
            checkbox_element = waitForObject(mapping[checkbox_name])
            mouseClick(checkbox_element)
            return
    raise ValueError(f"Unknown checkbox name: {checkbox_name}")

def scroll_to_element_exists_fast(target_object):
    """
    Quickly scrolls the 'params_scroll_area_QScrollBar_2' to locate an object.
    Returns True if located, False otherwise.
    """
    scroll_bar = waitForObject(names.params_scroll_area_QScrollBar_2)
    min_val = scroll_bar.minimum
    max_val = scroll_bar.maximum

    # Scroll to middle first (fast approximation)
    center_val = (min_val + max_val) // 2
    scrollTo(scroll_bar, center_val)
    snooze(0.2)

    # Check immediately
    try:
        obj = waitForObject(target_object)
        test.log(f"Object {target_object} located at center scroll position.")
        return True
    except LookupError:
        # If not found, try top and bottom directly
        for pos in [min_val, max_val]:
            scrollTo(scroll_bar, pos)
            snooze(0.2)
            try:
                obj = waitForObject(target_object)
                test.log(f"Object {target_object} located at scroll position {pos}.")
                return True
            except LookupError:
                continue

    test.warning(f"Object {target_object} could not be located.")
    return False

@When("the user click on '|any|'")
def step_click_element(context, action_description):
    from identifiers_helper import VISUALPARAMETERS_MAPPING
    # scroll_to_element_exists_fast(VISUALPARAMETERS_MAPPING.get(action_description))    
    waitForObjectExists(names.mainDialog_params_dock_QDockWidget)
    # Get the action details from the mapping
    action_details = VISUALPARAMETERS_MAPPING.get(action_description)
    
    if not action_details:
        raise ValueError(f"Action '{action_description}' is not recognized.")
    
    # Perform pre-actions if any
    if "pre_action" in action_details:
        if callable(action_details["pre_action"]):
            action_details["pre_action"]()
        elif isinstance(action_details["pre_action"], list):
            for pre_action in action_details["pre_action"]:
                pre_action()
    
    # Scroll if needed
    if "scroll" in action_details:
        scrollTo(waitForObject(names.params_scroll_area_QScrollBar), action_details["scroll"])
    
    # Perform the main action
    element = waitForObject(action_details["element"])
    if "action" in action_details:
        if callable(action_details["action"]):
            action_details["action"](element)
        elif "click_params" in action_details:
            clickButton(element, *action_details["click_params"])
    elif "toggle_attribute" in action_details:
        attr_name = action_details["toggle_attribute"]
        attr_value = getattr(element, attr_name)
        setattr(element, attr_name, not attr_value)    
    else:
        clickButton(element)
    
    # Perform post-actions if any
    if "post_action" in action_details:
        action_details["post_action"]()
    
    # Perform additional actions if any
    if "additional_action" in action_details:
        action_details["additional_action"]()

@When("the user select property from dropdown '|any|'")
def step_select_property(context, property_name):
    # Get the QComboBox object
    combo_box = waitForObject(names.coRendering_group_property_selector_widget_combobox_QComboBox)

    # Find the index of the mapped option
    index = combo_box.findText(property_name)
    if index == -1:
        raise ValueError(f"Option '{mapped_property_name}' not found in dropdown.")

    # Select the option
    combo_box.setCurrentIndex(index)
    
@When("the user toggle '|any|' on objects panel")
def step_handle_objects_panel(context, object_action):
    match object_action:
        case "distance to drillholes data":
            # Select Octree Mesh and its distance to drillholes
            mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Octree\\_Mesh"), -5, 13, Qt.NoModifier, Qt.LeftButton)
            mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Octree\\_Mesh.distance\\_to\\_drillholes"), 13, 14, Qt.NoModifier, Qt.LeftButton)

        case "Quick slicer":
            # Uncheck the Quick slicer from the objects panel
            mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Tools.Slicer.Quick slicer"), 9, 8, Qt.NoModifier, Qt.LeftButton)
        
        case "click on UBC_model":
            # Click on UBC_model from the objects panel
            mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.UBC\\_model (maginv3d)"), 3, 5, Qt.NoModifier, Qt.LeftButton)
        
        case "select Octree mesh":
            # Select Octree mesh from the objects panel
            mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Octree\\_Mesh"), 12, 7, Qt.NoModifier, Qt.LeftButton)
        
        case _:
            raise ValueError(f"Unknown object action: {object_action}") 
          
@When("the user selects '|any|' from Symbol")
def step_select_symbol(context, symbol):
    # Scroll if necessary
    scrollTo(names.params_scroll_area_QScrollBar_2, 800)

    # Define the known symbols
    known_symbols = ["3D arrow", "2D arrow", "Tablet"]
    if symbol not in known_symbols:
        raise ValueError(f"Symbol '{symbol}' is not recognized. Valid options are: {', '.join(known_symbols)}.")

    # Get the combo box object
    combo_box = waitForObject(names.orientation_group_symbol_cb_QComboBox)

    # Directly set the combo box value
    combo_box.setProperty("currentText", symbol)
    snooze(0.2)  # optional pause to let GUI update

    test.log(f"Symbol '{symbol}' selected in the combo box")
            
@When("the user sets the transparency to '|any|' for '|any|'")
def step_set_transparency_target(context, transparency, target):
    # Validate that the transparency is a numeric value between 0.0 and 1.0
    from identifiers_helper import TRANSPARENCY_TARGET_MAPPING
    try:
        transparency_value = float(transparency)
        if not (0.0 <= transparency_value <= 1.0):
            raise ValueError
    except ValueError:
        raise ValueError(f"Invalid transparency value '{transparency}'. It must be a number between 0.0 and 1.0.")
        snooze(0.5)
    # Retrieve the UI elements for the specified target
    ui_elements = TRANSPARENCY_TARGET_MAPPING.get(target)
    
    if not ui_elements:
        raise ValueError(f"Unknown target: {target}")

    # Click on the transparency input field for the specified target
    mousePress(waitForObject(ui_elements['spinbox_lineedit']), Qt.NoModifier, Qt.LeftButton)
    
    # Clear the existing value and type the new transparency value
    type(waitForObject(ui_elements['spinbox']), "<Ctrl+A>")
    type(waitForObject(ui_elements['spinbox']), "<Backspace>")
    type(waitForObject(ui_elements['spinbox']), transparency)
    # Press Enter to confirm the value
    type(waitForObject(ui_elements['spinbox']), "<Enter>")

@When("the user clicks on the '|any|' mapping button")
def step(context, mapping_type):
    from identifiers_helper import MAPPING_BUTTONS
    # Click on the tree view widget to focus
    # mouseClick(waitForObject(names.tree_dock_filter_widget_InSight_IObjectTreeView))
    # Retrieve the button name from the dictionary based on the provided mapping type
    button_to_click = MAPPING_BUTTONS.get(mapping_type)
    
    if not button_to_click:
        raise ValueError(f"Unknown mapping type: {mapping_type}")

    # Click the appropriate mapping button
    clickButton(waitForObject(button_to_click))
    
    # Special handling for CDF mapping with optional distribution selection
    if mapping_type == 'CDF':
        # Dictionary to map distribution types to their corresponding buttons
        mapping_button = {
            'Rayleigh': names.colortable_scroll_area_pct_range_radiobutton_QRadioButton_2
            # Add other distributions here if needed
        }
        
        # Retrieve the button name for the specified distribution
        mapping_button = MAPPING_BUTTONS.get(mapping_type)
        
        if not mapping_button:
            raise ValueError(f"Unknown distribution type: {mapping_type}")

        # Click the appropriate distribution button
        clickButton(waitForObject(mapping_button))
        clickButton(waitForObject(names.colortable_scroll_area_OK_QPushButton)) 
    
    # Click the OK button to confirm the action
    clickButton(waitForObject(names.colortable_scroll_area_OK_QPushButton)) 
    
@When("the user clicks on '|any|' on Spherical viewer")
def step_click_spherical_viewer(context, action_name):
    # Retrieve the button identifier from SPHERICAL_VIEWER_VIEWPORT_ELEMENTS dictionary
    button_identifier = identifiers_helper.SPHERICAL_VIEWER_VIEWPORT_ELEMENTS.get(action_name)
    
    if not button_identifier:
        raise ValueError(f"Action '{action_name}' not found in the mapping.")
    
    if action_name in ["Rotate east", "Rotate west", "Rotate north", "Rotate south"]:
        # Start video capture for rotation actions
        test.startVideoCapture()
        
        # Click the button multiple times for rotation actions
        for _ in range(5):
            clickButton(waitForObject(button_identifier))
        
        # Stop video capture after clicking
        test.stopVideoCapture()
    elif action_name == "Global view":
        # Click the button once for the Global view action
        clickButton(waitForObject(button_identifier))
    else:
        raise ValueError(f"Action '{action_name}' is not supported.")   
    
@When("the user click on action '|any|'")
def step(context, viewport_action):
    from identifiers_helper import VIEWPORT_ACTIONS
    if viewport_action in VIEWPORT_ACTIONS:
        snooze(1)
        obj = waitForObjectExists(VIEWPORT_ACTIONS[viewport_action])
        if obj:
            clickButton(obj)
        elif viewport_action == "map_change_background_colour":
            identifiers_helper.map_change_background_colour()
        elif viewport_action == "map_change_background_colour_to_black":
            identifiers_helper.map_change_background_colour_to_black() 
        else:
            print(f"Object associated with action '{viewport_action}' not found.")
    else:
        print(f"Action '{viewport_action}' not found.")
    
@When("the user click on log rotation and enter '|any|' on map viewport")
def map_log_rotation(context, angle):   
    clickButton(waitForObject(names.scrollAreaWidgetContents_map_view_settings_button_QPushButton))
    sendEvent("QMouseEvent", waitForObject(names.viewport2_Mapview_dock_scroll_area_qt_spinbox_lineedit_QLineEdit), QEvent.MouseButtonPress, 42, 10, Qt.LeftButton, 1, 0)
    type(waitForObject(names.viewport2_Mapview_dock_scroll_area_rotation_angle_value_QDoubleSpinBox), "<Ctrl+A>")
    type(waitForObject(names.viewport2_Mapview_dock_scroll_area_rotation_angle_value_QDoubleSpinBox), "<Backspace>")
    type(waitForObject(names.viewport2_Mapview_dock_scroll_area_rotation_angle_value_QDoubleSpinBox), angle)
    clickButton(waitForObject(names.viewport2_Mapview_dock_scroll_area_OK_QPushButton))  

@When("the user '|any|' in Orientation")
def step_handle_data_group(context, action_name):
    combo = waitForObject(names.orientation_group_data_group_selector_QComboBox)

    match action_name:
        case "select NONE from Data Group":
            combo.setProperty("currentText", "NONE")
            test.log("Selected 'NONE' from Data Group")

        case "select vec from Data Group":
            # scrollTo(waitForObject(names.params_scroll_area_QScrollBar_2), 912)  # keep scroll if needed
            combo.setProperty("currentText", "vec")
            test.log("Selected 'vec' from Data Group")

        case "click on Width checkbox":
            # Click on the Width checkbox
            mouseClick(waitForObject(names.orientation_group_width_lock_button_QPushButton))
        
        case _:
            raise ValueError(f"Unknown action name: {action_name}")    

@When("the user clicks on the Draw Arbitrary Section button")
def step_click_arbitrary_section(context):
    scrollTo(waitForObject(names.params_scroll_area_QScrollBar_2), 369)
    clickButton(waitForObject(names.arbitrary_Section_group_Draw_arbitrary_section_button_QPushButton))
    scrollTo(waitForObject(names.params_scroll_area_QScrollBar_2), 0)

@When("the user draw the arbitrary section")
def step_draw_arbitrary_section(context):
    mouseDrag(waitForObject(names.camera_dock_InSight_IQGLWidget), 561, 126, -83, 392, 1, Qt.LeftButton)
    clickButton(waitForObject(names.scrollAreaWidgetContents_btn_p_QPushButton))

@When("the user slice the block model in viewport")
def step_slice_blockmodel(context):
    viewport = waitForObject(names.camera_dock_InSight_IQGLWidget)

    # Start and end coordinates
    rect = viewport.geometry

    start_x = round(rect.width / 2)
    start_y = round(rect.height / 3)
    end_x   = round(rect.width / 2)
    end_y   = round(3 * rect.height / 4)
    

    test.log(f"Dragging from ({start_x},{start_y}) to ({end_x},{end_y})")

    # Optional: send mouse press event manually
    sendEvent("QMouseEvent", viewport, QEvent.MouseButtonPress, start_x, start_y, Qt.LeftButton, Qt.NoModifier, 0)
    snooze(0.2)

    # Optional: key press (if required by your workflow)
    keyPress("X")
    snooze(0.2)

    # Perform drag using mouseDrag with correct parameters
    # mouseDrag(object, start_x, start_y, dx, dy, modifier, button)
    mouseDrag(viewport, start_x, start_y, dx, dy, Qt.NoModifier, Qt.LeftButton)
    snooze(0.5)

    # Optional: release event if needed
    sendEvent("QMouseEvent", viewport, QEvent.MouseButtonRelease, end_x, end_y, Qt.LeftButton, Qt.NoModifier, 0)
    snooze(0.5)

    test.log("Arbitrary section drawn successfully.")
    doubleClick(waitForObject(names.scrollAreaWidgetContents_btn_west_QPushButton), 14, 12, Qt.NoModifier, Qt.LeftButton)
    
    keyRelease("x")

@When("the user clicks on '|any|'")
def step_click_object_on_viewport(context, object_type):
    match object_type:
        case "Block_model_object_from_mapviewport":
            # Select an object from the Block model
            mouseClick(waitForObject(names.camera_dock_InSight_IQGLWidget), 588, 265, Qt.NoModifier, Qt.LeftButton)
            snooze(5)
        case "Dcip_Object_from_viewport":
            # Click on DCIP Object with additional mouse events
            mouseClick(waitForObject(names.camera_dock_InSight_IQGLWidget), 789, 284, Qt.NoModifier, Qt.LeftButton)
        case "show_on_sections":
            clickButton(waitForObject(names.orientation_group_show_on_sections_cb_QCheckBox))
        case "Octree_Object_from_Viewport":
            mouseClick(waitForObject(names.camera_dock_InSight_IQGLWidget), 588, 265, Qt.NoModifier, Qt.LeftButton)
            snooze(5)
        case "Block_model_object_from_viewport":
            mouseClick(waitForObject(names.camera_dock_InSight_IQGLWidget), 567, 287, Qt.NoModifier, Qt.LeftButton)
   
        case _:
            raise ValueError(f"Unknown object type: {object_type}")

@When("the user is able to move along backwards")
def step_move_along_backwards(context):
    num_clicks = 3
    for _ in range(num_clicks):
        clickButton(waitForObject(names.position_group_Move_along_normal_left_button_QToolButton))

@When("the user click on move along button")
def step_move_along_forward(context):
    num_clicks = 6
    for _ in range(num_clicks):
        clickButton(waitForObject(names.arbitrary_Section_group_Move_along_normal_QSlider))

@When("the user clicks on '|any|' mapping and enters MIN '|any|' and MAX '|any|' and clicks OK")
def perform_mapping(context, mapping_type, min_value, max_value):
    """
    Perform a specific type of mapping by entering min and max values and clicking OK.
    
    Parameters:
    context -- The context object provided by the test framework.
    mapping_type -- The type of mapping to be performed (e.g., 'Linear', 'Logarithmic').
    min_value -- The minimum value to be entered.
    max_value -- The maximum value to be entered.
    """
    # Click on the tree view widget to focus
    # mouseClick(waitForObject(names.tree_dock_filter_widget_InSight_IObjectTreeView))

    # Select the appropriate mapping button based on the mapping_type
    if mapping_type == "Linear":
        clickButton(waitForObject(names.colortable_scroll_area_linear_transform_button_QPushButton_2))
    elif mapping_type == "Logarithmic":
        clickButton(waitForObject(names.colortable_scroll_area_log_transform_button_QPushButton))
    elif mapping_type == "EqualArea":
        clickButton(waitForObject(names.colortable_scroll_area_equal_area_transform_button_QPushButton))
    elif mapping_type == "CDF":
        clickButton(waitForObject(names.colortable_scroll_area_cdf_transform_button_QPushButton))
    else:
        raise ValueError(f"Unknown mapping type: {mapping_type}")
    
    
    # Handle value input based on mapping type
    if mapping_type in ["Linear", "Logarithmic", "EqualArea"]:
        # Wait for the mapping dialog to appear
        waitForObjectExists(names.colorTransformDialog_InSight_IColorTransformDialog)
        # Input the min value
        edit_min_value = waitForObject(names.stacked_range_edit_min_lineedit_QLineEdit)
        mouseClick(edit_min_value)
        type(edit_min_value, "<Ctrl+A>")
        type(edit_min_value, str(min_value))
        
        # Input the max value
        edit_max_value = waitForObject(names.stacked_range_edit_max_lineedit_QLineEdit)
        mouseClick(edit_max_value)
        type(edit_max_value, "<Ctrl+A>")
        type(edit_max_value, str(max_value))

        # Click the OK button to apply the transformation
        clickButton(waitForObject(names.colortable_scroll_area_OK_QPushButton)) 

    elif mapping_type == "CDF":
        waitForObjectExists(names.cDFTransformDialog_InSight_ICDFTransformDialog)
        # Input the min value
        edit_min_value = waitForObject(names.normal_dist_frame_average_lineedit_QLineEdit)
        mouseClick(edit_min_value)
        type(edit_min_value, "<Ctrl+A>")
        type(edit_min_value, str(min_value))
        
        # Input the max value
        edit_max_value = waitForObject(names.normal_dist_frame_stddev_lineedit_QLineEdit)
        mouseClick(edit_max_value)
        type(edit_max_value, "<Ctrl+A>")
        type(edit_max_value, str(max_value))
        # Click the OK button to apply the transformation
        clickButton(waitForObject(names.colortable_scroll_area_OK_QPushButton)) 

@When("the user clicks on CDF mapping and select Rayleigh distribution and click OK")
def step(context):
    # mouseClick(waitForObject(names.tree_dock_filter_widget_InSight_IObjectTreeView))
    # scrollTo(waitForObject(names.colortable_scroll_area_QScrollBar), "<End>")
    clickButton(waitForObject(names.colortable_scroll_area_cdf_transform_button_QPushButton))
    clickButton(waitForObject(names.colortable_scroll_area_pct_range_radiobutton_QRadioButton_2))
    clickButton(waitForObject(names.colortable_scroll_area_OK_QPushButton))
    # scrollTo(waitForObject(names.colortable_scroll_area_QScrollBar), "<Home>")
    
@When("the user enter the Rayleigh distribution '|any|' and click OK")
def step(context,Rayleigh_value):
    # mouseClick(waitForObject(names.tree_dock_filter_widget_InSight_IObjectTreeView))
    # scrollTo(waitForObject(names.colortable_scroll_area_QScrollBar), "<End>")
    clickButton(waitForObject(names.colortable_scroll_area_cdf_transform_button_QPushButton))
    clickButton(waitForObject(names.colortable_scroll_area_pct_range_radiobutton_QRadioButton_2))
    waitForObjectExists(names.cDFTransformDialog_InSight_ICDFTransformDialog)
    # Clear the rayleigh_value field
    edit_Rayleigh_value = waitForObject(names.rayleigh_frame_sigma_lineedit_QLineEdit_2)
    mouseClick(edit_Rayleigh_value)
    while edit_Rayleigh_value.text != "":
        type(edit_Rayleigh_value, "<Backspace>")
    type(edit_Rayleigh_value, str(Rayleigh_value))
    clickButton(waitForObject(names.colortable_scroll_area_OK_QPushButton))
    # scrollTo(waitForObject(names.colortable_scroll_area_QScrollBar), "<Home>") 

class ContributionData:
    def __init__(self):
        self.contribution = None
        self.property = None    
@When("the user enters the contribution percentage '|any|' of '|any|'")
def step_enter_contribution(context, contribution, property):
    mouseClick(waitForObject(names.coRendering_group_qt_spinbox_lineedit_QLineEdit), 13, 14, Qt.NoModifier, Qt.LeftButton)
    type(waitForObject(names.coRendering_group_QDoubleSpinBox), "<Ctrl+A>")
    type(waitForObject(names.coRendering_group_QDoubleSpinBox), "<Backspace>")
    for digit in contribution:
        type(waitForObject(names.coRendering_group_QDoubleSpinBox), "<NumPad{}>".format(digit))

    # Ensure userData is initialized correctly
    if not hasattr(context, 'userData'):
        print("Initializing context.userData")
        context.userData = {}
    elif context.userData is None:
        print("context.userData is None, reinitializing")
        context.userData = {}
    else:
        print("context.userData exists: ", context.userData)

    contribution_data = ContributionData()
    contribution_data.contribution = contribution
    contribution_data.property = property
    context.userData['contribution_data'] = contribution_data
    print("Updated context.userData: ", context.userData)

#These classes have an __init__ method that initializes an instance variable when an object is created.
#After defining U_section_data, V_section_data, and Z_section_data,Python known what are those and I am no longer getting the NameError.
#These classes (U_section_data, V_section_data, Z_section_data) are used to store the values of U_section, V_section, and Z_Section respectively.
#The __init__ method is a special method in Python classes that is automatically called when an object of the class is created. It is used to initialize the attributes of the class.
#In this case, the __init__ method is used to initialize the U_section, V_section, and Z_section attributes of the classes to None. 
class U_section_data:
    def __init__(self):
        self.U_section = None

class V_section_data:
    def __init__(self):
        self.V_section = None

class Z_section_data:
    def __init__(self):
        self.Z_section = None

@When("the user enter Value for '|any|' '|any|' and '|any|'")
def step_uvz_sections(context, U_section, V_section, Z_Section):
    if not hasattr(context, 'userData') or context.userData is None:
        print("Initializing context.userData")
        context.userData = {}
    else:
        print("context.userData already initialized: ", context.userData)

    # Set value for U_section
    mouseClick(waitForObject(names.sections_group_qt_spinbox_lineedit_QLineEdit), 14, 12, Qt.NoModifier, Qt.LeftButton)
    type(waitForObject(names.sections_group_QDoubleSpinBox), "<Ctrl+A>")
    type(waitForObject(names.sections_group_QDoubleSpinBox), "<Backspace>")
    for digit in U_section:
        type(waitForObject(names.sections_group_QDoubleSpinBox), "<NumPad{}>".format(digit))
    u_section_data = U_section_data()
    u_section_data.U_section = U_section
    context.userData['U_section_data'] = u_section_data
    print("Updated context.userData with U_section_data: ", context.userData)

    # Set value for V_section
    mouseClick(waitForObject(names.sections_group_qt_spinbox_lineedit_QLineEdit_2), 23, 12, Qt.NoModifier, Qt.LeftButton)
    type(waitForObject(names.sections_group_QDoubleSpinBox_2), "<Ctrl+A>")
    type(waitForObject(names.sections_group_QDoubleSpinBox_2), "<Backspace>")
    for digit in V_section:
        type(waitForObject(names.sections_group_QDoubleSpinBox_2), "<NumPad{}>".format(digit))
    v_section_data = V_section_data()
    v_section_data.V_section = V_section
    context.userData['V_section_data'] = v_section_data
    print("Updated context.userData with V_section_data: ", context.userData)

    # Set value for Z_section
    mouseClick(waitForObject(names.sections_group_qt_spinbox_lineedit_QLineEdit_3), 16, 15, Qt.NoModifier, Qt.LeftButton)
    type(waitForObject(names.sections_group_QDoubleSpinBox_3), "<Ctrl+A>")
    type(waitForObject(names.sections_group_QDoubleSpinBox_3), "<Backspace>")
    for digit in Z_Section:
        type(waitForObject(names.sections_group_QDoubleSpinBox_3), "<NumPad{}>".format(digit))
    z_section_data = Z_section_data()
    z_section_data.Z_section = Z_Section
    context.userData['Z_section_data'] = z_section_data
    print("Updated context.userData with Z_section_data: ", context.userData)

class dip_data:
    def __init__(self):
        self.dip = None
class Strike_data:
    def __init__(self):
        self.strike = None        
        
@When("the user enter the '|any|' Value")
def step_enter_dip_value(context,dip):
    # Ensure context.userData exists
    if not hasattr(context, "userData") or context.userData is None:
        context.userData = {}

    # Focus and clear the spinbox
    mouseClick(waitForObject(names.arbitrary_Section_group_qt_spinbox_lineedit_QLineEdit), 37, 12, Qt.NoModifier, Qt.LeftButton)
    type(waitForObject(names.arbitrary_Section_group_qt_spinbox_lineedit_QLineEdit), "<Ctrl+A>")
    type(waitForObject(names.arbitrary_Section_group_qt_spinbox_lineedit_QLineEdit), "<Backspace>")

    # Type the dip value digit by digit
    dip_data_obj = dip_data()
    for digit in str(dip):
        type(waitForObject(names.arbitrary_Section_group_qt_spinbox_lineedit_QLineEdit), "<NumPad{}>".format(digit))

    # Store the value in context
    dip_data_obj.dip = dip
    context.userData['dip_data'] = dip_data_obj

    snooze(2)
    type(waitForObject(names.arbitrary_Section_group_qt_spinbox_lineedit_QLineEdit), "<Enter>")      
        
@When("the user enter '|any|' '|any|'")
def step_enter_dip_and_strike(context, dip, Strike):
    mouseClick(waitForObject(names.arbitrary_Section_group_qt_spinbox_lineedit_QLineEdit), 37, 12, Qt.NoModifier, Qt.LeftButton)
    type(waitForObject(names.arbitrary_Section_group_qt_spinbox_lineedit_QLineEdit), "<Ctrl+A>")
    type(waitForObject(names.arbitrary_Section_group_qt_spinbox_lineedit_QLineEdit), "<Backspace>")
    
    dip_data_obj = dip_data()
    for digit in str(dip):
        type(waitForObject(names.arbitrary_Section_group_qt_spinbox_lineedit_QLineEdit), "<NumPad{}>".format(digit))
    
    dip_data_obj.dip = dip
    context.userData['dip_data'] = dip_data_obj
    snooze(2)
    type(waitForObject(names.arbitrary_Section_group_qt_spinbox_lineedit_QLineEdit), "<Enter>")
    
    mouseClick(waitForObject(names.arbitrary_Section_group_qt_spinbox_lineedit_QLineEdit), 37, 12, Qt.NoModifier, Qt.LeftButton)
    type(waitForObject(names.arbitrary_Section_group_qt_spinbox_lineedit_QLineEdit_2), "<Ctrl+A>")
    type(waitForObject(names.arbitrary_Section_group_qt_spinbox_lineedit_QLineEdit_2), "<Backspace>")
    
    Strike_data_obj = Strike_data()
    for digit in str(Strike):
        type(waitForObject(names.arbitrary_Section_group_qt_spinbox_lineedit_QLineEdit_2), "<NumPad{}>".format(digit))
    
    Strike_data_obj.Strike = Strike
    context.userData['Strike_data'] = Strike_data_obj
    snooze(3)
    type(waitForObject(names.arbitrary_Section_group_qt_spinbox_lineedit_QLineEdit_2), "<Enter>")
        
@When("the user enter min and max '|any|' '|any|' , '|any|' '|any|' and '|any|' '|any|")
def step_enter_uvzmin_and_uvzmax_values(context, U_min, U_max, V_min, V_max, Z_min, Z_max):
    # Ensure context.userData exists
    if not hasattr(context, 'userData') or context.userData is None:
        context.userData = {}

    # Wait for the scrollbar
    scroll_bar = waitForObject(names.params_scroll_area_QScrollBar_2)

    # Get scrollbar range and scroll to centre
    min_val = scroll_bar.minimum
    max_val = scroll_bar.maximum
    center_val = (min_val + max_val) // 2
    scrollTo(scroll_bar, center_val)
    snooze(0.5)

    # ----------------------- U MIN -----------------------
    mouseClick(waitForObjectExists(names.volume_group_qt_spinbox_lineedit_QLineEdit), 20, 11, Qt.NoModifier, Qt.LeftButton)
    type(waitForObjectExists(names.volume_group_qt_spinbox_lineedit_QLineEdit), "<Ctrl+A>")
    type(waitForObjectExists(names.volume_group_qt_spinbox_lineedit_QLineEdit), "<Backspace>")
    for digit in str(U_min):
        type(waitForObjectExists(names.volume_group_qt_spinbox_lineedit_QLineEdit), "<NumPad{}>".format(digit))
    context.userData['U_min_data'] = U_min
    type(waitForObject(names.volume_group_qt_spinbox_lineedit_QLineEdit), "<Enter>")
    snooze(0.5)

    # ----------------------- U MAX -----------------------
    scrollTo(scroll_bar, center_val)
    mouseClick(waitForObjectExists(names.volume_group_qt_spinbox_lineedit_QLineEdit_2), 0, 14, Qt.NoModifier, Qt.LeftButton)
    type(waitForObjectExists(names.volume_group_qt_spinbox_lineedit_QLineEdit_2), "<Ctrl+A>")
    type(waitForObjectExists(names.volume_group_qt_spinbox_lineedit_QLineEdit_2), "<Backspace>")
    for digit in str(U_max):
        type(waitForObject(names.volume_group_qt_spinbox_lineedit_QLineEdit_2), "<NumPad{}>".format(digit))
    context.userData['U_max_data'] = U_max
    type(waitForObject(names.volume_group_qt_spinbox_lineedit_QLineEdit_2), "<Enter>")
    snooze(0.5)

    # ----------------------- V MIN -----------------------
    scrollTo(scroll_bar, center_val)
    mouseClick(waitForObjectExists(names.volume_group_qt_spinbox_lineedit_QLineEdit_3), 20, 13, Qt.NoModifier, Qt.LeftButton)
    type(waitForObjectExists(names.volume_group_qt_spinbox_lineedit_QLineEdit_3), "<Ctrl+A>")
    type(waitForObjectExists(names.volume_group_qt_spinbox_lineedit_QLineEdit_3), "<Backspace>")
    for digit in str(V_min):
        type(waitForObjectExists(names.volume_group_qt_spinbox_lineedit_QLineEdit_3), "<NumPad{}>".format(digit))
    context.userData['V_min_data'] = V_min
    type(waitForObject(names.volume_group_qt_spinbox_lineedit_QLineEdit_3), "<Enter>")
    snooze(0.5)

    # ----------------------- V MAX -----------------------
    scrollTo(scroll_bar, center_val)
    mouseClick(waitForObjectExists(names.volume_group_qt_spinbox_lineedit_QLineEdit_4), 22, 18, Qt.NoModifier, Qt.LeftButton)
    type(waitForObjectExists(names.volume_group_qt_spinbox_lineedit_QLineEdit_4), "<Ctrl+A>")
    type(waitForObjectExists(names.volume_group_qt_spinbox_lineedit_QLineEdit_4), "<Backspace>")
    for digit in str(V_max):
        type(waitForObject(names.volume_group_qt_spinbox_lineedit_QLineEdit_4), "<NumPad{}>".format(digit))
    context.userData['V_max_data'] = V_max
    type(waitForObject(names.volume_group_qt_spinbox_lineedit_QLineEdit_4), "<Enter>")
    snooze(0.5)

    # ----------------------- Z MIN -----------------------
    scrollTo(scroll_bar, center_val)
    mouseClick(waitForObjectExists(names.volume_group_qt_spinbox_lineedit_QLineEdit_5), 11, 8, Qt.NoModifier, Qt.LeftButton)
    type(waitForObjectExists(names.volume_group_qt_spinbox_lineedit_QLineEdit_5), "<Ctrl+A>")
    type(waitForObjectExists(names.volume_group_qt_spinbox_lineedit_QLineEdit_5), "<Backspace>")
    for digit in str(Z_min):
        type(waitForObjectExists(names.volume_group_qt_spinbox_lineedit_QLineEdit_5), "<NumPad{}>".format(digit))
    context.userData['Z_min_data'] = Z_min
    type(waitForObject(names.volume_group_qt_spinbox_lineedit_QLineEdit_5), "<Enter>")
    snooze(0.5)

    # ----------------------- Z MAX -----------------------
    scrollTo(scroll_bar, center_val)
    mouseClick(waitForObjectExists(names.volume_group_qt_spinbox_lineedit_QLineEdit_6), 17, 15, Qt.NoModifier, Qt.LeftButton)
    type(waitForObjectExists(names.volume_group_qt_spinbox_lineedit_QLineEdit_6), "<Ctrl+A>")
    type(waitForObjectExists(names.volume_group_qt_spinbox_lineedit_QLineEdit_6), "<Backspace>")
    for digit in str(Z_max):
        type(waitForObjectExists(names.volume_group_qt_spinbox_lineedit_QLineEdit_6), "<NumPad{}>".format(digit))
    context.userData['Z_max_data'] = Z_max
    type(waitForObject(names.volume_group_qt_spinbox_lineedit_QLineEdit_6), "<Enter>")
    snooze(0.5)

    # ----------------------- LOGGING -----------------------
    test.log(f"Entered UVZ min/max values successfully: "
             f"U({U_min}-{U_max}), V({V_min}-{V_max}), Z({Z_min}-{Z_max})")

class Zmin_data:
    def __init__(self):
        self.Zmin = None
class Zmax_data:
    def __init__(self):
        self.Zmax = None          
@When("the user enter '|integer|' and '|integer|'")
def step_enter_zmin_and_zmax(context,Zmin,Zmax):
    scrollTo(waitForObject(names.params_scroll_area_QScrollBar_2), 35)
    mouseClick(waitForObject(names.volume_group_qt_spinbox_lineedit_QLineEdit_5), 11, 8, Qt.NoModifier, Qt.LeftButton)
    type(waitForObject(names.volume_group_QSpinBox_3), "<Ctrl+A>")
    type(waitForObject(names.volume_group_QSpinBox_3), "<Backspace>")

    Zmin_data_obj = Zmin_data() 
    for digit in str(Zmin):
        type(waitForObject(names.volume_group_QSpinBox_3), "<NumPad{}>".format(digit))

    Zmin_data_obj.Zmin = Zmin
    context.userData['Zmin_data'] = Zmin_data_obj
    snooze(0.5)
    type(waitForObject(names.volume_group_QSpinBox_3), "<Enter>")

    scrollTo(waitForObject(names.params_scroll_area_QScrollBar_2), 369)
    mouseClick(waitForObject(names.volume_group_qt_spinbox_lineedit_QLineEdit_6), 17, 15, Qt.NoModifier, Qt.LeftButton)
    type(waitForObject(names.volume_group_qt_spinbox_lineedit_QLineEdit_6), "<Ctrl+A>")
    type(waitForObject(names.volume_group_qt_spinbox_lineedit_QLineEdit_6), "<Backspace>")

    Zmax_data_obj = Zmax_data()  
    for digit in str(Zmax):
        type(waitForObject(names.volume_group_qt_spinbox_lineedit_QLineEdit_6), "<NumPad{}>".format(digit))

    Zmax_data_obj.Zmax = Zmax
    context.userData['Zmax_data'] = Zmax_data_obj
    snooze(0.5)
    type(waitForObject(names.volume_group_qt_spinbox_lineedit_QLineEdit_6), "<Enter>")

@When("the user '|any|' on Quick slicer")
def step_perform_action(context, action_name):
    match action_name:
        case "click on plane flip Checkbox":
            snooze(1)
            # Click on the plane flip checkbox
            clickButton(waitForObject(names.orientation_group_Orientation_normal_direction_check_QCheckBox))
        
        case "click on Slice checkbox":
            # Scroll to the slice checkbox and then click it
            # scrollTo(waitForObject(names.params_scroll_area_QScrollBar))
            # scrollTo(waitForObject(names.params_scroll_area_QScrollBar))
            clickButton(waitForObject(names.type_group_Slice_widget_checkbox_QCheckBox))
        
        case _:
            raise ValueError(f"Unknown action name: {action_name}")  

@When("the user enter position '|integer|' '|integer|' and '|integer|'")
def step_enter_xyz_values(context, X, Y, Z):
    clickButton(waitForObject(names.scrollAreaWidgetContents_btn_east_QPushButton))
    clickButton(waitForObject(names.scrollAreaWidgetContents_btn_p_QPushButton))
    clickButton(waitForObject(names.scrollAreaWidgetContents_btn_align_cam_with_plane_InSight_IAlignCamToClipBtn))
    mouseClick(waitForObject(names.position_group_qt_spinbox_lineedit_QLineEdit), 66, 9, Qt.NoModifier, Qt.LeftButton)
    type(waitForObject(names.position_group_Position_x_spinbox_QDoubleSpinBox), "<Ctrl+A>")
    type(waitForObject(names.position_group_Position_x_spinbox_QDoubleSpinBox), str(X))
    mouseClick(waitForObject(names.position_group_qt_spinbox_lineedit_QLineEdit_2), 83, 11, Qt.NoModifier, Qt.LeftButton)
    type(waitForObject(names.position_group_Position_Y_QDoubleSpinBox), "<Ctrl+A>")
    type(waitForObject(names.position_group_Position_Y_QDoubleSpinBox), str(Y))
    mouseClick(waitForObject(names.position_group_qt_spinbox_lineedit_QLineEdit_3), 75, 9, Qt.NoModifier, Qt.LeftButton)
    type(waitForObject(names.position_group_Position_Z_QDoubleSpinBox), "<Ctrl+A>")
    type(waitForObject(names.position_group_Position_Z_QDoubleSpinBox), str(Z))
    mouseClick(waitForObject(names.position_group_Move_along_normal_widget_label_QFrame), 72, 12, Qt.NoModifier, Qt.LeftButton)

@When("the user enter '|integer|' and '|integer|' for Quick slicer")
def step_enter_dip_direction(context, Dip, Direction):
    # scrollTo(waitForObject(names.params_scroll_area_QScrollBar), 64)
    mouseClick(waitForObject(names.orientation_group_qt_spinbox_lineedit_QLineEdit), 8, 10, Qt.NoModifier, Qt.LeftButton)
    type(waitForObject(names.orientation_group_Orientation_dip_spinbox_QDoubleSpinBox), "<Ctrl+A>")
    type(waitForObject(names.orientation_group_Orientation_dip_spinbox_QDoubleSpinBox), "<Backspace>")
    type(waitForObject(names.orientation_group_Orientation_dip_spinbox_QDoubleSpinBox), "<NumPad9>")
    type(waitForObject(names.orientation_group_Orientation_dip_spinbox_QDoubleSpinBox), "<NumPad0>")
    mouseClick(waitForObject(names.orientation_group_qt_spinbox_lineedit_QLineEdit_2), 10, 16, Qt.NoModifier, Qt.LeftButton)
    type(waitForObject(names.orientation_group_Orientation_dip_direction_spinbox_QDoubleSpinBox), "<Ctrl+A>")
    type(waitForObject(names.orientation_group_Orientation_dip_direction_spinbox_QDoubleSpinBox), "<NumPad1>")
    type(waitForObject(names.orientation_group_Orientation_dip_direction_spinbox_QDoubleSpinBox), "<NumPad8>")
    type(waitForObject(names.orientation_group_Orientation_dip_direction_spinbox_QDoubleSpinBox), "<NumPad0>")

class thickness_data:
    def __init__(self):
        self.thickness = None
@When("the user enter '|integer|' for Slice")
def step_enter_slice_thickness(context, thickness):
    mouseClick(waitForObject(names.type_group_qt_spinbox_lineedit_QLineEdit), 51, 7, Qt.NoModifier, Qt.LeftButton)
    type(waitForObject(names.type_group_Thickness_widget_spinbox_QDoubleSpinBox), "<Ctrl+A>")
    type(waitForObject(names.type_group_Thickness_widget_spinbox_QDoubleSpinBox), "<Backspace>")

    thickness_data_obj = thickness_data() 
    for digit in str(thickness):
        type(waitForObject(names.type_group_Thickness_widget_spinbox_QDoubleSpinBox), "<NumPad{}>".format(digit))

    thickness_data_obj.thickness = thickness
    context.userData['thickness_data'] = thickness_data_obj
    snooze(0.5)
    type(waitForObject(names.type_group_Thickness_widget_spinbox_QDoubleSpinBox), "<Enter>")

# Define your data classes at the top of the file
class Length_data:
    def __init__(self):
        self.Length = None          

class Width_data:
    def __init__(self):
        self.Width = None
@When("the user enter '|integer|' and '|integer|' for Orientation")
def step_enter_length_width_values(context, Length, Width):
    # Ensure context.userData exists
    if not hasattr(context, "userData") or context.userData is None:
        context.userData = {}

    # Enter Length directly into spinbox by name
    length_spinbox = waitForObject(names.orientation_group_size_spinbox_QSpinBox)
    length_spinbox.setProperty("value", int(Length))
    context.userData['Length_data'] = Length_data()
    context.userData['Length_data'].Lenght = int(Length)
    test.log(f"Entered Length: {Length}")

    # Enter Width directly into spinbox by name
    width_spinbox = waitForObject(names.orientation_group_width_spinbox_QSpinBox)
    width_spinbox.setProperty("value", int(Width))
    context.userData['Width_data'] = Width_data()
    context.userData['Width_data'].Width = int(Width)
    test.log(f"Entered Width: {Width}")     
    
@When("the user clicks on the '|any|' button")
def step(context, viewport_action):
    from identifiers_helper import MAPVIEWPORT_MAPPING
    if viewport_action in MAPVIEWPORT_MAPPING:
        obj = waitForObjectExists(MAPVIEWPORT_MAPPING[viewport_action])
        if obj:
            clickButton(obj)
        else:
            print(f"Object associated with action '{viewport_action}' not found.")
    else:
        print(f"Action '{viewport_action}' not found.")

@When("the user changes the vertical exaggeration value to '|any|' by typing")
def step(context, vertical_exaggeration_value):   

    field = waitForObject(names.scrollAreaWidgetContents_qt_spinbox_lineedit_QLineEdit_2)
    type(field, "<Ctrl+A>")
    type(field, "<Backspace>")
    type(field, vertical_exaggeration_value)
    type(field, "<Return>") 
    snooze(2)

@When("the user changes the vertical exaggeration value to 1.5 using buttons")
def step(context):
    
    for _ in range(10):  # Change the occurrence count as needed
        clickButton(waitForObject(names.scrollAreaWidgetContents_v_exag_btn_inc_QPushButton))
    snooze(2)
    
@When("the user changes the vertical exaggeration value to 0.5 using buttons")
def step(context):
    
    for _ in range(10): # Change the occurance count as needed
        clickButton(waitForObject(names.scrollAreaWidgetContents_v_exag_btn_dec_QPushButton))
    snooze(2)
    
@When("the user zooms in using mouse scroll")
def step(context):
    
    viewport_obj = waitForObject(names.camera_dock_InSight_IQGLWidget)
    # Calculate the center of the Viewport panel
    center_x = viewport_obj.width // 2
    center_y = viewport_obj.height // 2
    
    for _ in range(2): 
        sendEvent("QWheelEvent", viewport_obj, center_x, center_y, 0, 0, Qt.Vertical)
    
@When("user enter '|any|' and '|any|'")
def step(context, Email, Password):
    from identifiers_helper import CREDENTIALS_GI
    email = CREDENTIALS_GI.get(Email, "")  # Default to empty string if not found
    password = CREDENTIALS_GI.get(Password, "")  # Default to empty string if not found
    
    # Interact with the UI
    mouseClick(waitForObject(names.iCredentialsDialog_username_input_QLineEdit))
    type(waitForObject(names.iCredentialsDialog_username_input_QLineEdit), "<Ctrl+A>")
    type(waitForObject(names.iCredentialsDialog_username_input_QLineEdit), "<Backspace>")
    type(waitForObject(names.iCredentialsDialog_username_input_QLineEdit), email)  # Use the 'email' variable
    
    mouseClick(waitForObject(names.iCredentialsDialog_password_input_QLineEdit))
    type(waitForObject(names.iCredentialsDialog_password_input_QLineEdit), password)  # Use the 'password' variable

@When("click on Ok button for geoscience Integrator credentials screen")
def step(context):
    clickButton(waitForObject(names.iCredentialsDialog_ok_btn_QPushButton))
    snooze(5)
    
@When("user select '|any|' server for GI")
def step(context, Option):
    DEV = "https://gidev"
    Release="https://girelease"
    # Get the QComboBox object
    combo_box = waitForObject(names.iCredentialsDialog_urls_cb_QComboBox)

    # Click on the combo box to activate it
    mouseClick(combo_box)

    if Option == "Dev":  # Ensure this comparison is case-sensitive if needed
        # Clear existing text
        type(combo_box, "<Ctrl+A>")
        type(combo_box, "<Backspace>")
        # Type the desired server URL
        type(combo_box, DEV)
    elif Option == "Release":  # Ensure this comparison is case-sensitive if needed
        # Clear existing text
        type(combo_box, "<Ctrl+A>")
        type(combo_box, "<Backspace>")
        # Type the desired server URL
        type(combo_box, Release) 
    
    else:
        raise ValueError(f"Option '{Option}' not found in the combo box")


@When("the user deletes the existing query")
def step(context):
    sendEvent("QWheelEvent", waitForObject(names.tree_dock_filter_widget_InSight_IObjectTreeView))

@When("user select '|any|' from drop down")
def step(context, Project):
    snooze(2)
    waitForObjectExists(names.projects_gb_projects_cb_QComboBox)
    # Get the QComboBox object
    combo_box = waitForObject(names.projects_gb_projects_cb_QComboBox)
    # Find the index of the option
    index = combo_box.findText(Project)
    # Select the option
    combo_box.setCurrentIndex(index)

@When("user click on Load button for geoscience Integrator credentials screen")
def step(context):
    clickButton(waitForObject(names.projects_gb_projects_ok_btn_QPushButton))
    snooze(6)
    
@When("user expands the '|any|' theme under object tree")
def step(context, theme_name):
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Project\\_For\\_Analyst"))
    doubleClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, f"Workspace.Project\\_For\\_Analyst.{theme_name}"))
    
@When("user expands the '|any|' '|any|' theme under object tree for sub-theme")
def step(context, theme, sub_theme):
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Project\\_For\\_Analyst"))
    doubleClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, f"Workspace.Project\\_For\\_Analyst.{theme}")) 
    doubleClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, f"Workspace.Project\\_For\\_Analyst.{theme}.{sub_theme}"))    
    
@When("user expands the '|any|''|any|''|any|' theme under object tree for sub-sub-theme")
def step(context, theme, sub_theme, sub_sub_theme):
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Project\\_For\\_Analyst"))
    doubleClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, f"Workspace.Project\\_For\\_Analyst.{theme}")) 
    doubleClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, f"Workspace.Project\\_For\\_Analyst.{theme}.{sub_theme}")) 
    doubleClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, f"Workspace.Project\\_For\\_Analyst.{theme}.{sub_theme}.{sub_sub_theme}"))    

@When("user clicks on the dataset '|any|' under object tree")
def step(context, Option):
    if Option == 'Drillholes and wells':
        mouseClick(waitForObject(names.drillholes_wells_DS_DH_parent_QModelIndex_2))
        snooze(5)
    elif Option == 'Samples':
        mouseClick(waitForObject(names.samples_Samples_Dataset_QModelIndex_2))
    elif Option == 'Mobile equipment':
        mouseClick(waitForObject(names.mobile_equipment_MObile_Dataset_QModelIndex))
    elif Option == 'Points':    
        mouseClick(waitForObject(names.points_Points_Dataset_QModelIndex_2))
    elif Option == 'Grids':    
        mouseClick(waitForObject(names.grids_Grids_Dataset_QModelIndex_2))
    elif Option == 'Airborne':    
        mouseClick(waitForObject(names.airborne_geophysics_Airbone_QModelIndex))
    elif Option == 'Borehole':    
        mouseClick(waitForObject(names.borehole_geophysics_Borehole_Geophysics_QModelIndex_2))
    elif Option == 'Ground':    
        mouseClick(waitForObject(names.ground_geophysics_Ground_Geophysics_QModelIndex_2))
    elif Option == 'Targets':    
        mouseClick(waitForObject(names.targets_Target_Dataset_QModelIndex_2))                           
    elif Option == 'Anomalies':    
        mouseClick(waitForObject(names.anomalies_Anomalies_Dataset_QModelIndex_2))       
    elif Option == 'Observation':    
        mouseClick(waitForObject(names.observation_points_Observe_Dataset_QModelIndex_2))   
    elif Option == 'Blasting':    
        mouseClick(waitForObject(names.blasting_Blasting_DS_QModelIndex_2))                           
    elif Option == 'Incidents':    
        mouseClick(waitForObject(names.incidents_Incidents_DS_QModelIndex_2))       
    elif Option == 'Microseismic':    
        mouseClick(waitForObject(names.microseismic_Events_DS_QModelIndex or names.microseismic_Sensors_DS_QModelIndex ))      
    elif Option == 'Fixed dataset':
        mouseClick(waitForObject(names.fixed_plant_activity_Fixed_dataset_QModelIndex_2))
    elif Option == 'GDeform':
        mouseClick(waitForObject(names.ground_deformation_GDeform_Dataset_QModelIndex))
    elif Option == 'Stress':
        mouseClick(waitForObject(names.stress_Stress_DS_QModelIndex_2))
    elif Option == 'Ventilation':
        mouseClick(waitForObject(names.ventilation_Ventilation_Dataset_QModelIndex))
    elif Option == 'Gas_monitoring':
        mouseClick(waitForObject(names.gas_monitoring_GasMon_DS_QModelIndex_2))
    elif Option == 'Production_area':
        mouseClick(waitForObject(names.production_area_Prodarea_Dataset_QModelIndex))                    
    
@When("the user scrolls down to the end of the Geoscience Integrator panel")
def step(context):
    scroll_bar = waitForObject(names.geoscienceINTEGRATOR_dock_QScrollBar)
    scroll_bar.setValue(scroll_bar.maximum)

@When("the user scrolls down to the end of the Geoscience Integrator panel for Fusion models theme")
def step(context):
    scroll_bar = waitForObject(names.geoscienceINTEGRATOR_dock_QScrollBar_FM)
    scroll_bar.setValue(scroll_bar.maximum)
    
@When("the user scrolls down to the middle of the Geoscience Integrator panel")
def step(context):
    scroll_bar = waitForObject(names.geoscienceINTEGRATOR_dock_QScrollBar_DH)
    scroll_bar.setValue(scroll_bar.maximum // 2)
    snooze(1)  
    
@When("the user scrolls down to the middle of the Geoscience Integrator panel for GDeformation")
def step(context):
    scroll_bar = waitForObject(names.geoscienceINTEGRATOR_dock_QScrollBar_DH)
    scroll_bar.setValue(scroll_bar.maximum // 2)
    snooze(1)        
    
@When("the user scrolls down to the middle of the Geoscience Integrator panel for Fusion models theme")
def step(context):
    scroll_bar = waitForObject(names.geoscienceINTEGRATOR_dock_QScrollBar_FM)
    scroll_bar.setValue(scroll_bar.maximum // 2)
    snooze(1)   
    
@When("user runs query on Geoscience Integrator panel by clicking on Run button")
def step(context):
    clickButton(waitForObject(names.geoscienceINTEGRATOR_dock_run_btn_QPushButton))
    snooze(6)  

@When("user clicks on Drillholes checkbox on Geoscience Integrator panel")
def step(context):
    from identifiers_helper import check_Qgroupbox
    check_Qgroupbox(waitForObject(names.query_parameters_gb_labels_group_QGroupBox), True) 
    
# Helper function to enable and disable a checkbox for a given QModelIndex element
def enable_checkbox(model_index):
    # Retrieve the role ID for the checkable state
    check_state_role = Qt.CheckStateRole  # Using Qt's predefined CheckStateRole
    check_state = model_index.data(check_state_role)
    
    # Check if the checkbox is not already checked (Qt.Checked = 2)
    if check_state != Qt.Checked:
        # Set the checkbox state to checked (Qt.Checked = 2)
        model_index.model().setData(model_index, Qt.Checked, check_state_role)
        
def disable_checkbox(model_index):
    # Retrieve the role ID for the checkable state
    check_state_role = Qt.CheckStateRole  # Using Qt's predefined CheckStateRole
    check_state = model_index.data(check_state_role)
    
    # Check if the checkbox is currently checked (Qt.Checked = 2)
    if check_state == Qt.Checked:
        # Set the checkbox state to unchecked (Qt.Unchecked = 0)
        model_index.model().setData(model_index, Qt.Unchecked, check_state_role)
            
@When("user checks a few drillholes")
def step(context):
    DH_1 = waitForObject(names.labels_group_drillholes_widget_list_QListView_2, "ddh-01")
    DH_2 = waitForObject(names.labels_group_drillholes_widget_list_QListView_2, "ddh-02")
    DH_3 = waitForObject(names.labels_group_drillholes_widget_list_QListView_2, "ddh-03")
    DH_4 = waitForObject(names.labels_group_drillholes_widget_list_QListView_2, "ddh-04")
    DH_5 = waitForObject(names.labels_group_drillholes_widget_list_QListView_2, "ddh-05")
    enable_checkbox(DH_1)
    enable_checkbox(DH_2)
    enable_checkbox(DH_3)
    enable_checkbox(DH_4)
    enable_checkbox(DH_5)

@When("user clicks on Samples checkbox on Geoscience Integrator panel")
def step(context):
    from identifiers_helper import check_Qgroupbox
    check_Qgroupbox(waitForObject(names.query_parameters_gb_Samples_group_QGroupBox), True)
    
@When("user checks a few Samples")
def step(context):
    SA_1 = waitForObject(names.samples_group_Drillhole_samples_widget_list_QListView, "ddh-s01")
    SA_2 = waitForObject(names.samples_group_Drillhole_samples_widget_list_QListView, "ddh-s02")
    SA_3 = waitForObject(names.samples_group_Drillhole_samples_widget_list_QListView, "ddh-s03")
    SA_4 = waitForObject(names.samples_group_Drillhole_samples_widget_list_QListView, "ddh-s04")
    SA_5 = waitForObject(names.samples_group_Drillhole_samples_widget_list_QListView, "ddh-s05")
    enable_checkbox(SA_1)
    enable_checkbox(SA_2)
    enable_checkbox(SA_3)
    enable_checkbox(SA_4)
    enable_checkbox(SA_5)
    
@When("the user scrolls up on the object tree panel")
def step(context):
    scrollTo(waitForObject(names.filter_widget_QScrollBar), 0)
    
@When("the user uncheck bounding box and run Query")
def step(context):
    from identifiers_helper import check_Qgroupbox
    check_Qgroupbox(waitForObject(names.query_parameters_gb_Bounding_Box_group_QGroupBox), False)
    snooze(5)
    clickButton(waitForObject(names.geoscienceINTEGRATOR_dock_run_btn_QPushButton))
    snooze(5)    
    
@When("user select samples group box for selecting samples")
def step(context):
    from identifiers_helper import check_Qgroupbox
    check_Qgroupbox(waitForObject(names.query_parameters_gb_labels_group_QGroupBox), True)

@When("user select samples from the list")
def step(context):
    Sample_1 = waitForObjectItem(names.labels_group_samples_widget_list_QListView, "sa-13")
    Sample_2 = waitForObjectItem(names.labels_group_samples_widget_list_QListView, "sa-14")
    Sample_3 = waitForObjectItem(names.labels_group_samples_widget_list_QListView, "sa-15")
    enable_checkbox(Sample_1)
    enable_checkbox(Sample_2)
    enable_checkbox(Sample_3)
    
@When("user clicks on Mobile Equipment Units checkbox on Geoscience Integrator panel")
def step(context):
    from identifiers_helper import check_Qgroupbox
    check_Qgroupbox(waitForObject(names.query_parameters_gb_mobileequipmentunits_group_QGroupBox), True)    

@When("user checks a few Mobile Equipment Units")
def step(context):
    ME_1 = waitForObjectItem(names.mobileequipmentunits_group_mobile_equipment_units_widget_list_QListView, "me-01")
    ME_2 = waitForObjectItem(names.mobileequipmentunits_group_mobile_equipment_units_widget_list_QListView, "me-02")
    ME_3 = waitForObjectItem(names.mobileequipmentunits_group_mobile_equipment_units_widget_list_QListView, "me-03")
    ME_4 = waitForObjectItem(names.mobileequipmentunits_group_mobile_equipment_units_widget_list_QListView, "me-04")
    ME_5 = waitForObjectItem(names.mobileequipmentunits_group_mobile_equipment_units_widget_list_QListView, "me-05")
    enable_checkbox(ME_1)
    enable_checkbox(ME_2)
    enable_checkbox(ME_3)
    enable_checkbox(ME_4)
    enable_checkbox(ME_5)
    
@When("the user clicks on Files or Maps checkbox on Geoscience Integrator panel")
def step(context):
    from identifiers_helper import check_Qgroupbox
    check_Qgroupbox(waitForObject(names.query_parameters_gb_Filesmaps_group_QGroupBox), True)
    snooze(1) 
        
@When("the user chooses Files or Maps association to '|any|'")
def step(context, association):
    if association == "No":
        clickButton(waitForObject(names.filesmaps_group_No_files_or_maps_associated_QRadioButton))
    elif association == "Yes":    
        clickButton(waitForObject(names.filesmaps_group_Files_or_maps_associated_QRadioButton))

@When("the user clicks on tags checkbox on Geoscience Analyst")
def step(context):
    from identifiers_helper import check_Qgroupbox
    check_Qgroupbox(waitForObject(names.query_parameters_gb_Tags_group_QGroupBox), True)

@When("the user select tags '|any|'")
def step(context, tag_name):
    Tag = waitForObjectItem(names.tags_group_Tags_widget_list_QListView, tag_name)
    enable_checkbox(Tag)
    
@When("the user draws the '|any|'")
def step_draw_shape(context, shapetype):
    snooze(5)
    gl_widget = waitForObjectExists(names.camera_dock_GLWindow_InSight_IGLWindow3D)
    setFocus(gl_widget)
    widget = waitForObject(names.camera_dock_InSight_IQGLWidget)

    coordinates = [
        (211, 120), (401, 280), (430, 74), (624, 165), (196, 249),
        (592, 306), (784, 260), (490, 416), (709, 346), (614, 370),
        (815, 331), (754, 122), (904, 171), (918, 290)
    ]

    snooze(0.5)

    shapetype = shapetype.lower()
    if shapetype == "points":
        key_to_press = "p"
    elif shapetype == "surfaces":
        key_to_press = "s"
    elif shapetype == "curves":
        key_to_press = "o"
    else:
        test.fail(f"Unknown shape type: {shapetype}")
        return

    keyPress(key_to_press)
    snooze(0.3)

    for x, y in coordinates:
        mouseClick(widget, x, y, Qt.NoModifier, Qt.LeftButton)

    keyRelease(key_to_press)
    snooze(0.5)

@When("the user use shortcut to create Lable")
def step_create_lable(context):
    widget = waitForObject(names.camera_dock_InSight_IQGLWidget)
    
    coordinates = [
        (709, 345)
        ]
     
    keyPress("l")
    for x,y in coordinates:
        mouseClick(widget, x, y, Qt.NoModifier, Qt.LeftButton)
    keyRelease("l")    
    type(waitForObject(names.labelEditDialog_lineEdit_InSight_IQLineEdit), "Points")
    type(waitForObject(names.labelEditDialog_lineEdit_InSight_IQLineEdit), "<Backspace>")
    type(waitForObject(names.labelEditDialog_lineEdit_InSight_IQLineEdit), " for label")
    clickButton(waitForObject(names.labelEditDialog_OK_QPushButton))
    mouseClick(widget, 918, 290, Qt.NoModifier, Qt.LeftButton)
    
@When("the user create the tape Measure")
def step_create_tape_measure(context):
    widget = waitForObjectExists(names.camera_dock_InSight_IQGLWidget)
    
    keyPress("t")
    mouseDrag(widget, 401, 278, 192, 27, 1, Qt.LeftButton)       
    keyRelease("t")         
    
@When("the user chooses center camera and use buttons to zoom in and zoom out")
def step_zoomin_zoomOut(context):   
    keyPress("c")
    sendEvent("QMouseEvent", waitForObject(names.camera_dock_InSight_IQGLWidget), QEvent.MouseButtonPress, 810, 259, Qt.LeftButton, 1, 0)
    keyRelease("c")
    
    for _ in range(5):
        type(waitForObject(names.camera_dock_GLWindow_InSight_IGLWindow3D), "<NumPad+>")
    
    for _ in range(5):
        type(waitForObject(names.camera_dock_GLWindow_InSight_IGLWindow3D), "<NumPad->")
    
@When("the user uses shortcut for Centre Camera")
def step_centre_camera(context):
    widget = waitForObjectExists(names.camera_dock_InSight_IQGLWidget)
    mouseClick(widget, 918, 290, Qt.NoModifier, Qt.LeftButton) 
    keyPress("c")
    mouseClick(widget, 918, 290, Qt.NoModifier, Qt.LeftButton)       
    keyRelease("c")
    
@When("the user uses shortcut to start and stop auto-rotate about Z-axis in anti-clockwise direction")
def step_auto_rotate_acw_z_axis(context):
    
    type(waitForObject(names.camera_dock_GLWindow_InSight_IGLWindow3D), "<Ctrl+Right>")
    snooze(4)
    type(waitForObject(names.camera_dock_GLWindow_InSight_IGLWindow3D), "<Esc>")
    type(waitForObject(names.object_name_QLineEdit), "<Esc>")
    type(waitForObject(names.camera_dock_GLWindow_InSight_IGLWindow3D), "<Esc>")
    
@When("the user uses shortcut to increase rotation speed about Z-axis in anti-clockwise direction")
def step_auto_rotate_acw_speed_z_axis(context):
    
    widget = waitForObject(names.camera_dock_GLWindow_InSight_IGLWindow3D)
    
    for _ in range(4):
        type(widget, "<Ctrl+Right>")

    snooze(2)
    type(widget, "<Esc>")
    
@When("the user uses shortcut to start and stop auto-rotate about Z-axis in clockwise direction")
def step_auto_rotate_cw_z_axis(context):
    
    widget = waitForObject(names.camera_dock_GLWindow_InSight_IGLWindow3D)

    for _ in range(5):
        type(widget, "<Ctrl+Left>")

    snooze(2.4)
    type(widget, "<Esc>")
    
@When("the user uses shortcut to start and stop auto-rotate about X-axis in upwards direction")
def step_auto_rotate_up_x_axis(context):
        
    widget = waitForObject(names.camera_dock_GLWindow_InSight_IGLWindow3D)

    for _ in range(4):
        type(widget, "<Ctrl+Down>")

    snooze(3)
    type(widget, "<Esc>")
    
@When("the user uses shortcut to start and stop auto-rotate about X-axis in downwards direction")
def step_auto_rotate_down_x_axis(context):
        
    widget = waitForObject(names.camera_dock_GLWindow_InSight_IGLWindow3D)

    for _ in range(4):
        type(widget, "<Ctrl+Up>")

    snooze(3)
    type(widget, "<Esc>")       
             
@When("the user uses shortcut to show or hide tape measure")
def step_auto_rotate_acw_z_axis(context):
    mouseClick(waitForObject(names.camera_dock_InSight_IQGLWidget), 918, 290, Qt.NoModifier, Qt.LeftButton)
    type(waitForObject(names.camera_dock_GLWindow_InSight_IGLWindow3D), "t")
    snooze(1)     
    
@When("the user multi-selects all points using Nodes panel")
def step(context):
   
    coordinates = [
        (904, 171), (754, 122), (815, 331), (614, 370),
        (709, 346), (490, 416), (784, 260), (592, 306),
        (196, 249), (624, 165), (430, 74),  (401, 280),
        (211, 120)
    ]

    gl_widget = waitForObject(names.camera_dock_InSight_IQGLWidget)
    
    keyPress("<Ctrl>")
    for x, y in coordinates:
        mouseClick(gl_widget, x, y, Qt.ControlModifier, Qt.LeftButton)
    keyRelease("<Ctrl>") 
    
@When("the user uses shortcut to rotate using '|any|' arrow key")
def step_rotate(context,key):
    
    widget = waitForObject(names.camera_dock_GLWindow_InSight_IGLWindow3D)
    key_code = f"<{key.capitalize()}>"

    for _ in range(15):
        type(widget, key_code)
    snooze(1)                  
            
# @When("the user click on log rotation and enter '|integer|' on map viewport")
# def step(context, angle):
#     clickButton(waitForObject(names.scrollAreaWidgetContents_map_view_settings_button_QPushButton))
#     mouseClick(waitForObject(names.viewport2_Mapview_dock_scroll_area_qt_spinbox_lineedit_QLineEdit), 50, 10, Qt.NoModifier, Qt.LeftButton)
#     type(waitForObject(names.viewport2_Mapview_dock_scroll_area_rotation_angle_value_QDoubleSpinBox), "<Ctrl+A>")
#     type(waitForObject(names.viewport2_Mapview_dock_scroll_area_rotation_angle_value_QDoubleSpinBox), "<Backspace>")
#     type(waitForObject(names.viewport2_Mapview_dock_scroll_area_rotation_angle_value_QDoubleSpinBox), angle)
#     clickButton(waitForObject(names.viewport2_Mapview_dock_scroll_area_OK_QPushButton))    
