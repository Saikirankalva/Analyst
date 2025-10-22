Feature: GA Pro Geophysics - Airborne Magnetics
    As a user with an active GA Pro Geophysics license,
    I aim to validate options for Airborne Magnetics Objects under Visual Parameters, Data Colors and Objects Panels.


    Scenario: Verify that the user can validate Survey designer panel for: Airborne Magentics
        Given the Analyst application is started with '--geophysics' option
        Then the menubar is visible
        And verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user verify the visibility of survey designer panel
        And the user click 'Airborne magnetics' on Survey designer panel
        And the user click on action 'Global_View'
        And the user click on action 'Look_west'
        And the user select from 'New survey'
        And the user clicks on the Dropdown to select 'Helicopter' from list of survey options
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
        Then verify the actual viewport image matches with expected 'Visual_Airborne_Magnetics_View_from_top_4.4.1'
        When the user uncheck the survey 'Helicopter - Helimag' from treedock
		And the user select the Option for - Menu  'File' 'Open Workspace'
		And the user click on No for saving work space
        And the user selects a 'Topography.geoh5' to import for GA
        And the user selects Topography from the Objects panel for Magnetics
        And the user click on action 'Look_west'
        And the user click on action 'Global_View'
        And the user select from 'New survey'
        And the user clicks on the Dropdown to select 'Ground' from list of survey options
        And the user enter origin '315019.76' '6074352.69' and '341.50' for Survey designer
        And the user enter Azimuth and Dip as '180' and '2000' for Survey designer
        And the user enter number of lines as '4'
        And the user enter line spacing for Survey designer as '200'
        And the user enter station spacing for Survey designer as '200'
        And the user enter line ID for Survey designer as '1'
        And the user selects the alignment as 'left'
        And the user selects the Topography as 'Topography'
        And the user click on action 'View_from_top'
        And the user click on Create survey button
        Then verify the actual viewport image matches with expected 'Visual_Airborne_Magnetics_View_from_top_with_topography_4.4.1'
        When close application


    Scenario: Verify that the user can validate Survey designer panel with Existing curve for Airborne magnetics
        Given the Analyst application is started with '--geophysics' option
        Then the menubar is visible
        And verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'Topography.geoh5' to import for GA
        And user selects Fixed wing and Topography from the Objects panel
		And the user verify the visibility of survey designer panel
		And the user click on action 'Global_View'
        And the user click on action 'View_from_top'
        And the user click 'Airborne magnetics' on Survey designer panel
        And the user select from 'Existingcurve'
        And the user selects the curve as 'Fixed-wing (cropduster) - Aeromag'
        And the user clicks on the Dropdown to select 'Helicopter' from list of survey options
        And the user click on Create survey button
        And user pick colour from visual parameters panel
        Then verify the actual viewport image matches with expected 'Visual_Airborne_Magnetics_Existing_curve_4.4.1'
        When the user click on action 'Look_west'
        And the user click on action 'Parallel_view'
        And the user changes the vertical exaggeration value to '3' by typing
        Then verify the actual viewport image matches with expected 'Visual_Airborne_Magnetics_Existing_curve_Parallel_view_4.4.1'
        When close application

