Feature: Geoscience Analyst is translated according to preferred language
    As a user
    I want Analyst to apply translation to the user interface as per my user preferences.

    The language preference is set beforehand in the registry.

    Scenario Outline: the user interface is translated according to the language in the user preferences
        Given language preference is '<language>'
        Then the menubar is visible
        And this `menubar` has menu text '<tr_file>'
        And this `menubar` has menu text '<tr_utilities>'
        And this `menubar` has menu text '<tr_drillholes>'
        And this `menubar` has menu text '<tr_geophysics>'
        And this `menubar` has menu text '<tr_pannels>'
        And this `menubar` has menu text '<tr_views>'
        And this `menubar` has menu text '<tr_python>'
        And this `menubar` has menu text '<tr_help>'
        When close application
        Examples:
            | language | tr_file | tr_utilities | tr_drillholes | tr_geophysics | tr_pannels | tr_views | tr_python | tr_help |
            | French   | Fichier | Utilitaires  | Forages       | Géophysique   | Panneaux   | Vues     | Python    | Aide    |
            | Spanish  | Archivo | Utilitarios  | Perforaciones | Geofísica     | Paneles    | Vistas   | Python    | Ayuda   |
            | English  | File    | Utilities    | Drillholes    | Geophysics    | Panels    | Views    | Python    | Help    |
