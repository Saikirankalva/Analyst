Feature: Geoscience Analyst is Connected to Geoscience Integrator and access all projects.

    Scenario: Verify user is able to connect to Geoscience Integrator and access Projects
		Given the Analyst application is started with '--geophysics' option
        Then verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
        And user select 'Dev' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Sais QA Project' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        Then verify the actual viewport image matches with expected 'Visual_Connection_to_Geoscience_Integrator_4.5'
        When close application


	Scenario: Verify user can query the data gathered from GI in GA for Drillholes and wells QA-1844
		Given the Analyst application is started with '--geophysics' option
        Then verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
        And user select 'Dev' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Drillholes & wells' theme under object tree
        And user clicks on the dataset 'Drillholes & wells' under object tree
        And the user scrolls down to the end of the Geoscience Integrator panel
        And user runs query on Geoscience Integrator panel by clicking on Run button
        And the user zooms in using mouse scroll
        And the user zooms in using mouse scroll
        And the user zooms in using mouse scroll
        Then verify the actual viewport image matches with expected 'Visual_Drillholes_without_filter_4.5.1'
        When user clicks on Drillholes checkbox on Geoscience Integrator panel
        And user checks a few drillholes
        And the user scrolls down to the middle of the Geoscience Integrator panel
        And user clicks on Samples checkbox on Geoscience Integrator panel
        And user checks a few Samples
        And the user scrolls down to the end of the Geoscience Integrator panel
        And user runs query on Geoscience Integrator panel by clicking on Run button
        And the user zooms in using mouse scroll
        And the user zooms in using mouse scroll
        And the user deletes the existing query
        Then verify the actual viewport image matches with expected 'Visual_Drillholes_with_filter_4.5.1'
        When close application


	Scenario: Verify user can query the data gathered from GI in GA for Samples theme QA-1846
	    Given the Analyst application is started with '--geophysics' option
        Then verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
        And user select 'Dev' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Samples' theme under object tree
        And user clicks on the dataset 'Samples' under object tree
        And the user scrolls down to the end of the Geoscience Integrator panel
        And the user uncheck bounding box and run Query
        Then verify the actual viewport image matches with expected 'Visual_Samples_without_filter_4.5.1'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Samples' theme under object tree
        And user clicks on the dataset 'Samples' under object tree
        And user select samples group box for selecting samples
        And user select samples from the list
        And the user scrolls down to the end of the Geoscience Integrator panel
        And the user uncheck bounding box and run Query
        Then verify the actual viewport image matches with expected 'Visual_Samples_filterbyIDs_4.5.1'
        When close application

	Scenario: Verify user can query the data gathered from GI in GA for Mobile Equipment QA-1847
		Given the Analyst application is started with '--geophysics' option
        Then verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
        And user select 'Dev' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Mine production''Equipment''Mobile equipment' theme under object tree for sub-sub-theme
        And user clicks on the dataset 'Mobile equipment' under object tree
        And the user scrolls down to the end of the Geoscience Integrator panel
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_ME_without_filter_4.5.1'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
        And user select 'Dev' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Mine production''Equipment''Mobile equipment' theme under object tree for sub-sub-theme
        And user clicks on the dataset 'Mobile equipment' under object tree
        And user clicks on Mobile Equipment Units checkbox on Geoscience Integrator panel
        And user checks a few Mobile Equipment Units
        And the user scrolls down to the end of the Geoscience Integrator panel
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_ME_with_filter_4.5.1'
        When close application


	Scenario: Verify user can query the data gathered from GI in GA for Fusion Models Theme QA-1853
		Given the Analyst application is started with '--geophysics' option
        Then verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
        And user select 'Dev' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Fusion models' theme under object tree
        And user clicks on the dataset 'Fusion models' under object tree
        And the user scrolls down to the end of the Geoscience Integrator panel for Fusion models theme
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Fusion_models_4.5.1'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
        And user select 'Dev' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Fusion models' theme under object tree
        And user clicks on the dataset 'Fusion models' under object tree
        And the user scrolls down to the middle of the Geoscience Integrator panel for Fusion models theme
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        When close application


	Scenario: Verify user can query the data gathered from GI in GA for Points Type Themes QA-1856
	    Given the Analyst application is started with '--geophysics' option
        Then verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
        And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Models, maps and sections' 'Points' theme under object tree for sub-theme
        And user clicks on the dataset 'Points' under object tree
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Points_without_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Models, maps and sections' 'Points' theme under object tree for sub-theme
        And user clicks on the dataset 'Points' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Points_with_Tags_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Models, maps and sections' 'Points' theme under object tree for sub-theme
        And user clicks on the dataset 'Points' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Points_with_Tags_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Models, maps and sections' 'Points' theme under object tree for sub-theme
        And user clicks on the dataset 'Points' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Points_with_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Models, maps and sections' 'Points' theme under object tree for sub-theme
        And user clicks on the dataset 'Points' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'No'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Points_with_no_Files_filter_4.5.2'
        When close application


		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		When the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Models, maps and sections' 'Grids' theme under object tree for sub-theme
        And user clicks on the dataset 'Grids' under object tree
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Grids_without_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Models, maps and sections' 'Grids' theme under object tree for sub-theme
        And user clicks on the dataset 'Grids' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Grids_with_Tags_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Models, maps and sections' 'Grids' theme under object tree for sub-theme
        And user clicks on the dataset 'Grids' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Grids_with_Tags_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Models, maps and sections' 'Grids' theme under object tree for sub-theme
        And user clicks on the dataset 'Grids' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Grids_with_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Models, maps and sections' 'Grids' theme under object tree for sub-theme
        And user clicks on the dataset 'Grids' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'No'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Grids_with_no_Files_filter_4.5.2'
        When close application


		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Geophysics' 'Airborne geophysics' theme under object tree for sub-theme
    	And user clicks on the dataset 'Airborne' under object tree
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Airborne_without_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Geophysics' 'Airborne geophysics' theme under object tree for sub-theme
    	And user clicks on the dataset 'Airborne' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Airborne_with_Tags_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Geophysics' 'Airborne geophysics' theme under object tree for sub-theme
    	And user clicks on the dataset 'Airborne' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Airborne_with_Tags_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Geophysics' 'Airborne geophysics' theme under object tree for sub-theme
    	And user clicks on the dataset 'Airborne' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Airborne_with_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Geophysics' 'Airborne geophysics' theme under object tree for sub-theme
    	And user clicks on the dataset 'Airborne' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'No'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Airborne_with_no_Files_filter_4.5.2'


		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
    	And user expands the 'Geophysics' 'Borehole geophysics' theme under object tree for sub-theme
   	 	And user clicks on the dataset 'Borehole' under object tree
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Borehole_without_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Geophysics' 'Borehole geophysics' theme under object tree for sub-theme
   	 	And user clicks on the dataset 'Borehole' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Borehole_with_Tags_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Geophysics' 'Borehole geophysics' theme under object tree for sub-theme
   	 	And user clicks on the dataset 'Borehole' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Borehole_with_Tags_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Geophysics' 'Borehole geophysics' theme under object tree for sub-theme
   	 	And user clicks on the dataset 'Borehole' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Borehole_with_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Geophysics' 'Borehole geophysics' theme under object tree for sub-theme
   	 	And user clicks on the dataset 'Borehole' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'No'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Borehole_with_no_Files_filter_4.5.2'

		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
   	 	And user expands the 'Geophysics' 'Ground geophysics' theme under object tree for sub-theme
    	And user clicks on the dataset 'Ground' under object tree
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Ground_without_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Geophysics' 'Ground geophysics' theme under object tree for sub-theme
    	And user clicks on the dataset 'Ground' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Ground_with_Files_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Geophysics' 'Ground geophysics' theme under object tree for sub-theme
    	And user clicks on the dataset 'Ground' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Ground_with_Tags_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Geophysics' 'Ground geophysics' theme under object tree for sub-theme
    	And user clicks on the dataset 'Ground' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Ground_with_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Geophysics' 'Ground geophysics' theme under object tree for sub-theme
    	And user clicks on the dataset 'Ground' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'No'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Ground_with_no_Files_filter_4.5.2'


		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
    	And user expands the 'Targets & anomalies' 'Targets' theme under object tree for sub-theme
    	And user clicks on the dataset 'Targets' under object tree
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Targets_without_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Targets & anomalies' 'Targets' theme under object tree for sub-theme
    	And user clicks on the dataset 'Targets' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Targets_with_Tags_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Targets & anomalies' 'Targets' theme under object tree for sub-theme
    	And user clicks on the dataset 'Targets' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Targets_with_Tags_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Targets & anomalies' 'Targets' theme under object tree for sub-theme
    	And user clicks on the dataset 'Targets' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Targets_with_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Targets & anomalies' 'Targets' theme under object tree for sub-theme
    	And user clicks on the dataset 'Targets' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'No'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Targets_with_no_Files_filter_4.5.2'


		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
    	And user expands the 'Targets & anomalies' 'Anomalies' theme under object tree for sub-theme
    	And user clicks on the dataset 'Anomalies' under object tree
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Anomalies_without_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Targets & anomalies' 'Anomalies' theme under object tree for sub-theme
    	And user clicks on the dataset 'Anomalies' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Anomalies_with_Tags_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Targets & anomalies' 'Anomalies' theme under object tree for sub-theme
    	And user clicks on the dataset 'Anomalies' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Anomalies_with_Tags_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Targets & anomalies' 'Anomalies' theme under object tree for sub-theme
    	And user clicks on the dataset 'Anomalies' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Anomalies_with_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Targets & anomalies' 'Anomalies' theme under object tree for sub-theme
    	And user clicks on the dataset 'Anomalies' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'No'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Anomalies_with_no_Files_filter_4.5.2'

		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
    	And user expands the 'Observation points' theme under object tree
    	And user clicks on the dataset 'Observation' under object tree
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Observation_without_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
		And user expands the 'Observation points' theme under object tree
    	And user clicks on the dataset 'Observation' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Observation_with_Tags_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Observation points' theme under object tree
    	And user clicks on the dataset 'Observation' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Observation_with_Tags_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Observation points' theme under object tree
    	And user clicks on the dataset 'Observation' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Observation_with_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Observation points' theme under object tree
    	And user clicks on the dataset 'Observation' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'No'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Observation_with_no_Files_filter_4.5.2'
        When close application

	Scenario: Verify user can query the data gathered from GI in GA for Events Type Themes QA-1857
	    Given the Analyst application is started with '--geophysics' option
        Then verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
        And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Mine production' 'Blasting' theme under object tree for sub-theme
        And user clicks on the dataset 'Blasting' under object tree
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Blasting_without_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Mine production' 'Blasting' theme under object tree for sub-theme
        And user clicks on the dataset 'Blasting' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Blasting_with_Tags_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Mine production' 'Blasting' theme under object tree for sub-theme
        And user clicks on the dataset 'Blasting' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Blasting_with_Tags_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Mine production' 'Blasting' theme under object tree for sub-theme
        And user clicks on the dataset 'Blasting' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Blasting_with_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Mine production' 'Blasting' theme under object tree for sub-theme
        And user clicks on the dataset 'Blasting' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'No'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Blasting_with_no_Files_filter_4.5.2'


        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
    	And user expands the 'Incidents' theme under object tree
		And user clicks on the dataset 'Incidents' under object tree
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Incidents_without_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
		And user expands the 'Incidents' theme under object tree
		And user clicks on the dataset 'Incidents' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Incidents_with_Tags_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Incidents' theme under object tree
		And user clicks on the dataset 'Incidents' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Incidents_with_Tags_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Incidents' theme under object tree
		And user clicks on the dataset 'Incidents' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Incidents_with_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Incidents' theme under object tree
		And user clicks on the dataset 'Incidents' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'No'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Incidents_with_no_Files_filter_4.5.2'


        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
    	And user expands the 'Geotechnical' 'Microseismic' theme under object tree for sub-theme
		And user clicks on the dataset 'Microseismic' under object tree
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Microseismic_without_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
		And user expands the 'Geotechnical' 'Microseismic' theme under object tree for sub-theme
		And user clicks on the dataset 'Microseismic' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Microseismic_with_Tags_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Geotechnical' 'Microseismic' theme under object tree for sub-theme
		And user clicks on the dataset 'Microseismic' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Microseismic_with_Tags_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Geotechnical' 'Microseismic' theme under object tree for sub-theme
		And user clicks on the dataset 'Microseismic' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Microseismic_with_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Geotechnical' 'Microseismic' theme under object tree for sub-theme
		And user clicks on the dataset 'Microseismic' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'No'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Microseismic_with_no_Files_filter_4.5.2'


	Scenario: Verify user can query the data gathered from GI in GA for Fixed Plant Activity Theme QA-1854
	    Given the Analyst application is started with '--geophysics' option
#        Then verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
        And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Mine production''Equipment''Fixed plant activity' theme under object tree for sub-sub-theme
        And user clicks on the dataset 'Fixed dataset' under object tree
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_FPA_without_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Mine production''Equipment''Fixed plant activity' theme under object tree for sub-sub-theme
        And user clicks on the dataset 'Fixed dataset' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_FPA_with_Tags_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Mine production''Equipment''Fixed plant activity' theme under object tree for sub-sub-theme
        And user clicks on the dataset 'Fixed dataset' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_FPA_with_Tags_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Mine production''Equipment''Fixed plant activity' theme under object tree for sub-sub-theme
        And user clicks on the dataset 'Fixed dataset' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_FPA_with_Files_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Mine production''Equipment''Fixed plant activity' theme under object tree for sub-sub-theme
        And user clicks on the dataset 'Fixed dataset' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'No'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_FPA_with_no_Files_filter_4.5.2'
        When close application


	Scenario: Verify user can query the data gathered from GI in GA for Instrument Reading themes QA-1855
	    Given the Analyst application is started with '--geophysics' option
        Then verify the actual viewport image matches with expected 'GA_Home_page_4.5'
        When the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
        And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Geotechnical' 'Ground deformation' theme under object tree for sub-theme
        And user clicks on the dataset 'GDeform' under object tree
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_GDeform_without_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Geotechnical' 'Ground deformation' theme under object tree for sub-theme
        And user clicks on the dataset 'GDeform' under object tree
        And the user scrolls down to the middle of the Geoscience Integrator panel for GDeformation
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_GDeform_with_Files_filter_4.5.2'

		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
        When the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
        And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Geotechnical' 'Stress' theme under object tree for sub-theme
        And user clicks on the dataset 'Stress' under object tree
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Stress_without_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Geotechnical' 'Stress' theme under object tree for sub-theme
        And user clicks on the dataset 'Stress' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Stress_with_Tags_filter_4.5.2'

		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
        When the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
        And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Ventilation & gas monitoring' 'Ventilation' theme under object tree for sub-theme
        And user clicks on the dataset 'Ventilation' under object tree
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Ventilation_without_filter_4.5.2'
		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Ventilation & gas monitoring' 'Ventilation' theme under object tree for sub-theme
        And user clicks on the dataset 'Ventilation' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Ventilation_with_Files_filter_4.5.2'

		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
        When the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
        And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Ventilation & gas monitoring' 'Gas monitoring' theme under object tree for sub-theme
        And user clicks on the dataset 'Gas_monitoring' under object tree
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Gas monitoring_without_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Ventilation & gas monitoring' 'Gas monitoring' theme under object tree for sub-theme
        And user clicks on the dataset 'Gas_monitoring' under object tree
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'No'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Gas monitoring_with_no_Files_filter_4.5.2'

		When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
        When the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
        And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Mine production' 'Production area' theme under object tree for sub-theme
        And user clicks on the dataset 'Production_area' under object tree
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Prod_area_without_filter_4.5.2'
        When the user select the Option for - Menu  'File' 'New Workspace'
		And the user click on No for saving work space
		And the user select the Option for - Menu  'File' 'Connect to Geoscience INTEGRATOR'
		And user select 'Release' server for GI
        And user enter 'Email' and 'Password'
        And click on Ok button for geoscience Integrator credentials screen
        And user select 'Project_For_Analyst' from drop down
        And user click on Load button for geoscience Integrator credentials screen
        And user expands the 'Mine production' 'Production area' theme under object tree for sub-theme
        And user clicks on the dataset 'Production_area' under object tree
        And the user clicks on tags checkbox on Geoscience Analyst
        And the user select tags 'A'
        And the user clicks on Files or Maps checkbox on Geoscience Integrator panel
        And the user chooses Files or Maps association to 'Yes'
        And user runs query on Geoscience Integrator panel by clicking on Run button
        Then verify the actual viewport image matches with expected 'Visual_Prod_area_with_Tags_Files_filter_4.5.2'

