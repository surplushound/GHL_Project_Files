const { test } = require('@playwright/test');

test('scrape lee county', async ({ page }) => {
  await page.goto('https://lee.realtdm.com/public/cases/list');

  await page.waitForSelector('tr.load-case');

  const rows = await page.locator('tr.load-case').all();

  console.log('Rows found:', rows.length);
});