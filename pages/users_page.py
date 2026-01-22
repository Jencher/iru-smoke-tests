from pages.base_page import Page


class UsersPage(Page):

    def verify_users_page_opened(self):
        query = 'https://qahw.kandji.io/users'
        self.verify_url_contains_query(query)