// Capture App Store screenshots from the live site at Apple's iPhone sizes.
//
//   IRIS_SESSION_COOKIE=... FONT_DIR=... node agent/appstore/capture-screenshots.mjs
//
// The account should hold a short sample conversation. FONT_DIR holds
// g.ttf and gi.ttf (Gelasio, metric-compatible with the Georgia iPhones have).
// PLAYWRIGHT names the module when this repo does not have it installed.
const { chromium } = await import(process.env.PLAYWRIGHT ?? 'playwright')
import fs from 'node:fs'
import path from 'node:path'

const OUT = path.join(import.meta.dirname, 'screenshots')
const token = process.env.IRIS_SESSION_COOKIE
const font = (f) => fs.readFileSync(path.join(process.env.FONT_DIR, f)).toString('base64')
const css = [['g.ttf', 'normal'], ['gi.ttf', 'italic']].map(([f, style]) =>
  `@font-face{font-family:Georgia;font-style:${style};font-weight:400 700;src:url(data:font/ttf;base64,${font(f)})}`).join('')

// Points at 3x: 1206x2622 (Dynamic Island, medium) and 1320x2868 (large).
const SIZES = { '6.3in-1206x2622': [402, 874], '6.9in-1320x2868': [440, 956] }

const browser = await chromium.launch({
  headless: true,
  // a fake microphone, so the app's microphone prompt does not cover the screen
  args: ['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'],
})
for (const [name, [width, height]] of Object.entries(SIZES)) {
  const ctx = await browser.newContext({
    viewport: { width, height }, deviceScaleFactor: 3, isMobile: true, hasTouch: true, permissions: ['microphone'],
  })
  await ctx.addCookies([{ name: 'iris_session', value: token, domain: 'askiris.chat', path: '/', secure: true, httpOnly: true }])
  const page = await ctx.newPage()
  const shot = async (label) => {
    await page.addStyleTag({ content: css })
    await page.evaluate(() => document.fonts.ready)
    await page.waitForTimeout(1200)
    await page.screenshot({ path: path.join(OUT, `${name}-${label}.png`) })
  }
  await page.goto('https://askiris.chat/')
  await page.getByText('Hamburg').first().waitFor({ timeout: 30000 })
  await page.waitForTimeout(2500)
  await shot('1-conversation')
  await page.getByText('Hafen', { exact: true }).first().click()
  await page.waitForTimeout(3000)
  await shot('2-word')
  // A fresh load closes the popover. The menu shows the account's email
  // address, so it is opened only to reach the word list, not captured.
  await page.goto('https://askiris.chat/')
  await page.getByText('Hamburg').first().waitFor({ timeout: 30000 })
  await page.getByRole('button', { name: 'More' }).click()
  await page.getByText('Progress', { exact: true }).click()
  await page.getByText('Words', { exact: true }).click()
  await page.getByText('Study list', { exact: true }).first().click()
  await page.waitForTimeout(3000)
  await shot('3-study-list')
  await ctx.close()
}
await browser.close()
