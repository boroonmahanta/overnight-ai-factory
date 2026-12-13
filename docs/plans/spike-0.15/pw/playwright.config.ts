// The locked-suite leg of spike 0.15: settings as the gate's kit has them
// (playwright.lcp.config.ts), with the gate's --trace=off on the command line.
import * as path from 'node:path';
import { defineConfig } from '@playwright/test';

const ev = process.env.EVIDENCE_DIR!;
process.env.PLAYWRIGHT_JUNIT_OUTPUT_FILE ??= path.join(ev, 'junit.xml');
process.env.PLAYWRIGHT_HTML_OUTPUT_DIR ??= path.join(ev, 'playwright-report');
process.env.PLAYWRIGHT_HTML_OPEN ??= 'never';

export default defineConfig({
  testDir: '.',
  testMatch: ['**/*.spec.ts'],
  workers: 1,
  fullyParallel: false,
  retries: 1,
  timeout: 60_000,
  outputDir: path.join(ev, 'artifacts'),
  reporter: [['list'], ['html', { outputFolder: path.join(ev, 'playwright-report'), open: 'never' }],
             ['junit', { outputFile: path.join(ev, 'junit.xml') }]],
  use: {
    trace: 'on-first-retry',
    screenshot: 'only-on-failure',
    video: 'off',
    viewport: { width: 1920, height: 1080 },
    locale: 'en-US',
  },
});
