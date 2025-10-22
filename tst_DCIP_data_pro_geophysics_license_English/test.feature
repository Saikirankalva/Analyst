Feature: GA Pro Geophysics - DCIP Data
    As a user with an active GA Pro Geophysics license,
    I aim to validate options for DCIP Objects under Visual Parameters, Data Colors and Objects Panels.

    Scenario: Verify that the user can import DCIP Objects in Geoscience Analyst Pro Geophysics to validate Viewport Actions
        Given the Analyst application is started with '--geophysics' option
#        Then verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'DCIP_Local.geoh5' to import for GA
        And the user clicks on 'Dcip_Object_from_viewport'
        And the user Pick colour
        And the user click on action 'Global_View'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_globalview_4.5.1'
        When the user click on action 'Look_west'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_lookwest_4.5.1'
        When the user click on action 'Look_north'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_looknorth_4.5.1'
        When the user click on action 'View_from_top'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_viewfromtop_4.5.1'
        When the user click on action 'Look_east'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_lookeast_4.5.1'
        When the user click on action 'Look_south'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_looksouth_4.5.1'
        When the user click on action 'Parallel_view'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Southparallelview_4.5.1'1
        When the user click on action 'Perspective_view'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_southperspectiveview_4.5.1'1
        When close application

    Scenario: Verify that the user can import DCIP Objects in Geoscience Analyst Pro Geophysics to validate Visual parameters:Node symbol
        Given the Analyst application is started with '--geophysics' option
#        Then verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'DCIP_Local.geoh5' to import for GA
        And the user clicks on 'Dcip_Object_from_viewport'
        And the user Pick colour
        And the user click on action 'Global_View'
        And the user click on action 'View_from_top'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_globalview_4.5.1'
        When the user changes the Node symbol to 'Cube' 'points_group'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Nodesymbol_Cube_4.5.1'
        When the user changes the Node symbol to 'Sphere' 'points_group'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Nodesymbol_Sphere_4.5.1'
        When the user changes the Node symbol to 'Square' 'points_group'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Nodesymbol_Square_4.5.1'
        When the user changes the Node symbol to 'Circle' 'points_group'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Nodesymbol_Circle_4.5.1'
        When the user changes the Node symbol to 'Triangle' 'points_group'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Nodesymbol_Triangle_4.5.1'
        When the user changes the Node symbol to 'Pentagon' 'points_group'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Nodesymbol_Pentagon_4.5.1'
        When the user changes the Node symbol to 'Hexagon' 'points_group'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Nodesymbol_Hexagon_4.5.1'
        When close application

    Scenario: Verify that the user can import DCIP Objects in Geoscience Analyst Pro Geophysics to validate Datacolours Panel
        Given the Analyst application is started with '--geophysics' option
#        Then verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'DCIP_Local.geoh5' to import for GA
        And the user clicks on 'Dcip_Object_from_viewport'
        And the user Pick colour
        And the user click on action 'Global_View'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_globalview_4.5.1'
        When the user select the Option for - Menu  'Panels' 'Data Colours'
        And the user select the Option for - Menu  'Panels' 'Data Colours'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_DC_Viewport_4.5.1'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_DC_Panel_4.5.1'
        When the user clicks on the 'Linear' mapping button
        Then verify the actual viewport image matches with expected 'Visual_DCIP_DC_Viewport_LM_4.5.1'
        When the user clicks on the 'Logarithmic' mapping button
        Then verify the actual viewport image matches with expected 'Visual_DCIP_DC_Viewport_LogM_4.5.1'
        When the user clicks on the 'EqualArea' mapping button
        Then verify the actual viewport image matches with expected 'Visual_DCIP_DC_Viewport_EQM_4.5.1'
        When the user clicks on the 'CDF' mapping button
        Then verify the actual viewport image matches with expected 'Visual_DCIP_DC_Viewport_CDFM_4.5.1'
        When the user clicks on CDF mapping and select Rayleigh distribution and click OK1
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Viewport_RELM_4.5.1'
        When the user clicks on 'Linear' mapping and enters MIN '0' and MAX '200' and clicks OK
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Viewport_LM_MINMAX_Viewport_4.5.1'
        When the user clicks on 'Logarithmic' mapping and enters MIN '50' and MAX '200' and clicks OK
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Viewport_LogM_MINMAX_4.5.1'
        When the user clicks on 'EqualArea' mapping and enters MIN '0' and MAX '6' and clicks OK
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Viewport_EQM_MINMAX_4.5.1'
        When the user clicks on 'CDF' mapping and enters MIN '50.5' and MAX '45' and clicks OK
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Datacolours_CDF_Mapping _enter_values_4.5.1'
        When the user enter the Rayleigh distribution '100' and click OK
        Then verify the actual viewport image matches with expected 'Visual_DCIP_Datacolours_Releigh_Mapping _enter_values_4.5.1'
		When close application

    Scenario Outline: Verify that the user can import DCIP Objects in Geoscience Analyst Pro Geophysics to validate Visual parameters: Node Size
        Given the Analyst application is started with '--geophysics' option
#        Then verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'DCIP_Local.geoh5' to import for GA
        And the user click on action 'Global_View'
        Then verify the actual viewport image matches with expected 'Visual_DCIP_globalview_4.5.1'
        When the user clicks on 'Dcip_Object_from_viewport'
        And the user change the node size to '<Node_size>'
        Then verify the actual viewport image matches with expected '<VP>'
#        When close application
        Examples:
            | Node_size | VP            					     |
            | 10        | Visual_DCIP_Viewport_Nodesize_10_4.5.1 |
            | 20        | Visual_DCIP_Viewport_Nodesize_20_4.5.1 |

#Need a new Method for selecting the Third level of file menu object
#        Scenario: Verify that the user can import DCIP Objects in Geoscience Analyst Pro Geophysics to validate Visual parameters: pseudo sections
#        Given the Analyst application is started with '--geophysics' option
#        Then verify the actual viewport image matches with expected 'GA_Home_page_4.4'
#        When the user select the Option for-Menu  'File' 'Import' 'ASCII' 'DC/IP'
#        And the user selects a 'DCIP_Local.geoh5' to import for GA
#        Then verify the actual viewport image matches with expected 'IP_EX_Visual_viewport'1
#        When the user uncheck or check Pseudosections on Visual Parameters
#        Then verify the actual viewport image matches with expected 'IP_EX_Visual_viewport2'2
#        When the user uncheck or check Pseudosections on Visual Parameters
#        Then verify the actual viewport image matches with expected 'IP_EX_Visual_viewport'3
#        When the user Ignore on 'Ignore_A'
#        Then verify the actual viewport image matches with expected 'IP_EX_visual_viewport_3'4
#        When the user Ignore on 'Ignore_b'
#        Then verify the actual viewport image matches with expected 'IP_EX_Visual_viewport_4'5
#        When the user Ignore on 'None'
#        Then verify the actual viewport image matches with expected 'Visual_DCIP'
#        When the user click on Direction 'All' button on Pseudo sections
#        Then verify the actual viewport image matches with expected 'IP_EX_Visual_viewport'6
#        When the user click on Direction 'Up-line Potentials' button on Pseudo sections
#        Then verify the actual viewport image matches with expected 'IP_EX_Visual_viewport'7
#        When the user click on Direction 'Down-line Potentials' button on Pseudo sections
#        Then verify the actual viewport image matches with expected 'IP_EX_Visual_viewport2'8
