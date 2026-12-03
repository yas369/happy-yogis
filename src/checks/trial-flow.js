const assert = require('node:assert/strict');
const { chromium } = require('playwright');

const base = process.env.HAPPY_YOGIS_TEST_URL || 'http://127.0.0.1:8123';
const pages = [
    { path: '/', park: 'Park 63', online: 'Online', women: 'Ladies only' },
    { path: '/ta/index.html', park: 'பார்க் 63', online: 'ஆன்லைன்', women: 'பெண்கள் மட்டும்' },
];
const pick = '[data-trial-picker]';

async function trialFlow(browser, locale, width) {
    const page = await browser.newPage({viewport: {width, height: 850}, reducedMotion: 'reduce'});
    try {
        const errors = [];
        page.on('pageerror', error => errors.push(error.message));
        await page.goto(base + locale.path);
        const button = page.locator('[data-trial-open]');
        const hero = page.locator('.studio-hero');
        const photo = hero.locator('.hero__shot');
        const dialog = page.getByRole('dialog');

        assert(await hero.locator('.hero-review').isVisible(), 'student review should appear in the hero');
        const [ctaBox, photoBox] = await Promise.all([button.boundingBox(), photo.boundingBox()]);
        if (width < 900) assert(ctaBox.y + ctaBox.height <= photoBox.y, 'primary CTA must precede photo on phones');
        assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'page overflows horizontally');

        await button.focus();
        await page.keyboard.press('Enter');
        await dialog.waitFor();
        assert.equal(await page.locator(pick).count(), 1, 'only one working picker');
        assert.equal(await dialog.locator(pick).count(), 1);
        assert(await dialog.locator('[data-trial-centre]').evaluate(el => document.activeElement === el));

        await dialog.locator('[data-trial-centre]').selectOption('park');
        await dialog.locator('[data-trial-mode]').selectOption('online');
        await dialog.locator('[data-trial-batch]').selectOption('park-0');
        const href = new URL(await dialog.locator('[data-trial-link]').getAttribute('href'));
        assert.equal(href.hostname, 'wa.me');
        const draft = href.searchParams.get('text');
        for (const part of [locale.park, locale.online, '5:30', '6:30', 'IST']) assert(draft.includes(part), part);
        assert(await dialog.evaluate(el => el.scrollWidth <= el.clientWidth + 1), 'dialog overflows horizontally');

        if (width === 390) {
            await page.addScriptTag({path: require.resolve('axe-core/axe.min.js')});
            const violations = await page.evaluate(async () => (await axe.run('[data-trial-dialog]', {
                runOnly: {type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']}
            })).violations.map(v => v.id));
            assert.deepEqual(violations, [], 'trial dialog accessibility checks');
        }

        await page.keyboard.press('Escape');
        await dialog.waitFor({state: 'hidden'});
        await page.waitForFunction(() => document.activeElement === document.querySelector('[data-trial-open]'));
        assert.equal(await page.locator('#enquire ' + pick).count(), 1, 'inline fallback restored');

        await page.locator('[data-schedule-filter]').selectOption('ssm');
        const slot = page.locator('[data-pick-batch]').filter({hasText: locale.women});
        await slot.click();
        await dialog.waitFor();
        const slotDraft = new URL(await dialog.locator('[data-trial-link]').getAttribute('href')).searchParams.get('text');
        for (const part of ['10:00', '11:00', locale.women]) assert(slotDraft.includes(part), part);
        await dialog.locator('[data-trial-close]').click();
        await dialog.waitFor({state: 'hidden'});
        assert.deepEqual(errors, []);
        console.log(`PASS ${locale.path} at ${width}px: layout, keyboard, WhatsApp draft, batch shortcut`);
    } finally {
        await page.close();
    }
}

(async () => {
    const options = process.env.CHROMIUM_PATH ? {executablePath: process.env.CHROMIUM_PATH} : {};
    const browser = await chromium.launch(options);
    try {
        for (const locale of pages) {
            for (const width of [320, 390, 1280]) await trialFlow(browser, locale, width);
            const noJS = await browser.newPage({javaScriptEnabled: false});
            await noJS.goto(base + locale.path);
            await noJS.locator('[data-trial-open]').click();
            assert(new URL(noJS.url()).hash === '#enquire');
            assert(await noJS.locator('#enquire [data-trial-link]').isVisible());
            await noJS.close();
            console.log(`PASS ${locale.path}: no-JavaScript enquiry fallback`);
        }
    } finally {
        await browser.close();
    }
})().catch(error => { console.error(error); process.exitCode = 1; });
