import names
import random
import string
from squish import *

@When("selects '|any|' '|any|' from object tree")
def step(context, test_type, sub_test_type):
    
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, f"Workspace.{test_type}"))
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, f"Workspace.{test_type}.{sub_test_type}"))
    
@When("choose the run configuration for '|any|' as '|any|' '|any|' for Forward modelling tests")
def step(context,test_type,obj2,obj3):
    openContextMenu(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, f"Workspace.Forward.{test_type}"), 81, 10, Qt.NoModifier)
    activateItem(waitForObjectItem(names.o_QMenu, obj2))
    
    if test_type == "grav forward modelling":
        activateItem(waitForObjectItem(names.gravity_Forward_QMenu, obj3))
    elif test_type == "DC forward modelling":
        activateItem(waitForObjectItem(names.direct_Current_DC_3D_Forward_QMenu, obj3))
        
    
@When("inputs a random file name and presses Enter key")
def step_input_random_name(context):
    from pathlib import Path
    random_name = ''.join(random.choices(string.ascii_letters, k=5)) .geoh5
    file_name_edit = waitForObject(names.fileNameEdit_QLineEdit)
    test_file = Path(__file__).resolve().parents[1] /"shared"/"testdata"/"output_files"/random_name
    type(file_name_edit, f"{test_file}")
    snooze(2)
    
    type(waitForObject(names.fileNameEdit_QLineEdit), "<Return>")
    
@When("wait for the Gravity Forward modelling to finish running locally")
def step(context):
    snooze(45)
 
@When("presses Enter key")
def press_Enter_key(context):
    nativeType("<Return>")
    snooze(1)
    
@When("enable checkboxes for '|any|' '|any|'")
def step(context, obj1, obj2):
    forward_checkbox = waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, f"Workspace.{obj1}")
    enable_checkbox(forward_checkbox)
    
    grav_fwd_modelling_checkbox = waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, f"Workspace.{obj1}.{obj2}")
    enable_checkbox(grav_fwd_modelling_checkbox)
    
@When("navigate through the object tree '|any|''|any|''|any|''|any|''|any|' to check multiple objects")
def step(context,obj1,obj2,obj3,obj4,obj5):
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, f"Workspace.{obj1}.{obj2}"), -11, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, f"Workspace.{obj1}.{obj2}.{obj3}"), 8, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, f"Workspace.{obj1}.{obj2}.{obj4}"), -9, 15, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, f"Workspace.{obj1}.{obj2}.{obj4}.{obj5}"), 10, 8, Qt.NoModifier, Qt.LeftButton)

@When("reassign datatype to '|any|' for '|any|''|any|''|any|''|any|'")
def step(context, data_type,obj1,obj2,obj3,obj4):
    openContextMenu(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, f"Workspace.{obj1}.{obj2}.{obj3}.{obj4}"), 10, 10, Qt.NoModifier)
    activateItem(waitForObjectItem(names.o_QMenu, "Reassign Data Type"))
    mouseClick(waitForObject(names.assignDataTypeDialog_filter_lineedit_QLineEdit), 77, 8, Qt.NoModifier, Qt.LeftButton)
    type(waitForObject(names.assignDataTypeDialog_filter_lineedit_QLineEdit), data_type)
    mouseClick(waitForObjectItem(names.assignDataTypeDialog_data_types_table_QTableView, "0/0"))
    clickButton(waitForObject(names.assignDataTypeDialog_ok_button_QPushButton))
    snooze(1)
    
@When("the user copy over from '|any|''|any|''|any|''|any|' to '|any|'")
def step(context,level1,level2,level3,obj,dest):
    openContextMenu(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, f"Workspace.{level1}.{level2}.{level3}.{obj}"), 122, 8, Qt.NoModifier)
    snooze(1)
    activateItem(waitForObjectItem(names.o_QMenu, "Copy to"))
    snooze(1)
    activateItem(waitForObjectItem(names.copy_to_QMenu, f"{dest}"))
    
@When("xpand it1")
def step(context):
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Forward"), -10, 12, Qt.NoModifier, Qt.LeftButton)    
    
@When("opens 2D cross plot to compare the result for '|any|' object between '|any|' and '|any|'")
def step(context,object,x_axis_prop,y_axis_prop):
    sendEvent("QMouseEvent", waitForObject(names.mainDialog_tree_dock_QTabBar), QEvent.MouseButtonPress, 253, 6, Qt.LeftButton, 1, 0)
    sendEvent("QMouseEvent", waitForObject(names.mainDialog_tree_dock_QTabBar_5), QEvent.MouseButtonRelease, 253, 6, Qt.LeftButton, 0, 0)
    mouseClick(waitForObject(names.o2DCrossPlot_dock_object_cmb_QComboBox), 134, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.o2DCrossPlot_dock_object_cmb_QComboBox, object), 124, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.groupbox_axis_data_cb_QComboBox), 184, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.groupbox_axis_data_cb_QComboBox, x_axis_prop), 178, 8, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.groupbox_axis_data_cb_QComboBox_2), 39, 17, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.groupbox_axis_data_cb_QComboBox_2, y_axis_prop), 86, 9, Qt.NoModifier, Qt.LeftButton)
    
@Then("verify the value of correlation coefficient is 1")
def step(context):
    text_edit = waitForObject(names.o2DCrossPlot_dock_stats_text_edit_QTextEdit)
    content = str(text_edit.toPlainText())

    # For console debugging
    test.log("Extracted text:\n" + content)
    print("Extracted text:", content)

    # Using regex to extract the correlation coefficient value
    match = re.search(r"Correlation coefficient\s*:\s*([\d\.]+)", content)
    if match:
        value = float(match.group(1))
        test.verify(value == 1.0, "Correlation coefficient is 1.0")
    else:
        test.fail("Correlation coefficient value is not 1")
        
@When("wait for the DC Forward modelling to finish running locally")
def step(context):
    snooze(80)
