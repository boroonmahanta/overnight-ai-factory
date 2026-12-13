import * as path from 'node:path';
import { test, expect } from '@playwright/test';

const PAGE = 'http://127.0.0.1:8099/settings.html';

test('settings page shows its heading', async ({ page }) => {
  await page.goto(PAGE);
  await expect(page.getByRole('heading', { name: 'Settings' })).toBeVisible();
  // The kit's tests save their own evidence screenshots (LCP_EVIDENCE_DIR).
  await page.screenshot({ path: path.join(process.env.EVIDENCE_DIR!, 'screens', 'settings-locked.png'), fullPage: true });
});

test('settings page shows a field that is not there (fails on purpose)', async ({ page }) => {
  await page.goto(PAGE);
  await expect(page.getByText('A field that does not exist')).toBeVisible({ timeout: 3_000 });
});
