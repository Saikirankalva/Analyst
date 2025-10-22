Feature: GA Pro Geophysics - Seismic Reflection
    As a user with an active GA Pro Geophysics license,
    I aim to validate options for Seismic Reflection Objects under Visual Parameters, Data Colors and Objects Panels.


Scenario: Verify that the user can validate Survey designer panel: Seismic reflection - New survey
		Given the Analyst application is started with '--geophysics' option
        Then the menubar is visible
        And verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'Topography.geoh5' to import for GA
        And the user selects Missi group and Topography from the Objects panel
		When the user verify the visibility of survey designer panel
		And the user click on action 'Global_View'
		And the user click on action 'Look_west'
		And the user click 'Seismic reflection' on Survey designer panel
		And the user enter origin '314307' '6073240' and '322' for Survey designer
		And the user enter Azimuth and Dip as '0' and '1000' for Survey designer
		And the user enter number of lines as '1'
		And the user enter line spacing for Survey designer as '400'
		And the user enter station spacing for Survey designer as '100'
		And the user selects the alignment as 'Centre'
		And the user click 'Drape topography' on Survey designer panel
		And the user sets the Dip tolerance value to '80'
		And the user selects the Reflection surfaces as 'All'
		And the user selects the Topography as 'Topography'
		And the user click on Create survey button
		And user pick colour from visual parameters panel
		Then verify the actual viewport image matches with expected 'Visual_Seismic_lookwest_4.4.1'
		When the user click on action 'Look_east'
		Then verify the actual viewport image matches with expected 'Visual_Seismic_lookeast_4.4.1'
		When the user click on action 'View_from_top'
		Then verify the actual viewport image matches with expected 'Visual_Seismic_topview_4.4.1'
		When the user change the node size to '40'
		And the user changes the Node symbol to 'Cube' 'curve_group'
        Then verify the actual viewport image matches with expected 'Visual_Seismic_Cube_4.4.1'
        When the user changes the Node symbol to 'Sphere' 'curve_group'
        Then verify the actual viewport image matches with expected 'Visual_Seismic_Sphere_4.4.1'
        When the user changes the Node symbol to 'Square' 'curve_group'
        Then verify the actual viewport image matches with expected 'Visual_Seismic_Square_4.4.1'
        When the user changes the Node symbol to 'Circle' 'curve_group'
        Then verify the actual viewport image matches with expected 'Visual_Seismic_Circle_4.4.1'
        When the user changes the Node symbol to 'Triangle' 'curve_group'
        Then verify the actual viewport image matches with expected 'Visual_Seismic_Triangle_4.4.1'
        When the user changes the Node symbol to 'Pentagon' 'curve_group'
        Then verify the actual viewport image matches with expected 'Visual_Seismic_Pentagon_4.4.1'
        When the user changes the Node symbol to 'Hexagon' 'curve_group'
        Then verify the actual viewport image matches with expected 'Visual_Seismic_Hexagon_4.4.1'
        When close application


Scenario: Verify that the user can validate Survey designer panel with Existing curve for Seismic reflections
		Given the Analyst application is started with '--geophysics' option
        Then the menubar is visible
        And verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'Topography.geoh5' to import for GA
        And the user selects Missi group and Topography from the Objects panel
		When the user verify the visibility of survey designer panel
		And the user click on action 'Global_View'
		And the user click on action 'Look_west'
		And the user click 'Seismic reflection' on Survey designer panel
		And the user select from 'Existingcurve'
		And the user selects the curve as 'Fixed-wing (cropduster) - Aeromag'
        And the user clicks on the Dropdown to select 'Simple ray path' from list of survey options
		And the user sets the Dip tolerance value to '85'
		And the user scrolls down on the Survey Designer panel
		And the user selects the Reflection surfaces as 'Missi_Group'
		And the user selects the Topography as 'Topography'
		And the user click on Create survey button
		And user pick colour from visual parameters panel
		And the user zooms in using mouse scroll
		Then verify the actual viewport image matches with expected 'Visual_Seismic_reflection_Existing_curve_Parallel_view_4.4.1'
		When close application

Scenario: Verify that the user can validate Survey designer panel with Surfaces only for Seismic reflection
		Given the Analyst application is started with '--geophysics' option
        Then the menubar is visible
        And verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'Topography.geoh5' to import for GA
        And the user selects Topography from the Objects panel for Magnetics
		When the user verify the visibility of survey designer panel
		And the user click on action 'Global_View'
		And the user click on action 'View_from_top'
		And the user click 'Seismic reflection' on Survey designer panel
		And the user select from 'Surfacesonly'
		And the user select reflection surface as 'Messigroup'
		And the user selects the Topography as 'Topography'
		And the user click on Create survey button
		And user pick colour from visual parameters panel
		Then verify the actual viewport image matches with expected 'Visual_Seismic_reflection_Surfaces_Only_Parallel_view_4.5'