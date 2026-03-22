const { test } = require('@playwright/test');

test('scrape lee county', async ({ page }) => {
  await page.goto('https://lee.realtdm.com/public/cases/list');

  const rows = await page.locator('tr.load-case').all();

  for (const row of rows) {
    const caseID = await row.getAttribute('data-caseid');
    const caseNumber = await row.locator('td').nth(2).innerText();
    const saleDate = await row.locator('td').nth(6).innerText();
    const surplus = await row.locator('td').nth(7).innerText();

    console.log({ caseID, caseNumber, saleDate, surplus });
  }
});