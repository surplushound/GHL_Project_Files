const { test } = require('@playwright/test');

test('capture lee county requests', async ({ page }) => {

  test.setTimeout(120000); // allow 2 minutes

  // 👇 THIS is the listener (put it at the top, before goto)
  page.on('request', req => {
    console.log('URL:', req.url());
  });

  await page.goto('https://lee.realtdm.com', {
    waitUntil: 'domcontentloaded'
  });

  console.log('Click search on the site...');

  // give yourself time to interact
  await page.waitForTimeout(60000);
});