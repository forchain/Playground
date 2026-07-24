const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext();
  const page = await context.newPage();

  const errors = [];
  page.on('console', msg => {
    if (msg.type() === 'error') {
      errors.push(msg.text());
    }
  });

  page.on('pageerror', err => {
    errors.push(err.message);
  });

  try {
    // a. Navigate to http://localhost:8765
    console.log('Navigating to http://localhost:8765...');
    await page.goto('http://localhost:8765', { waitUntil: 'networkidle' });
    await page.screenshot({ path: '/Users/tonyoutlier/orca/workspaces/playground/rockling/screenshots/01-homepage.png' });
    console.log('Homepage loaded.');

    // b. Click on the "SQL" filter segment
    console.log('Clicking SQL filter...');
    const sqlFilter = page.locator('button.segment[data-domain="sql"]');
    await sqlFilter.click();
    await page.waitForTimeout(500);
    await page.screenshot({ path: '/Users/tonyoutlier/orca/workspaces/playground/rockling/screenshots/02-sql-filter.png' });
    console.log('SQL filter applied.');

    // c. Click on the first SQL question (sql-01)
    console.log('Clicking first SQL question (sql-01)...');
    const firstQuestion = page.locator('button.question-item[data-id="sql-01"]');
    await firstQuestion.waitFor({ state: 'visible' });
    await firstQuestion.click();
    await page.waitForTimeout(500);
    await page.screenshot({ path: '/Users/tonyoutlier/orca/workspaces/playground/rockling/screenshots/03-sql-01-loaded.png' });
    console.log('First SQL question loaded.');

    // d. Verify the question loads correctly
    const url = page.url();
    if (!url.includes('sql-01')) {
      throw new Error(`Expected URL to contain sql-01, got: ${url}`);
    }
    console.log('Verified: sql-01 is in URL');

    // e. Click "下一题 →" and verify navigation to sql-02
    console.log('Clicking next question button...');
    const nextBtn = page.locator('button:has-text("下一题")');
    await nextBtn.waitFor({ state: 'visible' });
    await nextBtn.click();
    await page.waitForTimeout(500);
    await page.screenshot({ path: '/Users/tonyoutlier/orca/workspaces/playground/rockling/screenshots/04-sql-02-loaded.png' });

    const urlAfterNext = page.url();
    if (!urlAfterNext.includes('sql-02')) {
      throw new Error(`Expected URL to contain sql-02 after clicking next, got: ${urlAfterNext}`);
    }
    console.log('Verified: navigated to sql-02');

    // f. Click "← 上一题" and verify navigation back to sql-01
    console.log('Clicking previous question button...');
    const prevBtn = page.locator('button:has-text("上一题")');
    await prevBtn.waitFor({ state: 'visible' });
    await prevBtn.click();
    await page.waitForTimeout(500);
    await page.screenshot({ path: '/Users/tonyoutlier/orca/workspaces/playground/rockling/screenshots/05-sql-01-back.png' });

    const urlAfterPrev = page.url();
    if (!urlAfterPrev.includes('sql-01')) {
      throw new Error(`Expected URL to contain sql-01 after clicking previous, got: ${urlAfterPrev}`);
    }
    console.log('Verified: navigated back to sql-01');

    // Report errors
    if (errors.length > 0) {
      console.log('\n=== CONSOLE ERRORS ===');
      errors.forEach(e => console.log('ERROR:', e));
    } else {
      console.log('\nNo console errors detected.');
    }

    console.log('\n=== ALL TESTS PASSED ===');
  } catch (err) {
    console.error('TEST FAILED:', err.message);
    await page.screenshot({ path: '/Users/tonyoutlier/orca/workspaces/playground/rockling/screenshots/error-state.png' });
    process.exit(1);
  } finally {
    await browser.close();
  }
})();
