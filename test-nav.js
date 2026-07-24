const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({
    viewport: { width: 1280, height: 800 }
  });
  const page = await context.newPage();

  const consoleErrors = [];
  page.on('console', msg => {
    if (msg.type() === 'error') {
      consoleErrors.push(msg.text());
    }
  });
  page.on('pageerror', err => consoleErrors.push(err.message));

  try {
    await page.goto('http://localhost:8765/', { waitUntil: 'networkidle' });
    await page.waitForLoadState('networkidle');

    // Wait for question list
    await page.waitForSelector('#question-list .question-item', { timeout: 10000 });

    // Find and click a programming question
    const questionButtons = await page.locator('#question-list .question-item').all();
    let targetButton = null;
    for (let i = 0; i < questionButtons.length; i++) {
      const text = await questionButtons[i].textContent();
      if (text && (/Sort by Frequency/i.test(text) || /Longest Unique Substring/i.test(text) || /^\s*17\b/.test(text) || /^\s*18\b/.test(text))) {
        targetButton = questionButtons[i];
        break;
      }
    }

    // Fallback: pick first item that looks like a programming question
    if (!targetButton) {
      for (let i = 0; i < questionButtons.length; i++) {
        const text = await questionButtons[i].textContent();
        if (text && /编程/.test(text)) {
          targetButton = questionButtons[i];
          break;
        }
      }
    }

    if (!targetButton) {
      throw new Error('No suitable question button found');
    }

    const initialTitle = (await targetButton.textContent()).trim();
    console.log(`Clicking question: ${initialTitle}`);
    await targetButton.click();

    // Wait for reader to update
    await page.waitForTimeout(500);

    // Take screenshot before scrolling
    await page.screenshot({ path: '/Users/tonyoutlier/orca/workspaces/playground/rockling/screenshot-question-open.png', fullPage: true });

    // Scroll to bottom
    await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
    await page.waitForTimeout(500);

    // Verify nav buttons
    const prevBtn = page.locator('button.nav-button:has-text("上一题"), button[data-nav]:has-text("上一题")').first();
    const nextBtn = page.locator('button.nav-button:has-text("下一题"), button[data-nav]:has-text("下一题")').first();

    const prevVisible = await prevBtn.isVisible().catch(() => false);
    const nextVisible = await nextBtn.isVisible().catch(() => false);

    console.log(`上一题 visible: ${prevVisible}`);
    console.log(`下一题 visible: ${nextVisible}`);

    if (!prevVisible && !nextVisible) {
      // Also try by generic classes
      const anyNav = page.locator('.reader-nav').first();
      console.log('Looking for .reader-nav element...');
      if (await anyNav.isVisible().catch(() => false)) {
        console.log('Found reader-nav:', await anyNav.textContent());
      }
    }

    // Screenshot nav area before clicking
    await page.screenshot({ path: '/Users/tonyoutlier/orca/workspaces/playground/rockling/screenshot-nav-before.png', fullPage: true });

    let nextTitle = null;
    let prevBackTitle = null;

    if (nextVisible) {
      await nextBtn.click();
      await page.waitForTimeout(800);
      await page.screenshot({ path: '/Users/tonyoutlier/orca/workspaces/playground/rockling/screenshot-after-next.png', fullPage: true });

      // Try to read the question title from reader
      const titleEl = page.locator('.reader-header h1').first();
      nextTitle = await titleEl.textContent().catch(() => null);
      console.log(`After 下一题, title: ${nextTitle}`);

      // Scroll to bottom again
      await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
      await page.waitForTimeout(300);

      const prevBtn2 = page.locator('button.nav-button:has-text("上一题"), button[data-nav]:has-text("上一题")').first();
      if (await prevBtn2.isVisible().catch(() => false)) {
        await prevBtn2.click();
        await page.waitForTimeout(800);
        await page.screenshot({ path: '/Users/tonyoutlier/orca/workspaces/playground/rockling/screenshot-after-prev.png', fullPage: true });

        const titleEl2 = page.locator('.reader-header h1').first();
        prevBackTitle = await titleEl2.textContent().catch(() => null);
        console.log(`After 上一题, title: ${prevBackTitle}`);
      }
    }

    console.log('\n=== RESULTS ===');
    console.log(`Initial question: ${initialTitle}`);
    console.log(`Next question title: ${nextTitle}`);
    console.log(`After going back: ${prevBackTitle}`);
    console.log(`Console errors (${consoleErrors.length}):`);
    consoleErrors.forEach(e => console.log(' -', e));

  } catch (e) {
    console.error('Test failed:', e);
    await page.screenshot({ path: '/Users/tonyoutlier/orca/workspaces/playground/rockling/screenshot-error.png', fullPage: true });
  } finally {
    await browser.close();
  }
})();
