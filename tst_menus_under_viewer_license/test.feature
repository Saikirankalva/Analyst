Feature: GA Free Viewer - Menu Content
    As a user
    With a viewer license only
    I want to launch the desktop GA application and access menubar and menus items
    That are exposed by viewer license

    Background:
        Given the Analyst application is started with '--viewer' option
		Then the menubar is visible

    Scenario: Verify the menubar has expected items with viewer license
        Then menu items of this `menubar` are:
          | text       |
          | File       |
          | Utilities  |
          | Drillholes |
          | Geophysics |
          | Geology    |
          | Panels     |
          | Views      |
          | Python     |
          | Help       |
		And all menu items of this `menubar` are enabled
		When close application


    Scenario: Verify the menu 'Files' has expected items with viewer license
        When user clicks on 'File' menu in this `menubar`
        Then the 'File' menu is opened from menubar
        And menu items of this `menu` are:
          | text |
          | New Workspace |
          | Open Workspace |
          | Recent Workspaces |
          | Save Workspace |
          | Save Workspace As ... |
          | Save as geoh5 v2 (GA 4.1) |
          | Export Viewport As ... |
          | Preferences |
          | Connect to Geoscience INTEGRATOR |
          | Import |
          | Learn more about Pro Upgrade |
          | Learn more about Pro Geophysics |
          | Learn more about Pro Geology |
          | Try Pro for Free (10 days) |
          | License Management |
          | Exit |
		And all menu items of this `menu` are enabled
		When close application


    Scenario: Verify the menu 'Utilities' has expected items with viewer license
        When user clicks on 'Utilities' menu in this `menubar`
        Then the 'Utilities' menu is opened from menubar
        And menu items of this `menu` are:
          # section titles are captured as actions with empty text
          | text |
          | |
          | Data Type List |
          | Group Data |
          | |
          | 2D Cross Plot |
        And all menu items of this `menu` are enabled
        When close application


    Scenario: Verify the menu 'Drillholes' has expected items with viewer license
        When user clicks on 'Drillholes' menu in this `menubar`
        Then the 'Drillholes' menu is opened from menubar
        And menu items of this `menu` are:
          | text |
          | Drillhole Statistics |
		And all menu items of this `menu` are enabled
		When close application


    Scenario: Verify the menu 'Geophysics' has expected items with viewer license
        When user clicks on 'Geophysics' menu in this `menubar`
        Then the 'Geophysics' menu is opened from menubar
        And menu items of this `menu` are:
          | text |
		  | Learn more about Pro Geophysics |
		  | |
		  | Decay Curves |
		And all menu items of this `menu` are enabled
		When close application

    Scenario: Verify the menu 'Geology' has expected items with viewer license
        When user clicks on 'Geology' menu in this `menubar`
        Then the 'Geology' menu is opened from menubar
        And menu items of this `menu` are:
          | text |
		  | Learn more about Pro Geology |
		And all menu items of this `menu` are enabled
		When close application


    Scenario: Verify the menu 'Panels' has expected items with viewer license
        When user clicks on 'Panels' menu in this `menubar`
        Then the 'Panels' menu is opened from menubar
        And menu items of this `menu` are:
          | text |
          | 2D Cross Plot |
          | 2D Profile Viewer |
          | Console |
          | Controls |
          | Data Colours |
          | Decay Curves |
          | Geoscience INTEGRATOR |
          | ioGAS |
          | Objects |
          | Visual Parameters |
          | Viewport |
          | Add Viewport (max 8) |
          | Add Map Viewport (max 8) |
          | Add Spherical Viewport (max 8) |
          | Dock All Panels |
		And all menu items of this `menu` are enabled
		When close application


    Scenario: Verify the menu 'Views' has expected items with viewer license
        When user clicks on 'Views' menu in this `menubar`
        Then the 'Views' menu is opened from menubar
        And menu items of this `menu` are:
          | text | enabled |
          | No custom views (Ctrl+[F1-F10]) | False |
        When close application

    Scenario: Verify the menu 'Python' has expected items with viewer license
        When user clicks on 'Python' menu in this `menubar`
        Then the 'Python' menu is opened from menubar
        And menu items of this `menu` are:
          | text |
          | |
          | Install / Repair Python I/O |
          | Open Python terminal |
		And all menu items of this `menu` are enabled
		When close application


    Scenario: Verify the menu 'Help' has expected items with viewer license
        When user clicks on 'Help' menu in this `menubar`
        Then the 'Help' menu is opened from menubar
        And menu items of this `menu` are:
          | enabled | text |
          | True    | About |
          | True    | Check for Update |
          | True    | Open logs folder |
          | True    | Release Notes |
          | True    | Subscribe to our newsletter |
          | True    | Technical Support |
          | True    | User Guide |
		And all menu items of this `menu` are enabled
		When close application
