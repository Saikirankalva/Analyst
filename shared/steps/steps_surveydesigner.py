import names
from squish import *

@When("the user verify the visibility of survey designer panel")
def select_survey_designer_panel(context):
    """
    Function to select the Survey Designer option if the panel is not already available.
    """
    element_name = names.mainDialog_SurveyDesigner_dock_InSight_IDockWidgetRegular
    try:
        # Try to find the object; if found, return True
        waitForObject(element_name, 2000)  # Timeout in 2 seconds
        print("Element is available. Skipping the next step...")
    except LookupError:
        # Element not found, execute the next step
        print("Element not available. Executing the next step...")
        # Define the menu options
        menu_bar_option = "Panels"
        menu_option = "Survey Designer"
        
        # Activate the Panels menu and select the Survey Designer option
        activateItem(waitForObjectItem(names.mainDialog_main_menu_QMenuBar, menu_bar_option))
        activateItem(waitForObjectItem(getattr(names, f'mainDialog_{menu_bar_option.lower()}_menu_QMenu'), menu_option))

        print(f"Selected '{menu_option}' from the '{menu_bar_option}' menu.")

@When("the user click '|any|' on Survey designer panel")
def select_option_on_survey_designer_panel(context, Survey_option):
    from identifiers_helper import SURVEY_DESIGNER_MAPPING
    if Survey_option in SURVEY_DESIGNER_MAPPING:
        clickButton(waitForObject(SURVEY_DESIGNER_MAPPING[Survey_option]))
    else:
        raise ValueError(f"Invalid option: {option}")

@When("the user select '|any|' from dropdown")
def select_option_from_dropdown(context, option):
    """
    Function to select an option from the dropdown.
    """
    waitForObjectExists(names.mainDialog_SurveyDesigner_dock_InSight_IDockWidgetRegular)
    # Get the QComboBox object
    combo_box = waitForObject(names.frame_survey_options_QComboBox_2)
    # Find the index of the option
    index = combo_box.findText(option)
    # Select the option
    combo_box.setCurrentIndex(index)

@When("the user enter origin '|any|' '|any|' and '|any|' for Survey designer")
def step(context, x, y, z):
    # Enter X value without clicking
    type(waitForObject(names.frame_qt_spinbox_lineedit_QLineEdit_10), "<Ctrl+A>")
    type(waitForObject(names.frame_qt_spinbox_lineedit_QLineEdit_10), x)
    
    # Enter Y value without clicking
    type(waitForObject(names.frame_qt_spinbox_lineedit_QLineEdit_11), "<Ctrl+A>")
    type(waitForObject(names.frame_qt_spinbox_lineedit_QLineEdit_11), y)
    
    # Enter Z value without clicking
    type(waitForObject(names.frame_qt_spinbox_lineedit_QLineEdit_12), "<Ctrl+A>")
    type(waitForObject(names.frame_qt_spinbox_lineedit_QLineEdit_12), z)

@When("the user enter Azimuth and Dip as '|any|' and '|any|' for Survey designer")
def step(context, Azimuth, Dip):
    # Enter Azimuth value without clicking
    type(waitForObject(names.frame_qt_spinbox_lineedit_QLineEdit_13), "<Ctrl+A>")
    type(waitForObject(names.frame_qt_spinbox_lineedit_QLineEdit_13), Azimuth)
    # Enter Dip value without clicking
    type(waitForObject(names.frame_qt_spinbox_lineedit_QLineEdit_14), "<Ctrl+A>")
    type(waitForObject(names.frame_qt_spinbox_lineedit_QLineEdit_14), Dip)

@When("the user enter number of lines as '|any|'")
def step(context, NOL):
    waitForObject(names.surveyDesigner_dock_qt_scrollarea_vcontainer_QWidget)
    scroll_bar = waitForObject(names.surveyDesigner_dock_QScrollBar)
    scroll_bar.setValue(scroll_bar.maximum)
    type(waitForObject(names.frame_qt_spinbox_lineedit_QLineEdit_15), "<Ctrl+A>")
    type(waitForObject(names.frame_qt_spinbox_lineedit_QLineEdit_15), NOL)

@When("the user enter line spacing for Survey designer as '|any|'")
def step(context, LS):
    type(waitForObject(names.frame_qt_spinbox_lineedit_QLineEdit_16), "<Ctrl+A>")
    type(waitForObject(names.frame_qt_spinbox_lineedit_QLineEdit_16), LS)

@When("the user enter line ID for Survey designer as '|any|'")
def step(context, LI):
    type(waitForObject(names.frame_qt_spinbox_lineedit_QLineEdit_17), "<Ctrl+A>")
    type(waitForObject(names.frame_qt_spinbox_lineedit_QLineEdit_17), LI)
    
@When("the user enter station spacing for Survey designer as '|any|'")
def step(context, SS):
    type(waitForObject(names.frame_qt_spinbox_lineedit_QLineEdit_18), "<Ctrl+A>")
    type(waitForObject(names.frame_qt_spinbox_lineedit_QLineEdit_18), SS)

@When("the user selects '|any|' with '|any|' option")
def step(context, device, option):
    # Scroll for transmitter if needed
    if device.lower() == "transmitter":
        if option.lower() == "pole":
            clickButton(waitForObject(names.frame_tx_pole_QRadioButton_2))
        elif option.lower() == "dipole":
            clickButton(waitForObject(names.frame_tx_dipole_QRadioButton_2))
    
    # Handle receiver options
    elif device.lower() == "receiver":
        if option.lower() == "pole":
            clickButton(waitForObject(names.frame_rx_pole_QRadioButton_2))
        elif option.lower() == "dipole":
            clickButton(waitForObject(names.frame_rx_dipole_QRadioButton_2))

@When("the user enter number of lines around AB as '|any|'")
def step(context, NAB):
    type(waitForObject(names.frame_qt_spinbox_lineedit_QLineEdit_20), "<Ctrl+A>")
    type(waitForObject(names.frame_qt_spinbox_lineedit_QLineEdit_20), NAB)

@When("the user click on Crossline measurements and Offset receivers")
def step(context):
    clickButton(waitForObject(names.frame_cross_line_measurements_cb_QCheckBox_2))
    clickButton(waitForObject(names.frame_offset_receivers_cb_QCheckBox_2))

@When("the user click on Create survey button")
def step(context):
    clickButton(waitForObject(names.frame_simulate_survey_btn_QPushButton_2))
    snooze(5)

@When("user pick colour from visual parameters panel")
def step(context):
    clickButton(waitForObject(names.curve_group_Colour_widget_spinbox_QPushButton))
    mouseClick(waitForObject(names.basic_colors_QWellArray), 211, 39, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.select_Color_OK_QPushButton))
    
@When("the user selects the alignment as '|any|'")
def step(context, alignment):
    if alignment == "Left":
        clickButton(waitForObject(names.alignment_groupbox_alignment_left_radio_button_QRadioButton_2))
    elif alignment == "Centre":
        clickButton(waitForObject(names.alignment_groupbox_alignment_center_radio_button_QRadioButton_2))
        snooze(0.5)
    elif alignment == "Right":
        clickButton(waitForObject(names.alignment_groupbox_alignment_right_radio_button_QRadioButton_2))
        
@When("the user selects the Reflection surfaces as '|any|'")
def step(context, reflection_surface):
    
    if reflection_surface == "All":
        clickButton(waitForObject(names.frame_check_all_QPushButton_2))
        snooze(0.5)
    elif reflection_surface == "Missi_Group":
        mouseClick(waitForObject(names.frame_reflection_surfaces_QxtCheckComboBox_2))
        mouseClick(waitForObjectItem(names.frame_reflection_surfaces_QxtCheckComboBox_2, "2\\_Missi\\_Group\\_Fluvial\\_sediments"))
    elif reflection_surface == "Orebody":
        mouseClick(waitForObject(names.frame_reflection_surfaces_QxtCheckComboBox_2))
        mouseClick(waitForObjectItem(names.frame_reflection_surfaces_QxtCheckComboBox_2, "5\\_Orebody"))
    elif reflection_surface == "Hidden_formation":
        mouseClick(waitForObject(names.frame_reflection_surfaces_QxtCheckComboBox_2))
        mouseClick(waitForObjectItem(names.frame_reflection_surfaces_QxtCheckComboBox_2, "4\\_Hidden\\_formation"))
    elif reflection_surface == "Blue_Lagoon_member":
        mouseClick(waitForObject(names.frame_reflection_surfaces_QxtCheckComboBox_2))
        mouseClick(waitForObjectItem(names.frame_reflection_surfaces_QxtCheckComboBox_2, "7\\_Blue\\_Lagoon\\_member"))
    elif reflection_surface == "Club_Lake":
        mouseClick(waitForObject(names.frame_reflection_surfaces_QxtCheckComboBox_2))
        mouseClick(waitForObjectItem(names.frame_reflection_surfaces_QxtCheckComboBox_2, "fault\\_Club\\_Lake"))
    elif reflection_surface == "FlinFlon":
        mouseClick(waitForObject(names.frame_reflection_surfaces_QxtCheckComboBox_2))
        mouseClick(waitForObjectItem(names.frame_reflection_surfaces_QxtCheckComboBox_2, "fault\\_FlinFlon"))
    elif reflection_surface == "Ross_Lake":
        mouseClick(waitForObject(names.frame_reflection_surfaces_QxtCheckComboBox_2))
        mouseClick(waitForObjectItem(names.frame_reflection_surfaces_QxtCheckComboBox_2, "fault\\_Ross\\_Lake"))
    elif reflection_surface == "Tailing_pond":
        mouseClick(waitForObject(names.frame_reflection_surfaces_QxtCheckComboBox_2))
        mouseClick(waitForObjectItem(names.frame_reflection_surfaces_QxtCheckComboBox_2, "fault\\_Tailing\\_pond"))
    elif reflection_surface == "Topography":
        mouseClick(waitForObject(names.frame_reflection_surfaces_QxtCheckComboBox_2))
        mouseClick(waitForObjectItem(names.frame_reflection_surfaces_QxtCheckComboBox_2, "Topography"))
    snooze(0.5)
        
@When("the user selects the Topography as '|any|'")
def step(context, topo):
    try:
        # Attempt to locate the first combo box
        combo_box = waitForObjectExists(names.frame_topo_combobox_QComboBox_2, 5000)
    except LookupError:
        test.log("First combo box not found, attempting the second one.")
        try:
            # Fallback to the second combo box
            combo_box = waitForObjectExists(names.frame_seismic_dem_QComboBox_2, 5000)
        except LookupError as e:
            test.log(f"Both combo boxes could not be found. Error: {str(e)}")
            raise
    # If a combo box is found, perform the click actions
    mouseClick(combo_box)

    # If a combo box is found, perform the click actions
    mouseClick(combo_box)
    if topo == "Topography":
        mouseClick(waitForObjectItem(combo_box, "Topography"))
    elif Topo == "Property_Outline":
        mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Topography.Property\\_Outline"))
    elif Topo == "RoadsTrailRailways":
        mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Topography.RoadsTrailRailways"))
    elif Topo == "GeolMapUnits":
        mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Topography.GeolMapUnits"))
    elif Topo == "HydroOutlines":
        mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Topography.HydroOutlines"))
    elif Topo == "RoadsTrailRailways":
        mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Topography.Lakes"))
    snooze(0.5)
    
@When("the user selects the curve as '|any|'")
def step(context, curve):
    mouseClick(waitForObjectExists(names.frame_existing_mesh_selection_cb_QComboBox_2))
    if curve == "Fixed-wing (cropduster) - Aeromag":
        mouseClick(waitForObjectItem(names.frame_existing_mesh_selection_cb_QComboBox_2, "Fixed-wing (cropduster) - Aeromag"))
    elif Topo == "Property_Outline":
        mouseClick(waitForObjectItem(names.frame_existing_mesh_selection_cb_QComboBox_2, "Workspace.Property\\_Outline"))
    elif Topo == "RoadsTrailRailways":
        mouseClick(waitForObjectItem(names.frame_existing_mesh_selection_cb_QComboBox_2, "Workspace.Topography.RoadsTrailRailways"))
    elif Topo == "GeolMapUnits":
        mouseClick(waitForObjectItem(names.frame_existing_mesh_selection_cb_QComboBox_2, "Workspace.Topography.GeolMapUnits"))
    elif Topo == "HydroOutlines":
        mouseClick(waitForObjectItem(names.frame_existing_mesh_selection_cb_QComboBox_2, "Workspace.Topography.HydroOutlines"))
    elif Topo == "RoadsTrailRailways":
        mouseClick(waitForObjectItem(names.frame_existing_mesh_selection_cb_QComboBox_2, "Workspace.Topography.Lakes"))
    snooze(1)    
    
@When("the user sets the Dip tolerance value to '|any|'")
def step(context,Dip_tolerance):
    type(waitForObject(names.frame_qt_spinbox_lineedit_QLineEdit_19), "<Ctrl+A>")
    type(waitForObject(names.frame_qt_spinbox_lineedit_QLineEdit_19), Dip_tolerance)
    snooze(0.5)  
 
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
        
@When("the user selects Missi group and Topography from the Objects panel")
def step(context):
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Geology"))
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Geology.2\\_Missi\\_Group\\_Fluvial\\_sediments"))
    # Enable checkbox for "Geology"
    geology_checkbox = waitForObject(names.geology_2_Missi_Group_Fluvial_sediments_QModelIndex_2)
    enable_checkbox(geology_checkbox)
    
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Topography"))
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Topography.Topography"))
    # Enable checkbox for "Topography"
    topography_checkbox = waitForObject(names.topography_Topography_QModelIndex_2)
    enable_checkbox(topography_checkbox)
    
@When("user selects Fixed wing and Topography from the Objects panel")
def step(context):
    # Selecting Fixed-wing
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Geophysics"))
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Geophysics.Magnetics"))
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Geophysics.Magnetics.Fixed-wing (cropduster) - Aeromag"))
    geophysics_checkbox = waitForObject(names.magnetics_Fixed_wing_cropduster_Aeromag_QModelIndex_2)
    enable_checkbox(geophysics_checkbox)
    
    # Selecting Topography
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Topography"))
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Topography.Topography"))
    topography_checkbox = waitForObject(names.topography_Topography_QModelIndex_2)
    enable_checkbox(topography_checkbox)

@When("the user selects Topography from the Objects panel for Magnetics")
def step(context):
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Geology"))
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Topography"))
    # Enable checkbox for "Topography"
    topography_checkbox = waitForObject(names.topography_Topography_QModelIndex_2)
    enable_checkbox(topography_checkbox)    
    
@When("the user select from '|any|'")
def step(context, curve):
    if curve == "Existingcurve":
        clickButton(waitForObject(names.create_survey_from_grp_box_existing_mesh_rb_QRadioButton_2))
    elif curve == "Newcurve":
        clickButton(waitForObject(names.create_survey_from_grp_box_new_survey_rb_QRadioButton_2))
    elif curve == "Surfacesonly":
        clickButton(waitForObject(names.create_survey_from_grp_box_surfaces_rb_QRadioButton))
    elif curve == "New survey":
        clickButton(waitForObject(names.create_survey_from_grp_box_new_survey_rb_QRadioButton_2))
        
    snooze(5)
    
@When("the user uncheck the Groundgravity survey from treedock")
def step(context):
    ground_gravity_checkbox = waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Ground - Gravity")
    disable_checkbox(ground_gravity_checkbox)
        
@When("the user clicks on the Dropdown to select '|any|' from list of survey options")
def step(context, option):
    waitForObjectExists(names.frame_survey_options_QComboBox_2)
    # Get the QComboBox object
    combo_box = waitForObject(names.frame_survey_options_QComboBox_2)
    # Find the index of the option
    index = combo_box.findText(option)
    # Select the option
    combo_box.setCurrentIndex(index)
    
@When("the user enter Terrain clearance as '|any|'")
def step(context, clearance):
    type(waitForObject(names.frame_Terrain_clearance_QLineEdit_2), "<Ctrl+A>")
    type(waitForObject(names.frame_Terrain_clearance_QLineEdit_2), clearance)

@When("the user uncheck the survey '|any|' from treedock")
def step(context, survey_type):
    survey_checkbox = waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, f"Workspace.{survey_type}")
    disable_checkbox(survey_checkbox)
    
@When("the user click on No for saving work space")
def step(context):
    clickButton(waitForObject(names.save_changes_No_QPushButton))
   
@When("the user scrolls down on the Survey Designer panel")
def step(context):
    waitForObject(names.surveyDesigner_dock_qt_scrollarea_vcontainer_QWidget)
    scroll_bar = waitForObject(names.surveyDesigner_dock_QScrollBar)
    scroll_bar.setValue(scroll_bar.maximum)

@When("the user select reflection surface as '|any|'")
def step(context, refsurface):
    try:
        mouseClick(waitForObject(names.frame_reflection_surfaces_QxtCheckComboBox_2))
        # Attempt to locate the first combo box
        combo_box = waitForObjectExists(names.frame_reflection_surfaces_QxtCheckComboBox_2, 5000)  # Timeout 5 seconds
    except LookupError:
        test.log("First combo box not found, attempting the second one.")
        raise

    # If a combo box is found, perform the click actions
    mouseClick(combo_box)
    if refsurface == "Messigroup":
        mouseClick(waitForObjectItem(combo_box, "2\\_Missi\\_Group\\_Fluvial\\_sediments"))
    snooze(1)
    mouseClick(waitForObject(names.frame_reflection_surfaces_QxtCheckComboBox_2))    
