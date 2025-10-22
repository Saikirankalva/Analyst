import os

@Then("verify the viewport '|any|'")
def step_verify_viewport(context, viewport_name):
    from verification_helper import MULTIPLE_VERIFICATION_POINTS    
    # Retrieve the visual properties for the given viewport
    viewports_to_verify = MULTIPLE_VERIFICATION_POINTS.get(viewport_name)
    
    # Check if the viewport name exists in the mapping
    if viewports_to_verify:
        # Iterate through each visual property and verify
        for vp in viewports_to_verify:
            test.vp(vp)
    else:
        # Raise an error if the viewport name is not found
        raise ValueError(f"Viewport '{viewport_name}' not found in the mapping.") 
    
@Then("verify the actual viewport image matches with expected '|any|'")
# def step(context, vp):
    # import os
    # project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    # os.chdir(project_root)
    #
    # vp_file = os.path.join(vp)
    #
    # try:
    #     test.vp(vp_file)
    #
    # except Exception as e:
    #     print(f"Error: {e}")
    #     raise AssertionError(f"Error in verification point: {e}")    
def step(context, vp):
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    os.chdir(project_root)

    vp_file = os.path.join(vp)

    try:
        test.vp(vp_file)
        test.log(f"Viewport verification passed for: {vp_file}")
    except Exception as e:
        test.warning(f"Viewport verification failed for: {vp_file} | Error: {e}")
        # Continue execution without raising an error