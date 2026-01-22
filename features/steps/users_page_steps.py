from behave import given, when, then


@when("Click on users button on side bar menu")
def click_users_button(context):
    context.app.home_page.click_users()


@then("Verify Users page opens")
def verify_users_page_opens(context):
    context.app.users_page.verify_users_page_opened()
