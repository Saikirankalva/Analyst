Feature: GA Pro Geophysics - Octree Mesh
    As a user with an active GA Pro Geophysics license,
    I aim to Validate options for Octree Mesh Objects under Visual Parameters, Data Colors and Objects Panels.

    Scenario: Verify that the user can import Octree mesh in Geoscience Analyst Pro Geophysics to validate Visual parameters:Transparency, Show cage, Show Grid, Show axis, and Smooth
        Given the Analyst application is started with '--geophysics' option
        Then the menubar is visible
#        And verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'octree_demo.geoh5' to import for GA
        And the user click on action 'Global_View'
        Then verify the actual viewport image matches with expected 'Visual_Octree_globalview_4.4'
        When the user clicks on 'Octree_Object_from_Viewport'
		When the user sets the transparency to '0.5' for 'Octree'
        Then verify the actual viewport image matches with expected 'Visual_Octree_transparency_0.5_4.4'
        When the user sets the transparency to '0.9' for 'Octree'
        Then verify the actual viewport image matches with expected 'Visual_Octree_transparency_0.9_4.4'
        When the user sets the transparency to '0.0' for 'Octree'
        When the user click on 'octree_showgrid' checkbox
        And the user click on 'octree_showcage' checkbox
        And the user click on 'octree_showcage' checkbox
        Then verify the actual viewport image matches with expected 'Visual_Octree_Viewport_showcage_4.4'
        When the user click on 'octree_showcage' checkbox
        And the user click on 'octree_showgrid' checkbox
        Then verify the actual viewport image matches with expected 'Visual_Octree_Viewport_showgrid_4.4'
        When the user click on 'octree_showgrid' checkbox
        And the user click on 'octree_showaxis' checkbox
        Then verify the actual viewport image matches with expected 'Visual_Octree_viewport_showaxis_4.4'
        When the user click on 'octree_showaxis' checkbox
        And the user click on 'octree_smooth' checkbox
        Then verify the actual viewport image matches with expected 'Visual_Octree_viewport_showsmooth_4.4'
        When the user click on 'octree_smooth' checkbox
        And the user click on 'oall' checkbox
        Then verify the actual viewport image matches with expected 'Visual_Octree_viewport_showcage_grid_axis_smooth_4.4'
        When the user click on 'oall' checkbox

    Scenario: Verify that the user can import Octree mesh in Geoscience Analyst Pro Geophysics to validate Visual parameters: Sections
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'octree_demo.geoh5' to import for GA
        And the user clicks on 'Octree_Object_from_Viewport'
        Then verify the actual viewport image matches with expected 'Visual_Octree_Viewport_uvzsections_4.4'
        When the user enter Value for '1' '1' and '1'
        Then verify the actual viewport image matches with expected 'Visual_Octree_Viewport_minuvzsections_4.4'
        When the user enter Value for '22' '55' and '20'
        Then verify the actual viewport image matches with expected 'Visual_Octree_Viewport_randomuvzsections_4.4'
        When the user enter Value for '256' '256' and '256'
        Then verify the actual viewport image matches with expected 'Visual_Octree_Viewport_maxuvzsections_4.4'

    Scenario: Verify that the user can import Blockmodel Sections in Geoscience Analyst Pro Geophysics to validate Visual parameters: Volume Section
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'octree_demo.geoh5' to import for GA
        And the user click on action 'Global_View'
        Then verify the actual viewport image matches with expected 'Visual_Octree_globalview_4.4'
        When the user clicks on 'Octree_Object_from_Viewport'
        And the user click on 'octree_showaxis' checkbox
        And the user click on 'octree_smooth' checkbox
        And the user click on 'Clip Sections checkbox'
        And the user click on 'Clip ISO Values checkbox'
        And the user click on 'Show volume checkbox'
        And the user enter min and max '1' '30' , '30' '60' and '1' '30'
        Then verify the actual viewport image matches with expected 'Visual_Octree_Viewport_volume_randomuvzvalues_4.4'
        When the user click on 'Complement Volume'
        Then verify the actual viewport image matches with expected 'Visual_Octree_Viewport_complementvolume_4.4'
        When the user click on 'Complement Volume'
        And the user click on 'Clip Sections checkbox'
        And the user click on 'Clip ISO Values checkbox'
        Then verify the actual viewport image matches with expected 'Visual_Octree_Viewport_loadcorevolume_4.4'
        When the user click on 'Clip ISO Values checkbox'
        And the user click on 'Load full volume settings'
        Then verify the actual viewport image matches with expected 'Visual_Octree_Viewport_loadfullvoume_4.4'
        When the user click on 'Clip Sections checkbox'
        And the user click on 'Clip Iso Surface checkbox'
        And the user click on 'Clip ISO Values checkbox'
        And the user click on 'Load core volume settings'
        Then verify the actual viewport image matches with expected 'Visual_Octree_Viewport_loadfullvolume_4.4'

    Scenario: Verify that the user can import Block model in Geoscience Analyst Pro Geophysics to validate Orientation Section
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'octree_demo.geoh5' to import for GA
        And the user click on action 'Global_View'
        Then verify the actual viewport image matches with expected 'Visual_Octree_globalview_4.4'
        When the user clicks on 'Octree_Object_from_Viewport'
        And the user click on 'octree_showaxis' checkbox
        And the user click on 'octree_smooth' checkbox
        And the user click on 'Clip Sections checkbox'
        And the user click on 'Clip ISO Values checkbox'
        Then verify the actual viewport image matches with expected 'Visual_Octree_viewport_showcage_grid_axis_smooth_4.4'
        When the user click on 'Orientation Checkbox'
        And the user 'select NONE from Data Group' in Orientation
        Then verify the actual viewport image matches with expected 'Visual_Octree_Viewport_Nonepropgrp_4.4'
        When the user 'select vec from Data Group' in Orientation
        And the user 'click on Width checkbox' in Orientation
        And the user selects '3D arrow' from Symbol
        And the user clicks on 'show_on_sections'
        And the user enter '10' and '10' for Orientation
        Then verify the actual viewport image matches with expected 'Visual_Octree_orientation_3DA_10_10_4.4'
        When the user enter '30' and '30' for Orientation
        Then verify the actual viewport image matches with expected 'Visual_Octree_Orientation_3DA_30_30_4.4'
        When the user selects '2D arrow' from Symbol
        And the user clicks on 'show_on_sections'
        And the user enter '10' and '10' for Orientation
        Then verify the actual viewport image matches with expected 'Visual_Octree_orientation_2DA_10_10_4.4'
        When the user enter '30' and '30' for Orientation
        Then verify the actual viewport image matches with expected 'Visual_Octree_Orientation_2DA_30_30_4.4'
        When the user selects 'Tablet' from Symbol
        And the user enter '10' and '30' for Orientation
        Then verify the actual viewport image matches with expected 'Visual_Octree_orientation_tablet_10_10_4.4'
        When the user enter '30' and '30' for Orientation
        Then verify the actual viewport image matches with expected 'Visual_Octree_orientation_tablet_30_30_4.4'

    Scenario: Verify that the user can import Octree mesh in Geoscience Analyst Pro Geophysics to validate Datacolours Pannel
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'octree_demo.geoh5' to import for GA
        And the user click on action 'Global_View'
        Then verify the actual viewport image matches with expected 'Visual_Octree_globalview_4.4'
        When the user clicks on 'Octree_Object_from_Viewport'
#        And the user enables checkbox for 'Octree_Mesh/distance_to_drillholes' under Workspace
#        And the user enable checkbox for 'distance_to_drillholes'
#		And the user enables checkbox for 'Octree_Mesh' under 'distance_to_drillholes'
        And the user pick datacolours pannel1
#        And the user toggle 'distance to drillholes data' on objects panel
        And the user select the Option for - Menu  'Panels' 'Data Colours'
        And the user select the Option for - Menu  'Panels' 'Data Colours'
        When the user clicks on 'Octree_Object_from_Viewport'
        And the user clicks on the 'Linear' mapping button
        Then verify the actual viewport image matches with expected 'Visual_Octree__DC_Viewport_LM_4.4'
        And verify the actual viewport image matches with expected 'Visual_Octree_DC_Pannel_4.4'
        When the user clicks on the 'Logarithmic' mapping button
        Then verify the actual viewport image matches with expected 'Visual_Octree__DC_Viewport_LogM_4.4'
        And verify the actual viewport image matches with expected 'Visual_Octree_DC_Pannel_logM_4.4'
        When the user clicks on the 'EqualArea' mapping button
        Then verify the actual viewport image matches with expected 'Visual_Octree_DC_Viewport_EQM_4.4'
        And verify the actual viewport image matches with expected 'Visual_Octree_DC_Pannel_EQM_4.4'
        When the user clicks on the 'CDF' mapping button
        Then verify the actual viewport image matches with expected 'Visual_Octree_DC_Viewport_CDFM_4.4'
        And verify the actual viewport image matches with expected 'Visual_Octree_DC_Pannel_CDF_4.4'
        When the user clicks on CDF mapping and select Rayleigh distribution and click OK
        Then verify the actual viewport image matches with expected 'Visual_Octree_DC_Viewport_RelM_4.4'
        And verify the actual viewport image matches with expected 'Visual_Octree_DC_Pannel_RelM_4.4'
        When the user clicks on 'Linear' mapping and enters MIN '0' and MAX '200' and clicks OK
        Then verify the actual viewport image matches with expected 'Visual_Octree_viewport_linear_min_4.4'
        And verify the actual viewport image matches with expected 'Visual_Octree_datacolourspannel_linearmapping_min_4.4'
        When the user clicks on 'Logarithmic' mapping and enters MIN '50' and MAX '200' and clicks OK
        Then verify the actual viewport image matches with expected 'Visual_Octree_viewport_Logmapping_50_200'
        And verify the actual viewport image matches with expected 'Visual_Octree_datacolourspanel_logarithmicmapping_50_200_4.4'
        When the user clicks on 'EqualArea' mapping and enters MIN '0' and MAX '6' and clicks OK
        Then verify the actual viewport image matches with expected 'Visual_Octree_viewport_CDF_0_6_4.4'
        And verify the actual viewport image matches with expected 'Visual_Octree_datacolourspanel_EQM_0_6_4.4'
        When the user clicks on 'CDF' mapping and enters MIN '50.5' and MAX '45' and clicks OK
        Then verify the actual viewport image matches with expected 'Visual_Octree_viewport_CDF_50_45.5_4.4'
        And verify the actual viewport image matches with expected 'Visual_Octree_datacolourspanel_CDF_50.5_45_4.4'
        When the user enter the Rayleigh distribution '100' and click OK
        Then verify the actual viewport image matches with expected 'Visual_Octree_Viewport_Rayleigh_100_4.4'
        And verify the actual viewport image matches with expected 'Visual_Octree_datacolourspanel_releighmapping_100_4.4'

    Scenario: Verify that the user can import Octree mesh in Geoscience Analyst Pro Geophysics to validate Viewport: Link viewports actions
        Given the Analyst application is started with '--geophysics' option
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'octree_demo.geoh5' to import for GA
#        And the user toggle 'select Octree mesh' on objects panel
        And the user click on action 'Global_View'
        And the user clicks on 'Octree_Object_from_Viewport'
        And the user select the Option for - Menu  'Panels' 'Add Viewport (max 8)'
#        And the user click and hide the 2D profiler
#        And the user resize the viewport one1
#        And the user clicks on the 'link viewports' button
        And the user mousepress the viewport title
#        And the user click on make viewport two visible
        And the user click and drag viewport two111
        And the user resize the viewport one
        And the user clicks on the 'link viewports' button
        And the user clicks on the 'Global View' button
        Then verify the viewport 'viewports Octree'
        When the user clicks on the 'Look west' button
        Then verify the viewport 'viewport lookwest Octree'
        When the user clicks on the 'Look north' button
        Then verify the viewport 'viewport look north view Octree'
        When the user clicks on the 'Look top' button
        Then verify the viewport 'viewport look top view Octree'
        When the user clicks on the 'Look east' button
        Then verify the viewport 'viewport look east view Octree'
        When the user clicks on the 'Look south' button
        Then verify the viewport 'viewport look south view Octree'
        When close application

    Scenario: Verify that the user can import Octree mesh in Geoscience Analyst Pro Geophysics to validate Vertical exaggeration tool
        Given the Analyst application is started with '--geophysics' option
#        Then the menubar is visible
#        And verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'octree_demo.geoh5' to import for GA
#        And the user toggle 'select Octree mesh' on objects panel
        And the user click on action 'Global_View'
        Then verify the actual viewport image matches with expected 'Visual_Octree_globalview_4.4'
        When the user clicks on 'Octree_Object_from_Viewport'
        And the user changes the vertical exaggeration value to '1.5' by typing
        Then verify the actual viewport image matches with expected 'Visual_Octree_VerticalExaggerationTo1.5_4.4'
        When the user changes the vertical exaggeration value to '0.5' by typing
        Then verify the actual viewport image matches with expected 'Visual_Octree_VerticalExaggerationTo0.5_4.4'
        When the user changes the vertical exaggeration value to 1.5 using buttons
        Then verify the actual viewport image matches with expected 'Visual_Octree_VerticalExaggerationTo1.5_4.4'
        When the user changes the vertical exaggeration value to 0.5 using buttons
        Then verify the actual viewport image matches with expected 'Visual_Octree_VerticalExaggerationTo0.5_4.4'

