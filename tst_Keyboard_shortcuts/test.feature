Feature: GA Pro Geophysics - keyboard shortcuts
    As a user I want to be able to use the keyboard shortcuts in Analyst.

    Scenario: Verify user is able to create Surfaces QA-1864
		Given the Analyst application is started with '--geophysics' option
#        Then verify the actual viewport image matches with expected 'GA_Home_page_4.5'
		When the user draws the 'Surfaces'
		Then verify the actual viewport image matches with expected 'GA_DrawSurface_4.5.2'

	Scenario: Verify user is able to create Curves QA-1865
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		When the user draws the 'Curves'
		And the user Pick colour
		Then verify the actual viewport image matches with expected 'GA_DrawCurve_4.5.2'

  	Scenario: Verify user is able to create points QA-1863
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
        When the user draws the 'points'
        And the user Pick colour
        Then verify the actual viewport image matches with expected 'GA_DrawPoint_4.5.2'

	Scenario: Verify user is able to create Label QA-1902
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		When the user draws the 'points'
		And the user use shortcut to create Lable
		And the user Pick colour
		Then verify the actual viewport image matches with expected 'GA_CreateLable_4.5.2'

	Scenario: Verify user is able to create tape Measure QA-1903
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		When the user draws the 'points'
		And the user create the tape Measure
		And the user Pick colour
		Then verify the actual viewport image matches with expected 'GA_createTapeMeasure_points_4.5.2'

	Scenario: Verify user is able to zoom in and zoom out using keyboard buttons QA-1905
	    When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
	    When the user draws the 'Surfaces'
	    And the user chooses center camera and use buttons to zoom in and zoom out
	    And the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
	    And the user draws the 'Curves'
	    And the user Pick colour
	    And the user chooses center camera and use buttons to zoom in and zoom out

	Scenario: Verify user is able to  use keyboard shortcuts for center camera QA-1906
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user draws the 'Surfaces'
		And the user uses shortcut for Centre Camera
		And the user Pick colour
		Then verify the actual viewport image matches with expected 'GA_CentreCamera_surface_4.5.2'

	Scenario: Verify user is able to auto-rotate start and stop using keyboard shortcut QA-1901
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		When the user draws the 'Surfaces'
		And the user Pick colour
		And the user click on action 'Global_View'
		And the user uses shortcut to start and stop auto-rotate about Z-axis in anti-clockwise direction
		Then verify the actual viewport image matches with expected 'GA_auto_rotate_z_axis_acw_4.5.2'
		When the user uses shortcut to increase rotation speed about Z-axis in anti-clockwise direction
		Then verify the actual viewport image matches with expected 'GA_auto_rotate_acw_speed_z_axis_4.5.2'
		When the user uses shortcut to start and stop auto-rotate about Z-axis in clockwise direction
		Then verify the actual viewport image matches with expected 'GA_auto_rotate_base_4.5.2'
		When the user uses shortcut to start and stop auto-rotate about X-axis in upwards direction
		Then verify the actual viewport image matches with expected 'GA_auto_rotate_up_x_axis_4.5.2'
		When the user uses shortcut to start and stop auto-rotate about X-axis in downwards direction
		Then verify the actual viewport image matches with expected 'GA_auto_rotate_base_4.5.2'

	Scenario: Verify user is able to show and hide tape measure using keyboard shortcut QA-1904
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		When the user draws the 'points'
		And the user create the tape Measure
		And the user Pick colour
		And the user uses shortcut to show or hide tape measure
		Then verify the actual viewport image matches with expected 'GA_DrawPoint_4.5.2'
		When the user uses shortcut to show or hide tape measure
		Then verify the actual viewport image matches with expected 'GA_createTapeMeasure_points_4.5.2'

	Scenario: Verify user is able to multi select points using Nodes panel QA-1907
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		When the user draws the 'points'
		And the user multi-selects all points using Nodes panel
		And the user Pick colour
		Then verify the actual viewport image matches with expected 'GA_Points_multi_select_4.5.2'
		When the user draws the 'Curves'
		And the user multi-selects all points using Nodes panel
		And the user Pick colour
		Then verify the actual viewport image matches with expected 'GA_Curves_multi_select_4.5.2'

	Scenario: Verify user is able to use arrow keys to rotate QA-1908
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		When the user draws the 'Surfaces'
		And the user Pick colour
		And the user click on action 'Global_View'
		And the user uses shortcut to rotate using 'Left' arrow key
		Then verify the actual viewport image matches with expected 'GA_rotate_left_key_4.5.2'
		When the user uses shortcut to rotate using 'Right' arrow key
		Then verify the actual viewport image matches with expected 'GA_auto_rotate_base_4.5.2'
		When the user uses shortcut to rotate using 'Up' arrow key
		Then verify the actual viewport image matches with expected 'GA_rotate_right_key_4.5.2'
		When the user uses shortcut to rotate using 'Down' arrow key
		Then verify the actual viewport image matches with expected 'GA_auto_rotate_base_4.5.2'
