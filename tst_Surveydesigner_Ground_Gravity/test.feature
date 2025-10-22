Feature: GA Pro Geophysics - Ground Gravity
    As a user with an active GA Pro Geophysics license,
    I aim to validate options for Ground Gravity Objects under Visual Parameters, Data Colors and Objects Panels.


    Scenario: Verify that the user can validate Survey designer panel for: Ground Gravity
        Given the Analyst application is started with '--geophysics' option
        Then the menubar is visible
        And verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user verify the visibility of survey designer panel
        And the user click 'Ground gravity' on Survey designer panel
        And the user click on action 'Global_View'
        And the user click on action 'Look_west'
        And the user select from 'Newcurve'
        And the user clicks on the Dropdown to select 'Ground' from list of survey options
        And the user enter origin '10' '10' and '10' for Survey designer
        And the user enter Azimuth and Dip as '0' and '1000' for Survey designer
        And the user enter number of lines as '3'
        And the user enter line spacing for Survey designer as '500'
        And the user enter station spacing for Survey designer as '25'
        And the user enter line ID for Survey designer as '1'
        And the user selects the alignment as 'Centre'
        And the user click on Create survey button
        And the user click on action 'View_from_top'
        And user pick colour from visual parameters panel
        Then verify the actual viewport image matches with expected 'Visual_Ground_gravity_4.4'
		When the user uncheck the survey 'Ground - Gravity' from treedock
        And the user selects the alignment as 'Left'
        And the user selects the alignment as 'Centre'
        And the user click on action 'Global_View'
        And the user selects the alignment as 'Left'
        Then verify the actual viewport image matches with expected 'Visual_Ground_gravity_Left_Alingment_4.4'
        When the user selects the alignment as 'Right'
        Then verify the actual viewport image matches with expected 'Visual_Ground_gravity_Right_Alignment_4.4'
        When close application


    Scenario: Verify that the user can validate Survey designer panel with Existing curve for Ground Gravity
        Given the Analyst application is started with '--geophysics' option
        Then the menubar is visible
        And verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'Topography.geoh5' to import for GA
        And user selects Fixed wing and Topography from the Objects panel
		And the user verify the visibility of survey designer panel
		And the user click on action 'Global_View'
        And the user click on action 'View_from_top'
        And the user click 'Ground gravity' on Survey designer panel
        And the user select from 'Existingcurve'
        And the user selects the curve as 'Fixed-wing (cropduster) - Aeromag'
        And the user selects the Topography as 'Topography'
        And the user click on Create survey button
        And user pick colour from visual parameters panel
        Then verify the actual viewport image matches with expected 'Visual_Ground_gravity_Existing_curve_4.4'