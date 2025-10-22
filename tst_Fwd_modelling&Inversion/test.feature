Feature: Forward modelling and Inversion tests


    Scenario: Verify the user is able to compile data using Python for grav forward modelling and compare with existing QA-1935
        Given the Analyst application is started with '--geophysics' option
        Then the menubar is visible
        And verify the actual viewport image matches with expected 'GA_Home_page_4.6.1'
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'forward_modelling_and_inversion.geoh5' to import for GA
        And selects 'Forward' 'grav forward modelling' from object tree
        And choose the run configuration for 'grav forward modelling' as 'Gravity Forward' 'Run locally' for Forward modelling tests
        And inputs a random file name and presses Enter key
        And wait for the Gravity Forward modelling to finish running locally
        And presses Enter key
        And choose the run configuration for 'grav forward modelling' as 'Gravity Forward' 'Load results' for Forward modelling tests
        And enable checkboxes for 'Forward' 'grav forward modelling'
        And navigate through the object tree 'Forward''grav forward modelling''model''small\\_curve''Iteration\\_0\\_gxx' to check multiple objects
        And reassign datatype to 'predicted_gxx' for 'Forward''grav forward modelling''small\\_curve''Iteration\\_0\\_gxx'
        Then verify the actual viewport image matches with expected 'Grav_forward_modelling_curve_4.6.1'
        When the user copy over from 'Forward''grav forward modelling''small\\_curve''Iteration\\_0\\_gxx' to 'small\\_curve\\_gravity'
        And opens 2D cross plot to compare the result for 'small\\_curve\\_gravity' object between 'Iteration\\_0\\_gxx' and 'Iteration\\_0\\_gxx(1)'
        Then verify the value of correlation coefficient is 1
        When close application


    Scenario: Verify the user is able to compile data using Python for DC forward modelling and compare with existing QA-1937
        Given the Analyst application is started with '--geophysics' option
        Then the menubar is visible
        And verify the actual viewport image matches with expected 'GA_Home_page_4.6.1'
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'forward_modelling_and_inversion.geoh5' to import for GA
        And selects 'Forward' 'DC forward modelling' from object tree
        And choose the run configuration for 'DC forward modelling' as 'Direct Current (DC) 3D Forward' 'Run locally' for Forward modelling tests
        And inputs a random file name and presses Enter key
        And wait for the DC Forward modelling to finish running locally
        And presses Enter key
        And choose the run configuration for 'DC forward modelling' as 'Direct Current (DC) 3D Forward' 'Load results' for Forward modelling tests
        And enable checkboxes for 'Forward' 'DC forward modelling'
        And navigate through the object tree 'Forward''DC forward modelling''final\\_model''dcip\\_location\\_potentials''Iteration\\_0\\_dc' to check multiple objects
        And reassign datatype to 'predicted_dc' for 'Forward''DC forward modelling''dcip\\_location\\_potentials''Iteration\\_0\\_dc'
        Then verify the actual viewport image matches with expected 'DC_forward_modelling_curve_4.6.1'
        When the user copy over from 'Forward''DC forward modelling''dcip\\_location\\_potentials''Iteration\\_0\\_dc' to 'dcip\\_forward (potentials)'
        And opens 2D cross plot to compare the result for 'dcip\\_forward (potentials)' object between 'Iteration\\_0\\_dc' and 'Iteration\\_0\\_dc(1)'
        Then verify the value of correlation coefficient is 1
        When close application

    Scenario: Verify the user is able to compile data using Python for grav forward modelling and compare with existing QA-1935
        Given the Analyst application is started with '--geophysics' option
        Then the menubar is visible
        And verify the actual viewport image matches with expected 'GA_Home_page_4.6.1'
        When the user select the Option for - Menu  'File' 'Open Workspace'
        And the user selects a 'forward_modelling_and_inversion.geoh5' to import for GA
        And selects 'Forward' 'mag forward modelling' from object tree
        And choose the run configuration for 'mag forward modelling' as 'Magnetic Vector (MVI) Forward' 'Run locally' for Forward modelling tests
        And inputs a random file name and presses Enter key
        And wait for the Gravity Forward modelling to finish running locally
        And presses Enter key
        And choose the run configuration for 'mag forward modelling' as 'Magnetic Vector (MVI) Forward' 'Load results' for Forward modelling tests
        And enable checkboxes for 'Forward' 'mag forward modelling'
        And navigate through the object tree 'Forward''mag forward modelling''model''small\\_curve''Iteration\\_0\\_gxx' to check multiple objects
        And reassign datatype to 'predicted_gxx' for 'Forward''mag forward modelling''small\\_curve''Iteration\\_0\\_gxx'
        Then verify the actual viewport image matches with expected 'Mag_forward_modelling_curve_4.6.1'
        When the user copy over from 'Forward''mag forward modelling''small\\_curve''Iteration\\_0\\_gxx' to 'small\\_curve\\_gravity'
        And opens 2D cross plot to compare the result for 'small\\_curve\\_gravity' object between 'Iteration\\_0\\_gxx' and 'Iteration\\_0\\_gxx(1)'
        Then verify the value of correlation coefficient is 1


