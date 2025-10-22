Feature: GA Pro Geophysics - Menu Content
    As a user
    With an active pro geophysics licence
    I want to launch the desktop GA application and access menubar and menus items
    That are exposed by pro geophysics license

    Background:
        Given the Analyst application is started with '--geophysics' option
		Then the menubar is visible

    Scenario: Verify the menubar has expected items with pro geophysics license
        Then menu items of this `menubar` are:
          | text |
          | File |
          | Utilities |
          | Drillholes |
          | Geophysics |
          | Geology |
          | Panels |
          | Views |
          | Python |
          | Help |
		And all menu items of this `menubar` are enabled
		And this `menubar` matches 'menubar' visual
		When close application


    Scenario: Verify the menu 'Files' has expected items with pro geophysics license
        When user clicks on 'File' menu in this `menubar`
        Then the 'File' menu is opened from menubar
        Then menu items of this `menu` are:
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
          | Connect to ioGAS |
          | Enable Monitoring Directory |
          | How to Connect to Maxwell |
          | Import |
          | Learn more about Pro Geology |
          | License Management |
          | Exit |
		And all menu items of this `menu` are enabled
        And this `menu` matches 'File_menu' visual
        When close application


    Scenario: Verify the menu 'Utilities' has expected items with pro geophysics license
        When user clicks on 'Utilities' menu in this `menubar`
        Then the 'Utilities' menu is opened from menubar
        And menu items of this `menu` are:
          # section titles are captured as actions with empty text
          | text |
          | |
          | 2D Grid Designer |
          | Block Model Designer |
          | Octree Grid Designer |
          | Surface Designer |
          | VP Layered Model Designer |
          | VP Unconstrained Model Designer |
          | |
          | Data Type List |
          | Group Data |
          | K-Means Clustering |
          | Manage Metadata |
          | Minimum Curvature Gridding |
          | Script |
          | Set Object Datetime Information |
          | Statistics |
          | Ternary Colour |
          | Time Animation |
          | Transfer Data |
          | |
          | Coordinate System Transformation |
          | Drape On |
          | Specify Coordinate System |
          | Translate/Rotate/Scale Objects |
          | |
          | 2D Cross Plot |
        And all menu items of this `menu` are enabled
        And this `menu` matches 'Utilities_menu' visual
        When close application


    Scenario: Verify the menu 'Drillholes' has expected items with pro geophysics license
        When user clicks on 'Drillholes' menu in this `menubar`
        Then the 'Drillholes' menu is opened from menubar
        And menu items of this `menu` are:
          | text |
          | Calculate Distance to Drillholes |
          | Copy Drillhole in Grid Pattern |
          | Create Target |
          | Desurvey Drillholes |
          | Drillhole Designer |
          | Drillhole Statistics |
          | Manual Drillhole Designer |
          | |
          | Drillhole Monitoring |
		And all menu items of this `menu` are enabled
		And this `menu` matches 'Drillholes_menu' visual
		When close application


    Scenario: Verify the menu 'Geophysics' has expected items with pro geophysics license
        When user clicks on 'Geophysics' menu in this `menubar`
        Then the 'Geophysics' menu is opened from menubar
        And menu items of this `menu` are:
          | text |
          | Compute Forward Model |
          | Compute Unconstrained Inversion |
		  | Create EM Dataset |
		  | Create GIFtools Group |
		  | Electromagnetic Field Modelling |
		  | Fullagar Geophysics |
		  | Processing |
		  | SimPEG Python Interface |
		  | VPem1D |
		  | VPmg |
		  | |
		  | Decay Curves |
		  | Survey Designer |
		And all menu items of this `menu` are enabled
		And this `menu` matches 'Geophysics_menu' visual
		When close application

    Scenario: Verify the menu 'Geology' has expected items with pro geophysics license
        When user clicks on 'Geology' menu in this `menubar`
        Then the 'Geology' menu is opened from menubar
        And menu items of this `menu` are:
          | text |
          | Learn more about Pro Geology |
          | Centred Log Ratio |
          | DBSCAN |
          | GemPy Implicit Modelling |
          | Neural Kriging |
          | Principal Component Analysis |
          | RBF Interpolation |
		And all menu items of this `menu` are enabled
		And this `menu` matches 'Geology_menu' visual
		When close application

    Scenario: Verify the menu 'Panels' has expected items with pro geophysics license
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
          | Drillhole Monitoring |
          | Geoscience INTEGRATOR |
          | ioGAS |
          | Objects |
          | Survey Designer |
          | Visual Parameters |
          | Viewport |
          | Add Viewport (max 8) |
          | Add Map Viewport (max 8) |
          | Add Spherical Viewport (max 8) |
          | Dock All Panels |
		And all menu items of this `menu` are enabled
		And this `menu` matches 'Panels_menu' visual
		When close application


    Scenario: Verify the menu 'Views' has expected items with pro geophysics license
        When user clicks on 'Views' menu in this `menubar`
        Then the 'Views' menu is opened from menubar
        And menu items of this `menu` are:
          | text | enabled |
          | No custom views (Ctrl+[F1-F10]) | False |
        And this `menu` matches 'Views_menu' visual
        When close application


    Scenario: Verify the menu 'Python' has expected items with pro geophysics license
        When user clicks on 'Python' menu in this `menubar`
        Then the 'Python' menu is opened from menubar
        And menu items of this `menu` are:
          | text |
          | geoh5py/geoapps Documentation |
          | Scripts Directory |
          | Working Directory |
          | |
          | Compute Distance to Object |
          | |
          | Install / Repair Python Pro Geophysics |
          | Open Python terminal |
		And all menu items of this `menu` are enabled
		And this `menu` matches 'Python_menu' visual
		When close application

    Scenario: Verify the menu 'Help' has expected items with pro geophysics license
        When user clicks on 'Help' menu in this `menubar`
        Then the 'Help' menu is opened from menubar
        And menu items of this `menu` are:
          | text |
          | About |
          | Check for Update |
          | Open logs folder |
          | Release Notes |
          | Subscribe to our newsletter |
          | Technical support |
          | User Guide |
          | VPem1D User Guide |
          | VPmg User Guide |
		And all menu items of this `menu` are enabled
		And this `menu` matches 'Help_menu' visual
		When close application
