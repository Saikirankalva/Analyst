import edit_analyst_registry as ga_regedit
import names
import logging

@Given("the Analyst application is started")
def step(context):
    app_context = applicationContext("Geoscience ANALYST")
    if app_context is None or not app_context.isRunning:
        startApplication('"Geoscience ANALYST"')
    else:
        print(f"Reusing AUT '{app_context.commandLine}'")

@Given("the Analyst application is started with '--|word|' option")
def step(context, option):
    from edit_window_size import resize_window
    app_context = applicationContext("Geoscience ANALYST")
    if app_context is None or not (
        app_context.isRunning and app_context.commandLine.endswith(f" --{option}")
    ):
        startApplication(f'"Geoscience ANALYST" --{option}')   
        snooze(2)
        #MainWindow
        resize_window(waitForObject(names.mainDialog_InSight_IMain), 1920, 1090)
        #Viewport
        resize_window(waitForObject(names.mainDialog_camera_dock_InSight_IDockWidget), 1088, 667)
        #Objects Panel
        resize_window(waitForObject(names.mainDialog_tree_dock_QDockWidget), 482, 665)
        #Controls panel
        resize_window(waitForObject(names.mainDialog_mode_stack_dock_QDockWidget), 482, 426)
        #Visual Parameters
        resize_window(waitForObject(names.mainDialog_params_dock_QDockWidget), 340, 546)
        # Survey designer
        try:
            survey_designer_obj = waitForObject(names.mainDialog_SurveyDesigner_dock_InSight_IDockWidgetRegular)
            resize_window(survey_designer_obj, 340, 525)
        except LookupError:
            # Object does not exist, so do nothing
            pass
        
        # Data table form
        try:
            data_table_obj = waitForObject(names.mainDialog_DataTableForm_InSight_IDataTable)
            resize_window(data_table_obj, 1086, 402)
        except LookupError:
            # Object does not exist, so do nothing
            pass    
        snooze(2)       
    else:
        print(f"Reusing AUT '{app_context.commandLine}'")
    
    setWindowState(waitForObject(names.mainDialog_InSight_IMain), WindowState.Maximize)
    setWindowState(waitForObject(names.mainDialog_InSight_IMain), WindowState.Normal)
    setWindowState(waitForObject(names.mainDialog_InSight_IMain), WindowState.Maximize)    
    
        
@Given("language preference is '|word|'")
def step(context, language):
    try:
        # Apply changes to the language preference
        ga_regedit.apply_changes({"language": language})
        # Start the application
        startApplication('"Geoscience ANALYST"')
    except Exception as e:
        logging.error(f"Error in step: {e}")
        
@When("close application")
def step(context):
    snooze(5)
    for ctx in applicationContextList():
        ctx.detach()

@Then("verify the actual viewport image matches with expected 'GA_Home_page_4.6.1'1")
def step(context):
    test.vp("GA_Home_page_4.6.11")


@When("the user clicks on the 'Linear' mapping button1")
def step(context):
    clickButton(waitForObject(names.colortable_scroll_area_linear_transform_button_QPushButton_2))
    clickButton(waitForObject(names.colortable_scroll_area_OK_QPushButton))


@When("the user clicks on the 'Logarithmic' mapping button1")
def step(context):
    clickButton(waitForObject(names.colortable_scroll_area_log_transform_button_QPushButton))
    clickButton(waitForObject(names.colortable_scroll_area_OK_QPushButton))


@When("the user clicks on the 'EqualArea' mapping button1")
def step(context):
    clickButton(waitForObject(names.colortable_scroll_area_equal_area_transform_button_QPushButton))
    clickButton(waitForObject(names.colortable_scroll_area_OK_QPushButton))


@When("the user clicks on the 'CDF' mapping button1")
def step(context):
    clickButton(waitForObject(names.colortable_scroll_area_cdf_transform_button_QPushButton))
    clickButton(waitForObject(names.colortable_scroll_area_OK_QPushButton))


@When("the user clicks on CDF mapping and select Rayleigh distribution and click OK1")
def step(context):
    clickButton(waitForObject(names.colortable_scroll_area_cdf_transform_button_QPushButton))
    clickButton(waitForObject(names.colortable_scroll_area_pct_range_radiobutton_QRadioButton_2))
    clickButton(waitForObject(names.colortable_scroll_area_OK_QPushButton))


@When("the user clicks on 'Dcip_Object_from_viewport'1")
def step(context):
    mouseClick(waitForObject(names.camera_dock_InSight_IQGLWidget), 789, 284, Qt.NoModifier, Qt.LeftButton)


@When("the user clicks on 'Block_model_object_from_viewport'1")
def step(context):
    mouseClick(waitForObject(names.camera_dock_InSight_IQGLWidget), 607, 245, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.camera_dock_InSight_IQGLWidget), 567, 287, Qt.NoModifier, Qt.LeftButton)


@When("the user click on 'all' checkbox1")
def step(context):
    clickButton(waitForObject(names.block_Model_group_Show_cage_widget_checkbox_QCheckBox))
    clickButton(waitForObject(names.block_Model_group_Show_grid_widget_checkbox_QCheckBox))
    clickButton(waitForObject(names.block_Model_group_Show_axis_widget_checkbox_QCheckBox))
    clickButton(waitForObject(names.block_Model_group_Smooth_widget_checkbox_QCheckBox))


@When("the user click on 'Property Blending checkbox'1")
def step(context):
    mouseClick(waitForObject(names.params_scroll_area_CoRendering_group_QGroupBox), 17, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.coRendering_group_property_selector_widget_combobox_QComboBox), 28, 17, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.coRendering_group_property_selector_widget_combobox_QComboBox, "maginv3d\\_007"), 31, 8, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.coRendering_group_qt_spinbox_lineedit_QLineEdit), 12, 10, Qt.NoModifier, Qt.LeftButton)
    type(waitForObject(names.coRendering_group_QDoubleSpinBox), "<Ctrl+A>")
    type(waitForObject(names.coRendering_group_QDoubleSpinBox), "<NumPad1>")
    type(waitForObject(names.coRendering_group_QDoubleSpinBox), "<NumPad2>")
    mouseClick(waitForObject(names.coRendering_group_property_selector_widget_combobox_QComboBox), 70, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.coRendering_group_property_selector_widget_combobox_QComboBox, "maginv3d\\_010"), 58, 5, Qt.NoModifier, Qt.LeftButton)
    doubleClick(waitForObject(names.coRendering_group_qt_spinbox_lineedit_QLineEdit), 16, 9, Qt.NoModifier, Qt.LeftButton)
    type(waitForObject(names.coRendering_group_QDoubleSpinBox), "<Ctrl+A>")
    type(waitForObject(names.coRendering_group_QDoubleSpinBox), "<NumPad1>")
    type(waitForObject(names.coRendering_group_QDoubleSpinBox), "<NumPad5>")
    mouseClick(waitForObject(names.coRendering_group_property_selector_widget_combobox_QComboBox), 10, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.coRendering_group_property_selector_widget_combobox_QComboBox, "maginv3d\\_010 (copy)"), 33, 10, Qt.NoModifier, Qt.LeftButton)
    doubleClick(waitForObject(names.coRendering_group_qt_spinbox_lineedit_QLineEdit), 5, 11, Qt.NoModifier, Qt.LeftButton)
    type(waitForObject(names.coRendering_group_QDoubleSpinBox), "<Ctrl+A>")
    type(waitForObject(names.coRendering_group_QDoubleSpinBox), "<NumPad2>")
    type(waitForObject(names.coRendering_group_QDoubleSpinBox), "<NumPad5>")


@Then("verify the actual viewport image matches with expected 'Visual_Blockmodel_Propertyblending_maginv3d_010_100%_4.4'1")
def step(context):
    test.vp("Visual_Blockmodel_Propertyblending_maginv3d_010_100%_4.41")


@Then("verify the actual viewport image matches with expected 'Visual_Blockmodel_Propertyblending_maginv3d_010_100%_4.4'12")
def step(context):
    test.vp("Visual_Blockmodel_Propertyblending_maginv3d_010_100%_4.4'12")

@Then("verify the actual viewport image matches with expected 'Visual_Blockmodel_Propertyblending_maginv3d010_25%_4.4'1")
def step(context):
    type(waitForObject(names.coRendering_group_QDoubleSpinBox), "<Toggle Media Play/Pause>")
    test.vp("Visual_Blockmodel_Propertyblending_maginv3d010_25%_4.4'1")


@Then("verify the actual viewport image matches with expected 'Visual_Blockmodel_propertyblending_maginv3d_010(copy)_4.4'1")
def step(context):
    test.vp("Visual_Blockmodel_propertyblending_maginv3d_010(copy)_4.4'1")

@Then("verify the actual viewport image matches with expected 'Visual_Blockmodel_Propertyblending_maginv3d010(copy)_100%_4.4'1")
def step(context):
    test.vp("Visual_Blockmodel_Propertyblending_maginv3d010(copy)_100%_4.4'1")

@Then("verify the actual viewport image matches with expected 'Visual_Blockmodel_propertyblending_maginv3d010(copy)_25%_4.4'1")
def step(context):
    test.vp("Visual_Blockmodel_propertyblending_maginv3d010(copy)_25%_4.4'1")


@When("the user click on 'Z Section' checkbox1")
def step(context):
    clickButton(waitForObject(names.sections_group_Z_Section_enable_checkbox_QCheckBox))


@When("the user click on 'Z Section' checkbox12")
def step(context):
    clickButton(waitForObject(names.sections_group_Z_Section_enable_checkbox_QCheckBox))


@When("the user click on 'Z Section' checkbox123")
def step(context):
    clickButton(waitForObject(names.sections_group_Z_Section_enable_checkbox_QCheckBox))


@When("the user click on 'Z Section' checkbox1232")
def step(context):
    mouseClick(waitForObject(names.sections_group_Z_Section_widget_label_QLabel), 2, 4, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.sections_group_Z_Section_enable_checkbox_QCheckBox))


@Then("verify the actual viewport image matches with expected 'Visual_Blockmodel_datacolourspanel_logarithmic_mapping_50_200_4.4'1")
def step(context):
    test.vp("Visual_Blockmodel_datacolourspanel_logarithmic_mapping_50_200_4.4'1")


@When("the user click on viewport one1")
def step(context):
    sendEvent("QMouseEvent", waitForObject(names.mainDialog_tree_dock_QTabBar_3), QEvent.MouseButtonPress, 25, 18, Qt.LeftButton, 1, 0)
    sendEvent("QMouseEvent", waitForObject(names.mainDialog_tree_dock_QTabBar), QEvent.MouseButtonRelease, 28, 18, Qt.LeftButton, 0, 0)


@When("the user resize the viewport one1")
def step(context):
    sendEvent("QMouseEvent", waitForObject(names.camera_dock_lbl_title_QLabel), QEvent.MouseButtonPress, 77, 11, Qt.LeftButton, 1, 0)
    sendEvent("QMoveEvent", waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport), 363, 66, 440, 77)
    sendEvent("QMoveEvent", waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport), 357, 77, 434, 88)
    sendEvent("QMoveEvent", waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport), 356, 226, 433, 237)
    sendEvent("QMoveEvent", waitForObject(names.viewport2_dock_GLWindow_InSight_IGLWindow3D), 397, 215, 433, 239)
    sendEvent("QMoveEvent", waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport), 356, 229, 433, 241)
    sendEvent("QMoveEvent", waitForObject(names.viewport2_dock_GLWindow_InSight_IGLWindow3D), 430, 198, 433, 241)
    sendEvent("QMoveEvent", waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport), 356, 231, 433, 242)
    sendEvent("QMoveEvent", waitForObject(names.viewport2_dock_GLWindow_InSight_IGLWindow3D), 517, 154, 433, 242)
    sendEvent("QMoveEvent", waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport), 356, 232, 433, 243)
    sendEvent("QMoveEvent", waitForObject(names.viewport2_dock_GLWindow_InSight_IGLWindow3D), 619, 102, 433, 243)
    sendEvent("QMoveEvent", waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport), 356, 233, 433, 245)
    sendEvent("QMoveEvent", waitForObject(names.viewport2_dock_GLWindow_InSight_IGLWindow3D), 679, 72, 433, 246)
    sendEvent("QMoveEvent", waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport), 356, 235, 433, 247)
    sendEvent("QMoveEvent", waitForObject(names.viewport2_dock_GLWindow_InSight_IGLWindow3D), 698, 63, 433, 247)
    sendEvent("QMoveEvent", waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport), 356, 238, 433, 249)
    sendEvent("QMoveEvent", waitForObject(names.viewport2_dock_GLWindow_InSight_IGLWindow3D), 702, 63, 433, 249)


@When("the user mousepress the viewport title1")
def step(context):
    pass


@When("the user click on make viewport two visible1")
def step(context):
    pass


@When("the user click and drag viewport two1")
def step(context):
    pass


@When("the user click on viewport one11")
def step(context):
    sendEvent("QMouseEvent", waitForObject(names.mainDialog_tree_dock_QTabBar_3), QEvent.MouseButtonPress, 29, 21, Qt.LeftButton, 1, 0)
    sendEvent("QMouseEvent", waitForObject(names.mainDialog_tree_dock_QTabBar), QEvent.MouseButtonRelease, 29, 21, Qt.LeftButton, 0, 0)
    sendEvent("QMouseEvent", waitForObject(names.camera_dock_lbl_title_QLabel), QEvent.MouseButtonPress, 168, 12, Qt.LeftButton, 1, 0)
    sendEvent("QMoveEvent", waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport), 379, 118, 547, 130)
    sendEvent("QMoveEvent", waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport), 367, 224, 535, 236)
    sendEvent("QMoveEvent", waitForObject(names.viewport2_dock_GLWindow_InSight_IGLWindow3D), 397, 215, 534, 244)
    sendEvent("QMoveEvent", waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport), 366, 234, 534, 251)
    sendEvent("QMoveEvent", waitForObject(names.viewport2_dock_GLWindow_InSight_IGLWindow3D), 430, 198, 534, 251)
    sendEvent("QMoveEvent", waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport), 365, 239, 533, 254)
    sendEvent("QMoveEvent", waitForObject(names.viewport2_dock_GLWindow_InSight_IGLWindow3D), 506, 160, 533, 255)
    sendEvent("QMoveEvent", waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport), 365, 243, 533, 257)
    sendEvent("QMoveEvent", waitForObject(names.viewport2_dock_GLWindow_InSight_IGLWindow3D), 621, 101, 533, 257)
    sendEvent("QMoveEvent", waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport), 365, 245, 533, 258)
    sendEvent("QMoveEvent", waitForObject(names.viewport2_dock_GLWindow_InSight_IGLWindow3D), 677, 73, 533, 258)
    sendEvent("QMoveEvent", waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport), 365, 246, 533, 258)
    sendEvent("QMoveEvent", waitForObject(names.viewport2_dock_GLWindow_InSight_IGLWindow3D), 698, 63, 533, 258)
    sendEvent("QMoveEvent", waitForObject(names.viewport2_dock_GLWindow_InSight_IGLWindow3D), 702, 63, 533, 258)
    sendEvent("QMouseEvent", waitForObject(names.mainDialog_InSight_IMain), QEvent.MouseButtonPress, 701, 310, Qt.LeftButton, 1, 0)
    sendEvent("QMoveEvent", waitForObject(names.viewport2_dock_GLWindow_InSight_IGLWindow3D), 864, 63, 863, 321)
    sendEvent("QMoveEvent", waitForObject(names.viewport2_dock_GLWindow_InSight_IGLWindow3D), 885, 63, 884, 320)
    sendEvent("QMoveEvent", waitForObject(names.viewport2_dock_GLWindow_InSight_IGLWindow3D), 964, 63, 963, 315)
    sendEvent("QMoveEvent", waitForObject(names.viewport2_dock_GLWindow_InSight_IGLWindow3D), 950, 63, 949, 319)
    mouseDrag(waitForObject(names.mainDialog_InSight_IMain), 701, 310, 248, -14, 1, Qt.LeftButton)


@When("the user clicks on the 'link viewports' button1")
def step(context):
    mouseClick(waitForObject(names.viewport2_dock_InSight_IQGLWidget), 426, 198, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.viewport2_dock_lbl_title_QLabel), 464, 6, Qt.NoModifier, Qt.LeftButton)


@Then("verify the actual viewport image matches with expected 'Visual_Blockmodels_datacolourspanel_linearmapping_4.4'1")
def step(context):
    test.vp("Visual_Blockmodels_datacolourspanel_linearmapping_4.4'1")


@Then("verify the actual viewport image matches with expected 'Visual_Blockmodels_datacolourspanel_logarithmicmapping_4.4'1")
def step(context):
    test.vp("Visual_Blockmodels_datacolourspanel_logarithmicmapping_4.4")


@Then("verify the actual viewport image matches with expected 'Visual_Blockmodel_datacolourspanel_rayleighmapping_4.4'1")
def step(context):
    test.vp("Visual_Blockmodel_datacolourspanel_rayleighmapping_4.41")


@Then("verify the actual viewport image matches with expected 'Visual_Blockmodels_datacolours_Linearmapping_0_200_4.4'1")
def step(context):
    test.vp("Visual_Blockmodels_datacolours_Linearmapping_0_200_4.4'1")

@Then("verify the actual viewport image matches with expected 'Visual_Blockmodels_viewport_logarithmicmapping_50_200_4.4'1")
def step(context):
    test.vp("Visual_Blockmodels_viewport_logarithmicmapping_50_200_4.4'1")

@Then("verify the actual viewport image matches with expected 'Visual_Blockmodel_datacolourspanel_EQM_0_6_4.4'1")
def step(context):
    test.vp("Visual_Blockmodel_datacolourspanel_EQM_0_6_4.4'1")

@Then("verify the actual viewport image matches with expected 'Visual_Blockmodels_datacolourspanel_CDF_50.5_45_4.4'1")
def step(context):
    test.vp("Visual_Blockmodels_datacolourspanel_CDF_50.5_45_4.4'1")

@Then("verify the actual viewport image matches with expected 'Visual_Blockmodel_datacolourspanel_releighmapping_100_4.4'1")
def step(context):
    test.vp("Visual_Blockmodel_datacolourspanel_releighmapping_100_4.4'1")


@When("the user draw the arbitrary section1")
def step(context):
    viewport = waitForObject(names.camera_dock_InSight_IQGLWidget)
    rect = viewport.geometry

    start_x = round(rect.width / 2)
    start_y = round(rect.height / 3)
    end_x   = round(rect.width / 2)
    end_y   = round(3 * rect.height / 4)

    dx = end_x - start_x
    dy = end_y - start_y

    test.log(f"Starting Slice from ({start_x},{start_y}) with delta ({dx},{dy})")

    mouseDrag(waitForObject(names.camera_dock_InSight_IQGLWidget), start_x, start_y, end_x, end_y, 1, Qt.LeftButton)


# @When("the user enter '1' '30' , '30' '60' and '1' '30'1")
# def step(context):
#     type(waitForObject(names.volume_group_Clip_by_volume_widget_checkbox_QCheckBox), " ")
#     sendEvent("QWheelEvent", waitForObject(names.params_scroll_area_Sections_group_QGroupBox), 264, 11, -120, 0, 2)
#     sendEvent("QWheelEvent", waitForObject(names.sections_group_V_Section_widget_slider_QSlider), 104, 12, -120, 0, 2)
#     sendEvent("QWheelEvent", waitForObject(names.sections_group_V_Section_widget_slider_QSlider), 104, 12, -360, 0, 2)
#     sendEvent("QWheelEvent", waitForObject(names.params_scroll_area_Arbitrary_Section_group_QGroupBox), 314, 4, -120, 0, 2)
#     sendEvent("QWheelEvent", waitForObject(names.volume_group_Show_volume_widget_InSight_IBoolParameterWidget), 294, 2, -120, 0, 2)
#     sendEvent("QWheelEvent", waitForObject(names.volume_group_76_QLabel), 6, 7, -120, 0, 2)
#     doubleClick(waitForObject(names.volume_group_qt_spinbox_lineedit_QLineEdit), 14, 18, Qt.NoModifier, Qt.LeftButton)
#     type(waitForObject(names.volume_group_QSpinBox), "<NumPad1>")
#     mouseClick(waitForObject(names.volume_group_qt_spinbox_lineedit_QLineEdit_2), 15, 12, Qt.NoModifier, Qt.LeftButton)
#     type(waitForObject(names.volume_group_76_QSpinBox), "<Ctrl+A>")
#     type(waitForObject(names.volume_group_76_QSpinBox), "<NumPad3>")
#     type(waitForObject(names.volume_group_76_QSpinBox), "<NumPad0>")
#     mouseClick(waitForObject(names.volume_group_qt_spinbox_lineedit_QLineEdit_3), 9, 16, Qt.NoModifier, Qt.LeftButton)
#     type(waitForObject(names.volume_group_QSpinBox_2), "<Ctrl+A>")
#     type(waitForObject(names.volume_group_QSpinBox_2), "<NumPad3>")
#     type(waitForObject(names.volume_group_QSpinBox_2), "<NumPad0>")
#     mouseClick(waitForObject(names.volume_group_qt_spinbox_lineedit_QLineEdit_4), 8, 11, Qt.NoModifier, Qt.LeftButton)
#     type(waitForObject(names.volume_group_111_QSpinBox), "<Ctrl+A>")
#     type(waitForObject(names.volume_group_111_QSpinBox), "<NumPad6>")
#     type(waitForObject(names.volume_group_111_QSpinBox), "<NumPad0>")
#     mouseClick(waitForObject(names.volume_group_qt_spinbox_lineedit_QLineEdit_5), 6, 11, Qt.NoModifier, Qt.LeftButton)
#     type(waitForObject(names.volume_group_QSpinBox_3), "<Ctrl+A>")
#     type(waitForObject(names.volume_group_QSpinBox_3), "<NumPad6>")
#     type(waitForObject(names.volume_group_QSpinBox_3), "<NumPad0>")
#     type(waitForObject(names.volume_group_QSpinBox_3), "<NumPad0>")
#     type(waitForObject(names.volume_group_QSpinBox_3), "<NumPad0>")
#     type(waitForObject(names.volume_group_QSpinBox_3), "<NumPad/>")
#     type(waitForObject(names.volume_group_QSpinBox_3), "<NumPadNumLock>")
#     type(waitForObject(names.volume_group_QSpinBox_3), "0")
#     sendEvent("QWheelEvent", waitForObject(names.volume_group_Z_widget_label_QLabel), 114, 0, 120, 0, 2)
#     doubleClick(waitForObject(names.volume_group_qt_spinbox_lineedit_QLineEdit_6), 13, 3, Qt.NoModifier, Qt.LeftButton)
#     type(waitForObject(names.volume_group_40_QSpinBox), "<NumPadPgUp>")
#     type(waitForObject(names.volume_group_40_QSpinBox), "<NumPadIns>")
#     scrollTo(waitForObject(names.volume_group_Z_widget_span_slider_QxtSpanSlider), 1)
#     scrollTo(waitForObject(names.volume_group_Z_widget_span_slider_QxtSpanSlider), 1)
#     sendEvent("QWheelEvent", waitForObject(names.volume_group_V_widget_span_slider_QxtSpanSlider), 32, 16, -120, 0, 2)
#     sendEvent("QWheelEvent", waitForObject(names.volume_group_QFrame), 255, 166, -120, 0, 2)
#     sendEvent("QWheelEvent", waitForObject(names.volume_group_save_padding_button_QPushButton), 94, 2, -120, 0, 2)
#     sendEvent("QWheelEvent", waitForObject(names.volume_group_load_full_volume_button_QPushButton), 94, 2, -240, 0, 2)


@When("the user draw the arbitrary section11")
def step(context):
    mouseDrag(waitForObject(names.camera_dock_InSight_IQGLWidget), 508, 168, 3, 260, 1, Qt.LeftButton)


@When("the user draw the arbitrary section112")
def step(context):
    mouseDrag(waitForObject(names.camera_dock_InSight_IQGLWidget), 526, 130, -14, 341, 1, Qt.LeftButton)
    sendEvent("QMouseEvent", waitForObject(names.mainDialog_main_menu_QMenuBar), QEvent.MouseButtonRelease, 1870, 1, Qt.LeftButton, 0, 0)


@When("the user sets the transparency to '0.5' for 'Octree'1")
def step(context):
    clickButton(waitForObject(names.octree_Grid_group_Show_cage_widget_checkbox_QCheckBox))
    clickButton(waitForObject(names.octree_Grid_group_Show_grid_widget_checkbox_QCheckBox))
    clickButton(waitForObject(names.octree_Grid_group_Show_cage_widget_checkbox_QCheckBox))
    clickButton(waitForObject(names.octree_Grid_group_Show_grid_widget_checkbox_QCheckBox))
    clickButton(waitForObject(names.octree_Grid_group_Show_axis_widget_checkbox_QCheckBox))
    clickButton(waitForObject(names.octree_Grid_group_Smooth_widget_checkbox_QCheckBox))

def find_and_expand(tree_view, parent, target_text):
    """
    Recursively search for a child with text == target_text under parent,
    expanding nodes as needed using the tree view.
    """
    children = [child for child in parent.children() if child.typeName() == "QModelIndex"]
    for child in children:
        if child.text == target_text:
            return child
        # Expand using tree view if collapsed
        if not isExpanded(child):
            expandItem(tree_view, child)
            snooze(0.3)
        result = find_and_expand(tree_view, child, target_text)
        if result:
            return result
    return None

@When("the user enables checkbox for '|any|' under Workspace")
def step(context, object_name):
    workspace_root = waitForObjectExists(names.filter_widget_Workspace_QModelIndex_2)
    object_ref = {
        "type": "QModelIndex",
        "container": workspace_root,
        "text": object_name,
        "column": 0
    }
    index = waitForObject(object_ref)
    # Toggle checkbox (use leftClick if checkbox appears next to text)
    mouseClick(index, 5, 5, Qt.LeftButton)  # Adjust x,y if checkbox offset differs
    test.log(f"Enabled checkbox for '{object_name}'")

        
@When("the user enable checkbox for '|any|'")
def step(context, object_name):
    workspace_root = waitForObjectExists(names.filter_widget_Workspace_QModelIndex_2)
    object_ref = {
        "type": "QModelIndex",
        "container": workspace_root,
        "text": object_name,
        "column": 0
    }
    index = waitForObject(object_ref)
    # Toggle checkbox (use leftClick if checkbox appears next to text)
    mouseClick(index, 5, 5, Qt.LeftButton)  # Adjust x,y if checkbox offset differs
    test.log(f"Enabled checkbox for '{object_name}'")


@When("the user enables checkbox for '|any|' under '|any|'")
def step(context, expand_name, checkbox_name):
    """
    Expands a tree node under Workspace and enables a checkbox for its child.
    Works reliably with Squish QTreeView.
    """

    # Step 1: Ensure Workspace root is visible
    workspace_root = waitForObjectExists(names.filter_widget_Workspace_QModelIndex_2)
    test.log(f"Workspace node located: {workspace_root}")

    # Step 2: Get the parent node dynamically
    parent_obj = getattr(names, f"workspace_{expand_name}_QModelIndex")

    # Step 3: Expand the parent node using Squish API
    if not isExpanded(parent_obj):
        expand(parent_obj)
        snooze(0.5)  # slight delay to ensure children are loaded
        test.log(f"Expanded node '{expand_name}' under Workspace.")

    # Step 4: Locate the child checkbox item
    checkbox_obj = getattr(names, f"{expand_name.lower()}_{checkbox_name}_QModelIndex")
    checkbox_obj = waitForObjectExists(checkbox_obj)
    test.log(f"Located checkbox '{checkbox_name}' under '{expand_name}'.")

    # Step 5: Enable the checkbox
    if not isChecked(checkbox_obj):
        mouseClick(checkbox_obj, 5, 5, Qt.LeftButton)
        test.log(f"Checkbox '{checkbox_name}' activated.")
    else:
        test.log(f"Checkbox '{checkbox_name}' was already active.")


@Then("verify the actual viewport image matches with expected 'Visual_Octree_orientation_tablet_10_10_4.4'1")
def step(context):
    test.vp("Visual_Octree_orientation_tablet_10_10_4.4")


@When("the user pick datacolours pannel1")
def step(context):
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Octree\\_Mesh"), -5, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Octree\\_Mesh.distance\\_to\\_drillholes"), 10, 12, Qt.NoModifier, Qt.LeftButton)


@Then("verify the actual viewport image matches with expected 'Visual_Octree_viewport_Logmapping_50_200'1")
def step(context):
    test.vp("Visual_Octree_viewport_Logmapping_50_200")


@Then("verify the actual viewport image matches with expected 'Visual_Octree_datacolourspanel_logarithmicmapping_50_200_4.4'1")
def step(context):
    test.vp("Visual_Octree_datacolourspanel_logarithmicmapping_50_200_4.4")


@When("the user click on viewport one111")
def step(context):
    sendEvent("QMouseEvent", waitForObject(names.mainDialog_Viewport2_dock_QTabBar), QEvent.MouseButtonPress, 20, 6, Qt.LeftButton, 1, 0)
    sendEvent("QMouseEvent", waitForObject(names.mainDialog_camera_dock_QTabBar_3), QEvent.MouseButtonRelease, 20, 6, Qt.LeftButton, 0, 0)


@When("the user click and drag viewport two111")
def step(context):
    sendEvent("QMouseEvent", waitForObject(names.camera_dock_lbl_title_QLabel), QEvent.MouseButtonPress, 276, 7, Qt.LeftButton, 1, 0)
    sendEvent("QMoveEvent", waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport), 284, 263, 561, 273)
    sendEvent("QMoveEvent", waitForObject(names.viewport2_dock_GLWindow_InSight_IGLWindow3D), 430, 63, 561, 273)
    sendEvent("QMoveEvent", waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport), 282, 263, 560, 273)
    sendEvent("QMoveEvent", waitForObject(names.viewport2_dock_GLWindow_InSight_IGLWindow3D), 504, 63, 559, 273)
    sendEvent("QMoveEvent", waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport), 280, 263, 559, 273)
    sendEvent("QMoveEvent", waitForObject(names.viewport2_dock_GLWindow_InSight_IGLWindow3D), 696, 63, 559, 273)
    sendEvent("QMoveEvent", waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport), 275, 259, 554, 269)
    sendEvent("QMoveEvent", waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport), 183, 257, 462, 267)
    sendEvent("QMoveEvent", waitForObject(names.viewport2_dock_GLWindow_InSight_IGLWindow3D), 700, 63, 462, 267)
    snooze(5)

@Then("verify the actual viewport image matches with expected 'Visual_DCIP_looksouth_4.5.1'1")
def step(context):
    test.vp("Visual_DCIP_looksouth_4.5.1_1")


@Then("verify the actual viewport image matches with expected 'Visual_DCIP_Southparallelview_4.5.1'1")
def step(context):
    test.vp("Visual_DCIP_Southparallelview_4.5.1_1")

@Then("verify the actual viewport image matches with expected 'Visual_DCIP_southperspectiveview_4.5.1'1")
def step(context):
    test.vp("Visual_DCIP_southperspectiveview_4.5.1_1")


@Then("verify the actual viewport image matches with expected 'Visual_Blockmodels_datacolourspanel_linearmapping_4.4'11")
def step(context):
    test.vp("Visual_Blockmodels_datacolourspanel_linearmapping_4.4'1_1")

@Then("verify the actual viewport image matches with expected 'Visual_Blockmodels_datacolourspanel_logarithmicmapping_4.4'11")
def step(context):
    test.vp("Visual_Blockmodels_datacolourspanel_logarithmicmapping_4.4'1_1")
    type(waitForObject(names.colortable_scroll_area_log_transform_button_QPushButton), "<Tab>")
    type(waitForObject(names.colortable_scroll_area_equal_area_transform_button_QPushButton), "<CapsLock>")


@Then("verify the actual viewport image matches with expected 'Visual_Blockmodels_datacolourspanel_linearmapping_4.4'12")
def step(context):
    test.vp("Visual_Blockmodels_datacolourspanel_linearmapping_4.4_1")

@Then("verify the actual viewport image matches with expected 'Visual_Blockmodels_datacolourspanel_logarithmicmapping_4.4'21")
def step(context):
    test.vp("Visual_Blockmodels_datacolourspanel_logarithmicmapping_4.4_1")
    test.vp("Visual_Blockmodels_datacolourspanel_logarithmicmapping_4.4_2")


@Then("verify the actual viewport image matches with expected 'Visual_Blockmodel_datacolourspanel_rayleighmapping_4.4'13")
def step(context):
    test.vp("Visual_Blockmodel_datacolourspanel_rayleighmapping_4.4_1")

@Then("verify the actual viewport image matches with expected 'Visual_Blockmodels_datacolours_Linearmapping_0_200_4.4'14")
def step(context):
    sendEvent("QWheelEvent", waitForObject(names.camera_dock_InSight_IQGLWidget), 777, 540, 120, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.camera_dock_InSight_IQGLWidget), 777, 540, 120, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.camera_dock_InSight_IQGLWidget), 777, 540, 240, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.camera_dock_InSight_IQGLWidget), 777, 540, -120, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.camera_dock_InSight_IQGLWidget), 777, 540, -120, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.camera_dock_InSight_IQGLWidget), 777, 540, -120, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.camera_dock_InSight_IQGLWidget), 777, 540, -120, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.camera_dock_InSight_IQGLWidget), 777, 540, 120, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.colortable_scroll_area_color_image_label_QCustomPlot_2), 155, 57, 120, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.colortable_scroll_area_color_image_label_QCustomPlot_2), 155, 57, -120, 0, 2)
    mouseClick(waitForObject(names.colortable_scroll_area_color_image_label_QCustomPlot_2), 155, 57, Qt.NoModifier, Qt.LeftButton)
    sendEvent("QWheelEvent", waitForObject(names.colortable_scroll_area_color_image_label_QCustomPlot_2), 155, 57, 120, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.colortable_scroll_area_color_image_label_QCustomPlot_2), 155, 57, 120, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.colortable_scroll_area_color_image_label_QCustomPlot_2), 155, 57, -120, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.colortable_scroll_area_color_image_label_QCustomPlot_2), 155, 57, -120, 0, 2)
    test.vp("Visual_Blockmodels_datacolours_Linearmapping_0_200_4.4_1")

@Then("verify the actual viewport image matches with expected 'Visual_Blockmodel_datacolourspanel_logarithmic_mapping_50_200_4.4'15")
def step(context):
    test.vp("Visual_Blockmodel_datacolourspanel_logarithmic_mapping_50_200_4.4_1")


@Then("verify the actual viewport image matches with expected 'Visual_Blockmodel_datacolourspanel_rayleighmapping_4.4'134")
def step(context):
    test.vp("Visual_Blockmodel_datacolourspanel_rayleighmapping_4.4_2")

@Then("verify the actual viewport image matches with expected 'Visual_Blockmodels_datacolours_Linearmapping_0_200_4.4'144")
def step(context):
    test.vp("Visual_Blockmodels_datacolours_Linearmapping_0_200_4.4_2")

@Then("verify the actual viewport image matches with expected 'Visual_Blockmodel_datacolourspanel_logarithmic_mapping_50_200_4.4'154")
def step(context):
    test.vp("Visual_Blockmodel_datacolourspanel_logarithmic_mapping_50_200_4.4_2")


@Then("verify the actual viewport image matches with expected 'Visual_Blockmodel_datacolourspanel_rayleighmapping_4.4'543")
def step(context):
    test.vp("Visual_Blockmodel_datacolourspanel_rayleighmapping_4.4_1")


@Then("verify the actual viewport image matches with expected 'Visual_Blockmodel_datacolourspanel_logarithmic_mapping_50_200_4.4'1111")
def step(context):
    test.vp("Visual_Blockmodel_datacolourspanel_logarithmic_mapping_50_200_4.4_X")


@Then("verify the actual viewport image matches with expected 'Visual_Blockmodels_viewport_logarithmicmapping_50_200_4.4'1111")
def step(context):
    sendEvent("QWheelEvent", waitForObject(names.mainDialog_tab_widget_QTabWidget), 890, 3, -120, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.mainDialog_tab_widget_QTabWidget), 890, 4, -120, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.mainDialog_tab_widget_QTabWidget), 890, 4, -120, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.mainDialog_tab_widget_QTabWidget), 896, 4, -120, 0, 2)
    test.vp("Visual_Blockmodels_viewport_logarithmicmapping_50_200_4.4_X")

@Then("verify the actual viewport image matches with expected 'Visual_Blockmodel_datacolourspanel_EQM_0_6_4.4'16")
def step(context):
    test.vp("Visual_Blockmodel_datacolourspanel_EQM_0_6_4.4_X")

@Then("verify the actual viewport image matches with expected 'Visual_Blockmodels_datacolourspanel_CDF_50.5_45_4.4'17")
def step(context):
    test.vp("Visual_Blockmodels_datacolourspanel_CDF_50.5_45_4.4_X")

@Then("verify the actual viewport image matches with expected 'Visual_Blockmodel_datacolourspanel_releighmapping_100_4.4'18")
def step(context):
    test.vp("Visual_Blockmodel_datacolourspanel_releighmapping_100_4.4_X")


@When("the user selects Missi group and Topography from the Objects panel1")
def step(context):
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Geology"), -5, 15, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Geology.2\\_Missi\\_Group\\_Fluvial\\_sediments"), 4, 11, Qt.NoModifier, Qt.LeftButton)


@When("the user selects Missi group and Topography from the Objects panel11")
def step(context):
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Geology"), -8, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Geology.2\\_Missi\\_Group\\_Fluvial\\_sediments"), 6, 13, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Topography"), -7, 13, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Topography.Topography"), 6, 13, Qt.NoModifier, Qt.LeftButton)


@When("the user selects Topography from the Objects panel for Magnetics1")
def step(context):
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Geophysics"), -9, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Geophysics.Magnetics"), -11, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.tree_dock_filter_widget_InSight_IObjectTreeView, "Workspace.Geophysics.Magnetics.Fixed-wing (cropduster) - Aeromag"), 6, 11, Qt.NoModifier, Qt.LeftButton)


@When("the user scrolls down to the end of the Geoscience Integrator panel1")
def step(context):
    sendEvent("QMouseEvent", waitForObject(names.tree_dock_filter_widget_InSight_IObjectTreeView), QEvent.MouseButtonPress, 104, 75, Qt.LeftButton, 1, 0)
    scrollTo(waitForObject(names.geoscienceINTEGRATOR_dock_QScrollBar), 691)
