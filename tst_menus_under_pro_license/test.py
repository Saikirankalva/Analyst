source(findFile("scripts", "python/bdd.py"))

collectStepDefinitions("./steps", "../shared/steps")


def main():
    testSettings.throwOnFailure = True
    runFeatureFile("test.feature")
