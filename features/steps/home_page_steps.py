from behave import given, when, then


@given("Open home page")
def open_home_page(context):
    context.app.home_page.open_home_page()


@then("Verify logo is visible")
def verify_logo_visible(context):
    context.app.home_page.verify_logo_visible()


@then("Verify sidebar is presented")
def verify_sidebar_presented(context):
    context.app.home_page.verify_sidebar_presented()


@then("Verify users page button is clickable")
def verify_users_button_clickable(context):
    context.app.home_page.verify_users_btn_clickable()
