from behave import given, when, then


@when('User enters email "{email}"')
def enter_email(context, email):
    context.app.login_page.enter_email(email)


@when('User enters password "{password}"')
def enter_password(context, password):
    context.app.login_page.enter_password(password)


@when("User clicks Continue button")
def click_continue(context):
    context.app.login_page.click_continue()