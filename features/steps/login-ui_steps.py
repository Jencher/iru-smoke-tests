from behave import given, then

@given("Open login page")
def open_login_page(context):
    context.app.login_page.open_login_page()


@then("Verify email field is visible")
def verify_email(context):
    context.app.login_page.verify_email_visible()


@then("Verify password field is visible")
def verify_password(context):
    context.app.login_page.verify_password_visible()


@then("Verify continue button is clickable")
def verify_continue(context):
    context.app.login_page.verify_continue_button_clickable()