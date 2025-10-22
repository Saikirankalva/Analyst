Feature: GA Pro Geophysics - Visualization in Spherical Viewer
    As a user with an active GA Pro Geophysics license,
    I aim to validate options for Spherical Viewport with Block models Objects: Spherical viewport angles, Visual parameters

    Scenario: The user imports and visualizes a Block model under different angle in the spherical viewport
        Given the Analyst application is started with '--geophysics' option
        Then the menubar is visible
        And verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'Panels' 'Add Spherical Viewport (max 8)'
        And the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'spherical_viewer_data.geoh5' to import for GA
        And the user click on select spherical viewport
        Then verify the actual viewport image matches with expected 'Visual_spherical_viewport_4.4'
        When the user clicks on 'Global view' on Spherical viewer
        Then verify the actual viewport image matches with expected 'Visual_spherical_viewport_globalview_4.4'
        When the user clicks on 'Rotate west' on Spherical viewer
        Then verify the actual viewport image matches with expected 'Visual_sphericalviewer_rotatewest_4.4'
        When the user clicks on 'Rotate east' on Spherical viewer
        Then verify the actual viewport image matches with expected 'Visual_sphericalviewer_rotateeast_4.4'
        When the user clicks on 'Rotate north' on Spherical viewer
        Then verify the actual viewport image matches with expected 'Visual_sphericalviewer_rotatenorth_4.4'
        When the user clicks on 'Rotate south' on Spherical viewer
        Then verify the actual viewport image matches with expected 'Visual_sphericalviewer_rotatesouth_4.4'
        When the user click on change background colour
        Then verify the actual viewport image matches with expected 'Visual_sphericalviewer_whiteBC_4.4'
        When the user change background colour back to default