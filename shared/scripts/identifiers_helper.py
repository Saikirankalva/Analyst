import names
from squish import *
# Dictionary to Blockmodel or other objects visual parameters checkbox elements
CHECKBOX_MAPPING = {
         "showcage": names.block_Model_group_Show_cage_widget_checkbox_QCheckBox,
         "showgrid": names.block_Model_group_Show_grid_widget_checkbox_QCheckBox,
         "showaxis": names.block_Model_group_Show_axis_widget_checkbox_QCheckBox,
         "smooth": names.block_Model_group_Smooth_widget_checkbox_QCheckBox
     }
#Dictionary to Octree visual parameters checkbox elements
OCTREE_CHECKBOX_MAPPING = {
         "octree_showcage": names.octree_Grid_group_Show_cage_widget_checkbox_QCheckBox,
         "octree_showgrid": names.octree_Grid_group_Show_grid_widget_checkbox_QCheckBox,
         "octree_showaxis": names.octree_Grid_group_Show_axis_widget_checkbox_QCheckBox,
         "octree_smooth": names.octree_Grid_group_Smooth_widget_checkbox_QCheckBox
     }
#Dictionary to UVZ Section checkbox elements
SECTIONS_CHECKBOX_MAPPING = {        
         "U Section": names.sections_group_U_Section_enable_checkbox_QCheckBox,
         "V Section": names.sections_group_V_Section_enable_checkbox_QCheckBox,   
         "Z Section": names.sections_group_Z_Section_enable_checkbox_QCheckBox
         }

#Dictionary to map target to their corresponding UI elements
TRANSPARENCY_TARGET_MAPPING = {
    'Octree': {
    'spinbox_lineedit': names.octree_Grid_group_qt_spinbox_lineedit_QLineEdit,
    'spinbox': names.octree_Grid_group_QDoubleSpinBox
         },
        'BlockModel': {
        'spinbox_lineedit': names.block_Model_group_qt_spinbox_lineedit_QLineEdit,
        'spinbox': names.block_Model_group_QDoubleSpinBox
         }
    }
VISUALPARAMETERS_MAPPING = {
    "Property Blending checkbox": {
        "element": names.params_scroll_area_CoRendering_group_QGroupBox,
        # "action": lambda elem: mouseClick(elem, 17, 8, Qt.NoModifier, Qt.LeftButton)
        "toggle_attribute": "checked"
    },
    "Arbitrary Section checkbox": {
        "element": names.params_scroll_area_Arbitrary_Section_group_QGroupBox,
        "toggle_attribute": "checked"
    },
    "Orientation Checkbox": {
        "element": names.params_scroll_area_Orientation_group_QGroupBox,
        # "action": lambda elem: mouseClick(elem, 19, 11, Qt.NoModifier, Qt.LeftButton)
        # "toggle_attribute": "checked"
        "action": lambda elem: elem.setChecked(not elem.isChecked())

    },
    "Clip Sections checkbox": {
        "element": names.volume_group_Clip_sections_by_volume_widget_checkbox_QCheckBox,
        "action": lambda elem: elem.setChecked(not elem.isChecked())
    },
    "Show volume checkbox": {
        "element": names.volume_group_Show_volume_widget_checkbox_QCheckBox,
        "action": lambda elem: elem.setChecked(not elem.isChecked())
    },
    "Complement Volume": {
        "element": names.volume_group_Complement_volume_widget_checkbox_QCheckBox,
        "action": lambda elem: elem.setChecked(not elem.isChecked())
    },
    "Clip ISO Values checkbox": {
        "element": names.volume_group_Clip_by_volume_widget_checkbox_QCheckBox
    },
    "Clip Iso Surface checkbox": {
        "element": names.volume_group_Clip_isosurface_widget_checkbox_QCheckBox
    },
    "Load full volume settings": {
        "element": names.volume_group_load_full_volume_button_QPushButton
        # "pre_action": lambda: [
        #     sendEvent("QWheelEvent", waitForObject(names.volume_group_QFrame), 115, 208, -120, 0, 2),
        #     sendEvent("QWheelEvent", waitForObject(names.volume_group_QFrame), 115, 268, -120, 0, 2),
        #     sendEvent("QWheelEvent", waitForObject(names.volume_group_load_full_volume_widget_label_QLabel), 90, 14, -120, 0, 2)
        # ]
    },
    "Load core volume settings": {
        "element": names.volume_group_load_padding_button_QPushButton
        # "additional_action": lambda: mouseClick(waitForObject(names.volume_group_Clip_by_volume_widget_checkbox_QCheckBox))
    }
}
# VISUALPARAMETERS_MAPPING = {
#     if VISUALPARAMETERS_MAPPING: "Property Blending checkbox"
#         mouseClick(waitForObject(names.params_scroll_area_CoRendering_group_QGroupBox))
#     }
# Define the available actions with their object names
VIEWPORT_ACTIONS = {
        "Global_View": names.scrollAreaWidgetContents_view_world_button_QPushButton,
        "Look_west": names.scrollAreaWidgetContents_btn_west_QPushButton,
        "Look_north": names.scrollAreaWidgetContents_btn_north_QPushButton,
        "View_from_top": names.scrollAreaWidgetContents_btn_p_QPushButton,
        "Look_east": names.scrollAreaWidgetContents_btn_east_QPushButton,
        "Look_south": names.scrollAreaWidgetContents_btn_south_QPushButton,
        "Orthogonal_Slicer": names.scrollAreaWidgetContents_btn_align_cam_with_plane_InSight_IAlignCamToClipBtn,
        "Perspective_view": names.scrollAreaWidgetContents_perspective_button_QPushButton,
        "Parallel_view": names.scrollAreaWidgetContents_orthographic_button_QPushButton,
        "Scale": names.scrollAreaWidgetContents_btn_show_scale_bar_QPushButton,
        "Grid": names.scrollAreaWidgetContents_btn_show_grid_lines_QPushButton,
        "Axis": names.scrollAreaWidgetContents_hud_compass_button_QPushButton,
        "Background_colour": names.scrollAreaWidgetContents_colour_pick_button_QPushButton,
        "Colour_scale": names.scrollAreaWidgetContents_btn_show_colo_map_QPushButton,
        "Snapshot": names.scrollAreaWidgetContents_snapshot_button_QPushButton,
        "Bounding_box": names.scrollAreaWidgetContents_btn_bbox_QPushButton,
        "Snap_to_the_nearest": names.scrollAreaWidgetContents_snap_btn_QPushButton,
        "XYZ axis": names.scrollAreaWidgetContents_hud_compass_button_QPushButton_2,
        "map_global_view": names.scrollAreaWidgetContents_view_world_button_QPushButton,
        "map_colour_bar": names.scrollAreaWidgetContents_btn_show_colo_map_QPushButton_2,
        "map_Boundingbox": names.scrollAreaWidgetContents_btn_bbox_QPushButton_2
    }        

# Mapping of action names to their respective button identifiers for spherical viewer Options
SPHERICAL_VIEWER_VIEWPORT_ELEMENTS = {
         "Global view": names.scrollAreaWidgetContents_view_world_button_QPushButton_2,
         "Rotate east": names.scrollAreaWidgetContents_btn_east_QPushButton_2,
         "Rotate west": names.scrollAreaWidgetContents_btn_west_QPushButton_2,
         "Rotate north": names.scrollAreaWidgetContents_btn_north_QPushButton_2,
         "Rotate south": names.scrollAreaWidgetContents_btn_south_QPushButton_2
     }
MAPVIEWPORT_MAPPING = {
         "link viewports": names.scrollAreaWidgetContents_link_viewports_btn_QPushButton,
         "Global View": names.scrollAreaWidgetContents_view_world_button_QPushButton,
         "Look west": names.scrollAreaWidgetContents_btn_west_QPushButton,
         "Look north": names.scrollAreaWidgetContents_btn_north_QPushButton,
         "Look top": names.scrollAreaWidgetContents_btn_p_QPushButton,
         "Look east": names.scrollAreaWidgetContents_btn_east_QPushButton,
         "Look south": names.scrollAreaWidgetContents_btn_south_QPushButton
     }
# Define a mapping for the elements involved in the colour change process
COLOUR_MAPPING1 = {
        "colour_pick_button": names.scrollAreaWidgetContents_colour_pick_button_QPushButton,
        "basic_colors_palette": names.basic_colors_QWellArray_2,
        "confirm_button": names.select_viewport_background_colour_OK_QPushButton
    }
COLOUR_MAPPING = {
        "colour_pick_button": names.scrollAreaWidgetContents_colour_pick_button_QPushButton,
        "basic_colors_palette": names.basic_colors_QWellArray_2,
        "confirm_button": names.select_viewport_background_colour_OK_QPushButton
        }
"""
    Click on the specified mapping button and handle optional distribution selection for CDF.

    Parameters:
    mapping_type (str): The type of mapping to select ('Linear', 'Logarithmic', 'Equal area', 'CDF').
    distribution (str, optional): The distribution type to select if mapping_type is 'CDF'.
"""
# Dictionary to map mapping types to their corresponding buttons
MAPPING_BUTTONS = {
        'Linear': names.colortable_scroll_area_linear_transform_button_QPushButton_2,
        'Logarithmic': names.colortable_scroll_area_log_transform_button_QPushButton,
        'EqualArea': names.colortable_scroll_area_equal_area_transform_button_QPushButton,
        'CDF': names.colortable_scroll_area_cdf_transform_button_QPushButton
    }
    

def map_change_background_colour_to_black():
        clickButton(waitForObject(COLOUR_MAPPING["colour_pick_button"]))
        mouseClick(waitForObject(COLOUR_MAPPING["basic_colors_palette"]), 204, 125, Qt.NoModifier, Qt.LeftButton)
        clickButton(waitForObject(COLOUR_MAPPING["confirm_button"])) 

def map_change_background_colour():
    # Click the button to open the colour picker
    clickButton(waitForObject(COLOUR_MAPPING1["colour_pick_button"]))
    # Perform a mouse click on the basic colors palette at specific coordinates
    mouseClick(waitForObject(COLOUR_MAPPING1["basic_colors_palette"]), 7, 10, Qt.NoModifier, Qt.LeftButton)
    # Click the OK button to confirm the selection
    clickButton(waitForObject(COLOUR_MAPPING1["confirm_button"]))             


def check_Qgroupbox(groupbox_object, toggle): 
        groupbox_object.setChecked(toggle)
    

"""
Function to select an option on the Survey Designer panel.
"""
SURVEY_DESIGNER_MAPPING = {
        "Ground gravity": names.geophysics_ground_gravity_button_QPushButton,
        "Ground magnetics": names.geophysics_ground_magnetics_button_QPushButton,
        "Airborne gravity": names.geophysics_airborne_gravity_button_QPushButton,
        "Airborne magnetics": names.geophysics_airborne_magnetics_button_QPushButton,
        "DC/IP": names.geophysics_dcip_button_QPushButton,
        "Seismic reflection": names.geophysics_seismic_button_QPushButton,
        "Drape topography": names.frame_seismic_drape_checkbox_QCheckBox_2
    }


CREDENTIALS_GI = {
    "Email" : "Saikirank@mirageoscience.com",
    "Password" : "Saikiran@1545"
}
