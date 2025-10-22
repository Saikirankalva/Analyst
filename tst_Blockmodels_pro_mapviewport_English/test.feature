##Commented out this feature file and will resolve it in January
#Feature:
#	GA Pro Geophysics Map Viewport validation : Blockmodels Data
#    As a user with an active GA Pro Geophysics license,
#    I aim validate options available on map viewport for Blockmodel Objects under Visual Parameters, Data Colors, and Objects Panels.
#
#    Scenario: Verify that the user can import Blockmodel Sections in Geoscience Analyst Pro Geophysics to validate map viewport: Actions
#        Given the Analyst application is started with '--geophysics' option
#        When the user select the Option for - Menu  'File' 'Open Workspace'
#        And the user selects a 'demo_block_model.geoh5' to import for GA
#        And the user select the Option for - Menu  'Panels' 'Add Map Viewport (max 8)'
#        And the user click on Z Section
#        And the user clicks on "Global View" in the map viewport
#        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_map_Global_view'
#        When user click on XYZ axis
#        Then verify the actual viewport image matches with expected 'Visual_XYZaxis_Map_Block models'
#        When user click on XYZ axis
#        And the user clicks on "Change Background Colour" in the map viewport
#        Then verify the actual viewport image matches with expected 'Visual_Background colour_map_Block models'
#        And the user changes the background color back to black
#        When the user selects an object from the Block model
#        Then the user clicks on the color bar
#        Then verify the actual viewport image matches with expected 'Visual_Colourbar_map_Blockmodels'
#        Then the user clicks on the color bar
#        When the user clicks on "Bounding Box" in the map viewport
#        Then verify the actual viewport image matches with expected 'Visual_Bounding_box_map_Blockmodels'
#        When the user clicks on "Bounding Box" in the map viewport
#        When the user click on log rotation and enter '45' on map viewport
#        Then verify the actual viewport image matches with expected 'Visual_logrotation45_map_Blockmodels'
#        When the user click on log rotation and enter '90' on map viewport
#        Then verify the actual viewport image matches with expected 'Visual_logrotation90_map_Blockmodels'
#        When the user click on log rotation and enter '135' on map viewport
#        Then verify the actual viewport image matches with expected 'Visual_logrotation135_map_Blockmodels'
#        Then close application
#
# 	Scenario: Verify that the user can import Blockmodel Sections in Geoscience Analyst Pro Geophysics to validate map viewport:Transparency, Show cage, Show Grid, Show axis, and Smooth
#        Given the Analyst application is started with '--geophysics' option
#        Then the user select the Option for - Menu  'File' 'Open Workspace'
#        Then the user selects a 'demo_block_model.geoh5' to import for GA
#        Then the user select the Option for - Menu  'Panels' 'Add Map Viewport (max 8)'
#        Then the user click on Z Section
#        When the user clicks on "Global View" in the map viewport
#        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_map_Global_view'
#        And user set the transparancy to '0.5'
#        Then verify the actual viewport image matches with expected 'Visual_transparency0.5_map_Blockmodels'
#        And user set the transparency to '0.9'
#        Then verify the actual viewport image matches with expected 'Visual_transparency0.9_map_Blockmodels'
#        Then the user set the transparency to '0.0'
#        When the user checks showcage checkbox
#        Then verify the actual viewport image matches with expected 'Visual_showcage_map_Blockmodels'
#        When the user checks showcage checkbox
#        When the user checks showgrid checkbox
#        Then verify the actual viewport image matches with expected 'Visual_showgrid_map_Blockmodels'
#        When the user checks showgrid checkbox
#        When the user checks showaxis checkbox
#        Then verify the actual viewport image matches with expected 'Visual_showaxis_map_Blockmodels'
#        When the user checks showaxis checkbox
#        When the user checks smooth checkbox
#        Then verify the actual viewport image matches with expected 'Visual_smooth_map_Blockmodels'
#        When the user checks smooth checkbox
#        Then the user selects Show-cage,grid,axis and smooth checkbox
#        Then verify the actual viewport image matches with expected 'Visual_showcage,grid,axis,smooth_map_Blockmodels'
#        Then the user selects Show-cage,grid,axis and smooth checkbox
#        Then close application
#
#    Scenario: Verify that the user can import Blockmodel Sections in Geoscience Analyst Pro Geophysics to validate map viewport visual parameters: Property blending
#        Given the Analyst application is started with '--geophysics' option
#        Then the user select the Option for - Menu  'File' 'Open Workspace'
#        Then the user selects a 'demo_block_model.geoh5' to import for GA
#        Then the user select the Option for - Menu  'Panels' 'Add Map Viewport (max 8)'
#        Then the user click on Z Section
#        When the user clicks on "Global View" in the map viewport
#        Then verify the actual viewport image matches with expected 'Visual_Blockmodel_map_Global_view'
#        When the user checks the Property Blending checkbox
#        Then the user select property from dropdown 'maginv3d_007'
#        Then verify the actual viewport image matches with expected 'Visual_propblending_mag3d50%_Blockmodels'
#        When the user enters the contribution percentage '100' of 'maginv3d_007'
#        Then verify the actual viewport image matches with expected 'Visual_propblending_mag3d100%_Blockmodels'
#        When the user enters the contribution percentage '25' of 'maginv3d_007'
#        Then verify the actual viewport image matches with expected 'Visual_propblending_mag3d25%_Blockmodels'
#        When the user enters the contribution percentage '50' of 'maginv3d_007'
#        Then the user select property from dropdown 'maginv3d_010'
#        Then verify the actual viewport image matches with expected 'Visual_propblending_mag3d010_50%_Blockmodels'
#        When the user enters the contribution percentage '100' of 'maginv3d_010'
#        Then verify the actual viewport image matches with expected 'VVisual_propblending_mag3d010_100%_Blockmodels'
#        When the user enters the contribution percentage '25' of 'maginv3d_010'
#        Then verify the actual viewport image matches with expected 'Visual_propblending_mag3d010_25%_Blockmodels'
#        When the user enters the contribution percentage '<50>' of 'maginv3d_010'
#        Then the user select property from dropdown 'maginv3d_010(copy)'
#        Then verify the actual viewport image matches with expected 'Visual_propblending_mag3d010(copy)_50%_Blockmodels'
#        When the user enters the contribution percentage '100' of 'maginv3d_010(copy)'
#        Then verify the actual viewport image matches with expected 'Visual_propblending_mag3d010(copy)_100%_Blockmodels'
#        When the user enters the contribution percentage '<25>' of 'maginv3d_010(copy)'
#        Then verify the actual viewport image matches with expected 'Visual_propblending_mag3d010(copy)_25%_Blockmodels'
#        And the user uncheck the property blending checkbox
#        Then close application
#
