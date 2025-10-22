Feature: GA Pro Geophysics - Blockmodels Data
    As a user with an active GA Pro Geophysics license,
    I aim to validate options for Blockmodel Objects under Visual Parameters, Data Colors, and Objects Panels.

    Scenario: Verify that the user can import Blockmodel Sections in Geoscience Analyst Pro Geophysics to validate Visual parameters: Transparency, Show cage, Show Grid, Show axis, and Smooth
        Given the Analyst application is started with '--geophysics' option
        Then the menubar is visible
        And verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'demo_block_model.geoh5' to import for GA
        And the user click on action 'Global_View'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_globalview_4.4'
        When the user clicks on 'Block_model_object_from_viewport'
        And the user sets the transparency to '0.5' for 'BlockModel'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_transparency_0.5_4.4'
        When the user sets the transparency to '0.9' for 'BlockModel'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_transparency_0.9_4.4'
        When the user sets the transparency to '0.0' for 'BlockModel'
        And the user click on 'showcage' checkbox
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_showcage_4.4'
        When the user click on 'showcage' checkbox
        And the user click on 'showgrid' checkbox
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_showgrid_4.4'
        When the user click on 'showgrid' checkbox
        And the user click on 'showaxis' checkbox
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_showaxis_4.4'
        When the user click on 'showaxis' checkbox
        And the user click on 'smooth' checkbox
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_smooth_4.4'
        When the user click on 'smooth' checkbox
        And the user click on 'all' checkbox
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_showcage,grid,axis,smooth_4.4'

    Scenario: Verify that the user can import Blockmodel Sections in Geoscience Analyst Pro Geophysics to validate Visual parameters: Property blending
        Given the Analyst application is started with '--geophysics' option
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'demo_block_model.geoh5' to import for GA
        And the user click on action 'Global_View'
        And the user clicks on 'Block_model_object_from_viewport'
        And the user click on 'Property Blending checkbox'
        And the user select property from dropdown 'maginv3d_007'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_maginv007_property%_4.4'
        When the user enters the contribution percentage '100' of 'maginv3d_007'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_propertyblending_100%_4.4'
        When the user enters the contribution percentage '25' of 'maginv3d_007'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_propertyblending_25%_4.4'
        When the user enters the contribution percentage '50' of 'Default%'
        And the user select property from dropdown 'maginv3d_010'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_propertyblending_maginv3d_010_4.4'
        When the user enters the contribution percentage '100' of 'maginv3d_010'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_Propertyblending_maginv3d_010_100%_4.4'
        When the user enters the contribution percentage '25' of 'maginv3d_010'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_Propertyblending_maginv3d010_25%_4.4'
        When the user enters the contribution percentage '50' of 'Default%'
        And the user select property from dropdown 'maginv3d_010 (copy)'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_propertyblending_maginv3d_010(copy)_4.4'
        When the user enters the contribution percentage '100' of 'maginv3d_010 (copy)'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_Propertyblending_maginv3d010(copy)_100%_4.4'
        When the user enters the contribution percentage '25' of 'maginv3d_010 (copy)'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_propertyblending_maginv3d010(copy)_25%_4.4'
        When the user click on 'Property Blending checkbox'

    Scenario: Verify that the user can import Blockmodel Sections in Geoscience Analyst Pro Geophysics to validate Visual parameters: Sections
        Given the Analyst application is started with '--geophysics' option
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'demo_block_model.geoh5' to import for GA
        And the user click on action 'Global_View'
        And the user clicks on 'Block_model_object_from_viewport'
        And the user click on 'Z Section' checkbox
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_uvz_sections_4.4'
        When the user enter Value for '1' '1' and '1'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodels_min_uvz_section_values_4.4'
        When the user enter Value for '76' '111' and '40'
        And the user click on action 'View_from_top'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_max_uvz_section_values_4.4'
        When the user enter Value for '22' '55' and '20'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_uvz_section_randomvalues_4.4'

    Scenario: Verify that the user can import Blockmodel Sections in Geoscience Analyst Pro Geophysics to validate Visual parameters: Arbitrary Section
        Given the Analyst application is started with '--geophysics' option
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'demo_block_model.geoh5' to import for GA
        And the user clicks on 'Block_model_object_from_viewport'
        And the user click on 'Arbitrary Section checkbox'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_arbitrary_section_4.4'
        When the user enter the '45' Value
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_dip_45°_4.4'
        When the user enter the '75' Value
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_dip_75°_4.4'
        When the user enter '45' '180'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_dip45°_strike180°_4.4'
        When the user enter '75' '220'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_dip75°_strike220°_4.4'
        When the user enter '0' '112'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_dip0°_strike112°_4.4'
        When the user enter '50' '0'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_dip50°_strike0°_4.4'
        When the user enter '50' '360'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_dip50°_strike360°_4.4'

    Scenario: Verify that the user can import Blockmodel Sections in Geoscience Analyst Pro Geophysics to validate Visual parameters: Quick Slicer Values
        Given the Analyst application is started with '--geophysics' option
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'demo_block_model.geoh5' to import for GA
        And the user clicks on 'Block_model_object_from_viewport'
        And the user click on action 'Global_View'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_globalview_4.4'
        When the user click on 'showcage' checkbox
        And the user click on 'Arbitrary Section checkbox'
        And the user click on 'Clip Sections checkbox'
        And the user click on 'Clip ISO Values checkbox'
#        And the user click on action 'Look_east'
        And the user clicks on the Draw Arbitrary Section button
        And the user draw the arbitrary section
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_draw_arbitary_section_4.4'
#        When the user click on slice button
        When the user slice the block model in viewport
        And the user click on move along button
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_movealong_right_4.4'
        When the user is able to move along backwards
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_movealong_left_4.4'
        When the user enter position '300000' '7000000' and '4000'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_xyz_position_4.4'


    Scenario: Verify that the user can import Blockmodel Sections in Geoscience Analyst Pro Geophysics to validate Quick Slicer: Dip,Direction and thickness
        Given the Analyst application is started with '--geophysics' option
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'demo_block_model.geoh5' to import for GA
        And the user click on action 'Global_View'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_globalview_4.4'
        When the user clicks on 'Block_model_object_from_viewport'
        And the user click on 'showcage' checkbox
        And the user click on 'Arbitrary Section checkbox'
        And the user click on 'Clip Sections checkbox'
        And the user click on 'Clip ISO Values checkbox'
#        And the user click on action 'Look_east'
#        And the user clicks on the Draw Arbitrary Section button
#        And the user draw the arbitrary section1
#        And the user click on slice button
        And the user slice the block model in viewport
        When the user enter '90' and '180' for Quick slicer
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_orientation_90°_180°_4.4'
        When the user 'click on plane flip Checkbox' on Quick slicer
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_planeflip_4.4'
        When the user 'click on plane flip Checkbox' on Quick slicer
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_orientation_90°_180°_4.4'

    Scenario: Verify that the user can import Blockmodel Sections in Geoscience Analyst Pro Geophysics to validate Visual parameters: Volume Section
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'demo_block_model.geoh5' to import for GA
        And the user click on action 'Global_View'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_globalview_4.4'
        When the user clicks on 'Block_model_object_from_viewport'
        And the user click on 'showcage' checkbox
        And the user click on 'Z Section' checkbox
        And the user click on 'Clip Sections checkbox'
        And the user click on 'Clip ISO Values checkbox'
        And the user click on 'Show volume checkbox'
        And the user enter '1' '30' , '30' '60' and '1' '30'
        And the user click on action 'Look_east'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_volume_entervalues_4.4'
        When the user enter '11' and '40'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_volume_zdrag_4.4'
        When the user click on 'Complement Volume'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_compliment_volume_4.4'
        When the user click on 'showgrid' checkbox
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_show_complementary_Volume_4.4'
        When the user click on 'Complement Volume'
        And the user click on 'Clip Sections checkbox'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_clip_section_volume_4.4'
        When the user click on 'Clip ISO Values checkbox'
        And the user click on 'Clip Iso Surface checkbox'
        And the user click on 'Load full volume settings'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_load_full_volume_settings_4.4'
        When the user click on 'Clip Sections checkbox'
        And the user click on 'Clip ISO Values checkbox'
        And the user click on 'Load core volume settings'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_Load_core_volume_settings_4.4'

    Scenario: Verify that the user can import Block model in Geoscience Analyst Pro Geophysics to validate Orientation Section
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'demo_block_model.geoh5' to import for GA
        And the user click on action 'Global_View'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_globalview_4.4'
        When the user clicks on 'Block_model_object_from_viewport'
        And the user click on 'all' checkbox
        And the user click on 'Z Section' checkbox
        And the user click on 'Clip Sections checkbox'
        And the user click on 'Clip ISO Values checkbox'
        And the user click on 'Orientation Checkbox'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_no_Orientation_4.4'
        When the user click on 'Orientation Checkbox'
        And the user 'select NONE from Data Group' in Orientation
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_nodatagroup_orientation_4.4'
        When the user 'select vec from Data Group' in Orientation
        And the user 'click on Width checkbox' in Orientation
        And the user selects '3D arrow' from Symbol
        And the user clicks on 'show_on_sections'
        And the user enter '10' and '10' for Orientation
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_orientation_3DA_10_10_4.4'
        When the user enter '30' and '30' for Orientation
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_orientation_3DA_30_30_4.4'

    Scenario: Verify that the user can import Blockmodel Sections in Geoscience Analyst Pro Geophysics to validate Datacolours Pannel
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'demo_block_model.geoh5' to import for GA
        And the user click on action 'Global_View'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_globalview_4.4'
        When the user clicks on 'Dcip_Object_from_viewport'
        And the user clicks on 'Block_model_object_from_mapviewport'
		And the user select the Option for - Menu  'Panels' 'Data Colours'
        And the user select the Option for - Menu  'Panels' 'Data Colours'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodels_datacolours_panel_4.4'
        When the user clicks on the 'Linear' mapping button
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_viewport_linearmapping_4.4'
        And verify the actual viewport image matches with expected 'Visual_Blockmodels_datacolourspanel_linearmapping_4.4'
        When the user clicks on the 'Logarithmic' mapping button
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_viewport_logmapping_4.4'
        And verify the actual viewport image matches with expected 'Visual_Blockmodels_datacolourspanel_logarithmicmapping_4.4'
        When the user clicks on the 'EqualArea' mapping button
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_viewport_EAM_4.4'
        And verify the actual viewport image matches with expected 'Visual_Blockmodel_EAM_4.4'
        When the user clicks on the 'CDF' mapping button
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_viewport_CDF_4.4'
        And verify the actual viewport image matches with expected 'Visual_Blockmodel_datacolourspanel_CDF_mapping_4.4'
        When the user clicks on CDF mapping and select Rayleigh distribution and click OK
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_viewport_Releaigh_4.4'
        And verify the actual viewport image matches with expected 'Visual_Blockmodel_datacolourspanel_rayleighmapping_4.4'
        When the user clicks on 'Linear' mapping and enters MIN '0' and MAX '200' and clicks OK
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_viewport_Linear_0_200_4.4'
        And verify the actual viewport image matches with expected 'Visual_Blockmodels_datacolours_Linearmapping_0_200_4.4'
        When the user clicks on 'Logarithmic' mapping and enters MIN '50' and MAX '200' and clicks OK
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_datacolourspanel_logarithmic_mapping_50_200_4.4'
        And verify the actual viewport image matches with expected 'Visual_Blockmodels_viewport_logarithmicmapping_50_200_4.4'
        When the user clicks on 'EqualArea' mapping and enters MIN '0' and MAX '6' and clicks OK
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_viewport_EQM_0_6_4.4'
        And verify the actual viewport image matches with expected 'Visual_Blockmodel_datacolourspanel_EQM_0_6_4.4'
        When the user clicks on 'CDF' mapping and enters MIN '50.5' and MAX '45' and clicks OK
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_viewport_CDF_50.5_45_4.4'
        And verify the actual viewport image matches with expected 'Visual_Blockmodels_datacolourspanel_CDF_50.5_45_4.4'
        When the user enter the Rayleigh distribution '100' and click OK
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_viewport_rayleigh_100_4.4'
        And verify the actual viewport image matches with expected 'Visual_Blockmodel_datacolourspanel_releighmapping_100_4.4'

#    Scenario: Verify that the user can import Blockmodel Sections in Geoscience Analyst Pro Geophysics to validate Viewport: Link viewports actions
#        Given the Analyst application is started with '--geophysics' option
#        When the user select the Option for - Menu  'File' 'Open Workspace'
#        And the user selects a 'demo_block_model.geoh5' to import for GA
#        And the user select the Option for - Menu  'Panels' 'Add Viewport (max 8)'
#        And the user resize the viewport one1
#        And the user clicks on the 'link viewports' button
#        And the user clicks on the 'Global View' button
#        Then verify the viewport 'viewports'
#        When the user clicks on the 'Look west' button
#        Then verify the viewport 'viewport lookwest'
#        When the user clicks on the 'Look north' button
#        Then verify the viewport 'viewport look north view'
#        When the user clicks on the 'Look top' button
#        Then verify the viewport 'viewport look top view'
#        When the user clicks on the 'Look east' button
#        Then verify the viewport 'viewport look east view'
#        When the user clicks on the 'Look south' button
#        Then verify the viewport 'viewport look south view'
#        When close application

    Scenario: Verify that the user can import Blockmodel Sections in Geoscience Analyst Pro Geophysics to validate Viewport action: Vertical Exaggeration
        Given the Analyst application is started with '--geophysics' option
        When the user selects a 'demo_block_model.geoh5' to import for GA
        And the user click on action 'Global_View'
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_globalview_4.4'
        When the user changes the vertical exaggeration value to '1.5' by typing
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_VerticalExaggerationTo1.5_4.4'
        When the user changes the vertical exaggeration value to '0.5' by typing
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_VerticalExaggerationTo0.5_4.4'
        When the user changes the vertical exaggeration value to 1.5 using buttons
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_VerticalExaggerationTo1.5_4.4'
        When the user changes the vertical exaggeration value to 0.5 using buttons
        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_VerticalExaggerationTo0.5_4.4'

