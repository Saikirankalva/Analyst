Feature: GA Pro Geophysics - Airborne Gravity
    As a user with an active GA Pro Geophysics license,
    I aim to validate options for Airborne Gravity Objects under Visual Parameters, Data Colors and Objects Panels.


    Scenario: Verify that the user can validate Survey designer panel for: Airborne Gravity
        Given the Analyst application is started with '--geophysics' option
        Then the menubar is visible
        And verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user verify the visibility of survey designer panel
        And the user click 'Airborne gravity' on Survey designer panel
        And the user click on action 'Global_View'
        And the user click on action 'Look_west'
        And the user select from 'Newcurve'
        And the user clicks on the Dropdown to select 'Fixed-wing' from list of survey options
        And the user enter origin '0' '0' and '0' for Survey designer
        And the user enter Azimuth and Dip as '0' and '1000' for Survey designer
        And the user enter number of lines as '3'
        And the user enter line spacing for Survey designer as '300'
        And the user enter station spacing for Survey designer as '25'
        And the user enter line ID for Survey designer as '1'
        And the user selects the alignment as 'Centre'
        And the user enter Terrain clearance as '50'
        And the user click on Create survey button
        And the user click on action 'Global_View'
        And the user click on action 'View_from_top'
        And user pick colour from visual parameters panel
        Then verify the actual viewport image matches with expected 'Visual_Airborne_gravity_Center_alignment_FW_4.4'
        When the user selects the alignment as 'Left'
        Then verify the actual viewport image matches with expected 'Visual_Airborne_gravity_Left_alignment_FW_4.4'
        When the user selects the alignment as 'Right'
        Then verify the actual viewport image matches with expected 'Visual_Airborne_gravity_Right_alignment_FW_4.4'
        When the user enter origin '600' '300' and '100' for Survey designer
        And the user click on action 'Global_View'
        Then verify the actual viewport image matches with expected 'Visual_Airborne_gravity_Origin_changed_FW_4.4'
        When the user enter Azimuth and Dip as '5' and '1100' for Survey designer
        And the user enter number of lines as '4'
        And the user enter line spacing for Survey designer as '350'
        And the user enter station spacing for Survey designer as '26'
        And the user click on action 'Global_View'
        Then verify the actual viewport image matches with expected 'Visual_Airborne_gravity_Values_changed_FW_4.4'
        When the user clicks on the Dropdown to select 'Helicopter' from list of survey options
        And the user enter Azimuth and Dip as '10' and '800' for Survey designer
        And the user enter number of lines as '2'
        And the user enter line spacing for Survey designer as '80'
        And the user enter station spacing for Survey designer as '10'
        And the user enter line ID for Survey designer as '2'
        And the user enter Terrain clearance as '30'
        And the user click on Create survey button
        And the user click on action 'Global_View'
        And user pick colour from visual parameters panel
        Then verify the actual viewport image matches with expected 'Visual_Airborne_gravity_Two_surveys_4.4'
        When the user uncheck the survey 'Fixed-wing - FALCON' from treedock
        And the user click on action 'Global_View'
        Then verify the actual viewport image matches with expected 'Visual_Airborne_gravity_Azimuth_Heli_4.4'
        When close application


	Scenario: Verify that the user can validate Survey designer panel with Existing curve for Airborne Gravity
	    Given the Analyst application is started with '--geophysics' option
        Then the menubar is visible
        And verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'Topography.geoh5' to import for GA
        And user selects Fixed wing and Topography from the Objects panel
		And the user verify the visibility of survey designer panel
	    And the user click 'Airborne gravity' on Survey designer panel
        And the user select from 'Existingcurve'
        And the user selects the curve as 'Fixed-wing (cropduster) - Aeromag'
        And the user clicks on the Dropdown to select 'Fixed-wing' from list of survey options
        And the user click on Create survey button
        And the user click on action 'Global_View'
        And the user click on action 'View_from_top'
        And user pick colour from visual parameters panel
		Then verify the actual viewport image matches with expected 'Visual_Airborne_gravity_Existing_curve_FW_4.4.1'
		When the user select the Option for - Menu  'File' 'Open Workspace'
		And the user click on No for saving work space
		And the user selects a 'Topography.geoh5' to import for GA
        And user selects Fixed wing and Topography from the Objects panel
		And the user verify the visibility of survey designer panel
	    And the user click 'Airborne gravity' on Survey designer panel
        And the user select from 'Existingcurve'
        And the user selects the curve as 'Fixed-wing (cropduster) - Aeromag'
        And the user clicks on the Dropdown to select 'Helicopter' from list of survey options
        And the user click on Create survey button
        And the user click on action 'Global_View'
        And the user click on action 'View_from_top'
        And user pick colour from visual parameters panel
		Then verify the actual viewport image matches with expected 'Visual_Airborne_gravity_Existing_curve_Helicopter_4.4.1'

