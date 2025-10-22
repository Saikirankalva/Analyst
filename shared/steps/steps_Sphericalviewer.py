import names

@When("the user click on select spherical viewport")
def step(context):
    snooze(2)
    sendEvent("QMouseEvent", waitForObject(names.mainDialog_tree_dock_QTabBar), QEvent.MouseButtonPress, 257, 6, Qt.LeftButton, 1, 0)
    sendEvent("QMouseEvent", waitForObject(names.mainDialog_tree_dock_QTabBar_2), QEvent.MouseButtonRelease, 257, 6, Qt.LeftButton, 0, 0)

@When("the user pick datacolours pannel")
def step(context):
    sendEvent("QMouseEvent", waitForObject(names.mainDialog_colortable_dock_QDockWidget), QEvent.MouseButtonPress, 53, 12, Qt.LeftButton, 1, 0)
    sendEvent("QMouseEvent", waitForObject(names.mainDialog_colortable_dock_QDockWidget), QEvent.MouseButtonRelease, 53, 12, Qt.LeftButton, 0, 0)

@When("the user click on viewport one")
def step(context):
    sendEvent("QMouseEvent", waitForObject(names.mainDialog_tree_dock_QTabBar_3), QEvent.MouseButtonPress, 50, 10, Qt.LeftButton, 1, 0)
    sendEvent("QMouseEvent", waitForObject(names.mainDialog_tree_dock_QTabBar), QEvent.MouseButtonRelease, 50, 9, Qt.LeftButton, 0, 0)

@When("the user click and hide the 2D profiler")
def step(context):
    sendEvent("QMouseEvent", waitForObject(names.mainDialog_tree_dock_QTabBar_3), QEvent.MouseButtonPress, 125, 13, Qt.LeftButton, 1, 0)
    sendEvent("QMouseEvent", waitForObject(names.mainDialog_tree_dock_QTabBar_4), QEvent.MouseButtonRelease, 125, 11, Qt.LeftButton, 0, 0)
    clickButton(waitForObject(names.o2DProfileViewer_dock_QPushButton))
    
@When("the user click on change background colour")
def step(context):
    clickButton(waitForObject(names.scrollAreaWidgetContents_colour_pick_button_QPushButton_2))
    mouseClick(waitForObject(names.basic_colors_QWellArray_2), 211, 133, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.select_viewport_background_colour_OK_QPushButton))

@When("the user change background colour back to default")
def step(context):
    clickButton(waitForObject(names.scrollAreaWidgetContents_colour_pick_button_QPushButton_2))
    mouseClick(waitForObject(names.basic_colors_QWellArray_2), 18, 8, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.select_viewport_background_colour_OK_QPushButton))
    