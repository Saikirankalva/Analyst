Feature: GA Pro Geophysics - DCIP Data
    As a user with an active GA Pro Geophysics license,
    I aim to validate options for DCIP Objects under Visual Parameters, Data Colors and Objects Panels.

Scenario: Verify that the user can validate Survey designer panel: DCIP Distributive Array
		Given the Analyst application is started with '--geophysics' option
        Then the menubar is visible
		When the user verify the visibility of survey designer panel
		And the user click 'DC/IP' on Survey designer panel
		And the user click on action 'Global_View'
		And the user click on action 'Look_west'
		And the user select 'Distributive array' from dropdown
		And the user enter origin '10' '10' and '10' for Survey designer
		And the user enter Azimuth and Dip as '0' and '1000' for Survey designer
		And the user enter number of lines as '2'
		And the user enter line spacing for Survey designer as '500'
		And the user enter station spacing for Survey designer as '25'
		And the user enter line ID for Survey designer as '1'
		And the user selects 'Transmitter' with 'Dipole' option
		And the user selects 'Receiver' with 'Dipole' option
		And the user enter number of lines around AB as '1'
		And the user click on Create survey button
		And user pick colour from visual parameters panel
		Then verify the actual viewport image matches with expected 'Visual_DCIP_Distributive_array_4.4.1'
        When the user changes the Node symbol to 'Cube' 'curve_group'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Distributive_array_4.4.1_Cube'
        When the user changes the Node symbol to 'Sphere' 'curve_group'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Distriutive_array_4.4.1_Sphere'
        When the user changes the Node symbol to 'Square' 'curve_group'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Distributive_array_4.4.1_Square'
        When the user changes the Node symbol to 'Circle' 'curve_group'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Distributive_array_4.4.1_Circle'
        When the user changes the Node symbol to 'Triangle' 'curve_group'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Distrivutive_array_4.4.1_Triangle'
        When the user changes the Node symbol to 'Pentagon' 'curve_group'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Distributive_array_4.4.1_Pentagon'
        When the user changes the Node symbol to 'Hexagon' 'curve_group'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Distributive_array_4.4.1_Hexagon'
        When the user changes the Node symbol to 'Cube' 'curve_group'
        When the user click on Crossline measurements and Offset receivers
        And the user click on action 'View_from_top'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Distributive_array_4.4.1_Crosslineandoffsetreceiver'
        When close application


	Scenario: Verify that the user can validate Survey designer panel: DCIP Generic
	    Given the Analyst application is started with '--geophysics' option
        Then the menubar is visible
		When the user verify the visibility of survey designer panel
		And the user click 'DC/IP' on Survey designer panel
		And the user click on action 'Global_View'
		And the user click on action 'Look_west'
		And the user select 'Generic' from dropdown
		And the user enter origin '10' '10' and '10' for Survey designer
		And the user enter Azimuth and Dip as '0' and '1000' for Survey designer
		And the user enter number of lines as '2'
		And the user enter line spacing for Survey designer as '600'
		And the user enter station spacing for Survey designer as '30'
		And the user enter line ID for Survey designer as '2'
		And the user selects 'Transmitter' with 'Dipole' option
		And the user selects 'Receiver' with 'Pole' option
		And the user enter number of lines around AB as '1'
		And the user click on Create survey button
		And user pick colour from visual parameters panel
		Then verify the actual viewport image matches with expected 'Visual_DCIP_Generic_4.4.1'
        When the user changes the Node symbol to 'Cube' 'curve_group'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Generic_4.4.1_Cube'
        When the user changes the Node symbol to 'Sphere' 'curve_group'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Generic_4.4.1_Sphere'
        When the user changes the Node symbol to 'Square' 'curve_group'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Generic_4.4.1_Square'
        When the user changes the Node symbol to 'Circle' 'curve_group'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Generic_4.4.1_Circle'
        When the user changes the Node symbol to 'Triangle' 'curve_group'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Generic_4.4.1_Triangle'
        When the user changes the Node symbol to 'Pentagon' 'curve_group'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Generic_4.4.1_Pentagon'
        When the user changes the Node symbol to 'Hexagon' 'curve_group'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Generic_4.4.1_Hexagon'
        When the user uncheck or check Pseudosections on Visual Parameters
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Generic_4.4.1_PseudoOff'
