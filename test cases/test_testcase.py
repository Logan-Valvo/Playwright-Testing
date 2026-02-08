from playwright.sync_api import Page, expect
from resource.login import MasterLogin

def test_espn_login(page: Page):
    login = MasterLogin(page)   
    login.espn_login()

def test_espn_get_giannis_antetokounmpo_salary(page: Page):
    login = MasterLogin(page)   
    login.espn_login()
    page.get_by_role("link", name="NBA", exact=True).hover()
    page.get_by_role("link", name="Milwaukee Bucks").click()
    page.get_by_role("link", name="Roster").click()
    table_body = page.locator("tbody.Table__TBODY")
    expect(table_body).to_be_visible(timeout=10000)
    giannis_row = table_body.locator("tr", has_text="Giannis Antetokounmpo")
    expect(giannis_row).to_be_visible(timeout=5000)
    cells = giannis_row.locator("td")
    last_cell = cells.nth(-1)
    salary = last_cell.inner_text().strip()
    print(f"Giannis Antetokounmpo salary: {salary}")
    assert salary == "$54,126,450"



    

