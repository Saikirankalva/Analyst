import names

@When("the user resize the viewport one")
# def step(context):
#     # # from edit_window_size import resize_window
#     # # resize_window(waitForObjectExists(names.mainDialog_camera_dock_InSight_IDockWidget), 524.5, 646)
#     # obj = waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport)
#     # # Press mouse at initial position (top-left corner or resize handle area)
#     # sendEvent("QMouseEvent", obj, QEvent.MouseButtonPress, 360, 230, Qt.LeftButton, 1, 0)
#     # # Move to final position (dragging to resize)
#     # sendEvent("QMouseEvent", obj, QEvent.MouseMove, 700, 250, Qt.LeftButton, 1, 0)
#     # # Release mouse to complete resize
#     # sendEvent("QMouseEvent", obj, QEvent.MouseButtonRelease, 700, 250, Qt.LeftButton, 0, 0
#     # Step 1: Click on the viewport tab to make it visible
#     # Step 1: Click on the tab with text "Viewport"
#     sendEvent("QMouseEvent", waitForObject(names.mainDialog_tree_dock_QTabBar_3), QEvent.MouseButtonPress, 29, 21, Qt.LeftButton, 1, 0)
#
#     # Step 2: Get the viewport object and its size
#     viewport = waitForObject(names.mainDialog_camera_dock_InSight_IDockWidgetViewport)
#     rect = viewport.geometry
#
#     # Use attributes instead of methods
#     width = rect.width
#     height = rect.height
#
#     # Step 3: Get the title bar object (drag handle)
#     title_bar = waitForObject(names.camera_dock_lbl_title_QLabel)
#
#     # Step 4: Drag logic - move by 1/3rd of width and height
#     drag_x = int(width / 6)
#     drag_y = int(height / 6)
#     resz_x = int(width)
#     resz_y = int(height / 2)
#
#     sendEvent("QMouseEvent", title_bar, QEvent.MouseButtonPress, 10, 10, Qt.LeftButton, 1, 0)
#     sendEvent("QMouseEvent", viewport, QEvent.MouseMove, drag_x, drag_y, Qt.LeftButton, 1, 0)
#     sendEvent("QMouseEvent", viewport, QEvent.MouseButtonRelease, drag_x, drag_y, Qt.LeftButton, 0, 0)
#
#     test.log(f"Dragged viewport by one-third of size: ({drag_x}, {drag_y})")
#     snooze(2)
#     from edit_window_size import resize_window
#     resize_window(waitForObjectExists(names.mainDialog_camera_dock_InSight_IDockWidget), resz_x, resz_y)
#     # resize_window(waitForObjectExists(names.viewport2_dock_InSight_IQGLWidget), resz_y, resz_x)
def step_adjust_viewports(context):
    v1 = waitForObjectExists(names.mainDialog_camera_dock_InSight_IDockWidgetViewport)
    v2 = waitForObjectExists(names.mainDialog_Viewport2_dock_InSight_IDockWidgetViewport)
    g1 = v1.geometry
    g2 = v2.geometry
    total_width = g1.width + g2.width
    new_width = int(total_width / 2) - 5
    new_height = max(g1.height, g2.height)
    v1.setGeometry(0, 0, new_width, new_height)
    v2.setGeometry(new_width + 5, 0, new_width, new_height)
    test.log("Viewports resized and used both geometries.")
  

@When("the user mousepress the viewport title")
def step(context):
    waitForObject(names.mainDialog_camera_dock_InSight_IDockWidget)
    dock_widget = waitForObject(names.mainDialog_camera_dock_InSight_IDockWidget)
    dock_widget.setFloating(True)
    snooze(0.5)
    
@When("the user click on make viewport two visible")
def step(context):
    doubleClick(waitForObject(names.viewport2_dock_lbl_title_QLabel), 657, 17, Qt.NoModifier, Qt.LeftButton)
    
@When("the user click and drag viewport two")
def step(context):
    sendEvent("QMouseEvent", waitForObject(names.mainDialog_Viewport2_dock_InSight_IDockWidgetViewport), QEvent.MouseButtonPress, 2, 100, Qt.LeftButton, 1, 0)
    sendEvent("QMouseEvent", waitForObject(names.mainDialog_Viewport2_dock_InSight_IDockWidgetViewport), QEvent.MouseButtonRelease, 2, 200, Qt.LeftButton, 0, 0)
