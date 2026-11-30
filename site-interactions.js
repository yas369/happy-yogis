'use strict';

const tamil = document.documentElement.lang === 'ta';
const show = (element) => { if (element) element.hidden = false; };
const selectedText = (select) => select.selectedOptions[0].textContent;

const schedule = document.querySelector('[data-trial-schedule]');
const picker = document.querySelector('[data-trial-picker]');

if (schedule && picker) {
    const centreFilter = schedule.querySelector('[data-schedule-filter]');
    const rows = [...schedule.querySelectorAll('[data-schedule-centre]')];
    const batches = [...schedule.querySelectorAll('[data-pick-batch]')];
    const next = schedule.querySelector('[data-next-batch]');
    const centre = picker.querySelector('[data-trial-centre]');
    const mode = picker.querySelector('[data-trial-mode]');
    const batch = picker.querySelector('[data-trial-batch]');
    const link = picker.querySelector('[data-trial-link]');
    const destination = new URL(link.href);
    const clock = new Intl.DateTimeFormat('en-GB', {
        timeZone: 'Asia/Kolkata', weekday: 'short', hour: '2-digit',
        minute: '2-digit', hourCycle: 'h23',
    });

    const label = (element) => element.querySelector('.slot__t').textContent;
    function updateLink() {
        const details = [selectedText(centre), selectedText(mode)];
        if (batch.value) details.push(selectedText(batch) + ' IST');
        destination.searchParams.set('text', picker.dataset.message + '\n' + details.join(' · '));
        link.href = destination.href;
    }

    function updateNextBatch() {
        const now = Object.fromEntries(clock.formatToParts(new Date()).map(part => [part.type, part.value]));
        const upcoming = ['Sat', 'Sun'].includes(now.weekday) ? undefined : batches.find(item =>
            item.dataset.centre === centre.value && item.dataset.start > (now.hour + ':' + now.minute));
        batches.forEach(item => item.toggleAttribute('data-next', item === upcoming));
        next.textContent = upcoming
            ? (tamil ? 'இன்றைய வழக்கமான அடுத்த வகுப்பு: ' : 'Next scheduled batch today: ') + label(upcoming) + ' IST'
            : (tamil ? 'இன்று வழக்கமான வகுப்புகள் இல்லை.' : 'No more regular batches scheduled today.');
    }

    function updateCentre(value, batchId = '') {
        centre.value = centreFilter.value = value;
        rows.forEach(row => { row.hidden = row.dataset.scheduleCentre !== value; });
        batch.replaceChildren(new Option(picker.dataset.emptyBatch, ''));
        for (const item of batches.filter(item => item.dataset.centre === value)) {
            const restriction = item.querySelector('.pill--quiet').textContent;
            batch.add(new Option(label(item) + ' · ' + restriction, item.dataset.pickBatch));
        }
        batch.value = batchId;
        updateNextBatch();
        updateLink();
    }

    centreFilter.addEventListener('change', () => updateCentre(centreFilter.value));
    centre.addEventListener('change', () => updateCentre(centre.value));
    mode.addEventListener('change', updateLink);
    batch.addEventListener('change', updateLink);
    for (const item of batches) {
        item.addEventListener('click', () => updateCentre(item.dataset.centre, item.dataset.pickBatch));
    }
    document.querySelectorAll('[data-online-batches]').forEach(control => {
        control.addEventListener('click', () => { mode.value = 'online'; updateLink(); });
    });
    updateCentre(centre.value);
    show(schedule.querySelector('[data-enhanced]'));
    show(picker.querySelector('[data-enhanced]'));
}

function setUpFilter(buttons, items, groupOf, status, resultLabel) {
    if (!buttons.length || !items.length) return;
    function apply(button) {
        const group = groupOf(button);
        buttons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
        items.forEach(item => { item.hidden = group !== 'all' && groupOf(item) !== group; });
        if (status) status.textContent = resultLabel(items.filter(item => !item.hidden).length);
    }
    buttons.forEach(button => button.addEventListener('click', () => apply(button)));
    apply(buttons[0]);
}

setUpFilter([...document.querySelectorAll('button.filter[data-group]')],
    [...document.querySelectorAll('.class-item')], element => element.dataset.group,
    document.getElementById('filter-status'),
    count => tamil ? count + ' வகுப்புகள்' : count + (count === 1 ? ' class shown' : ' classes shown'));

const galleryFilters = document.querySelector('[data-gallery-filters]');
if (galleryFilters) {
    setUpFilter([...galleryFilters.querySelectorAll('button')],
        [...document.querySelectorAll('[data-gallery-group]')],
        element => element.dataset.filter || element.dataset.galleryGroup);
    show(galleryFilters);
}

const topics = document.querySelector('[data-journal-topics]');
if (topics) {
    setUpFilter([...topics.querySelectorAll('button')],
        [...document.querySelectorAll('[data-topic]')],
        element => element.dataset.topicFilter || element.dataset.topic);
    show(topics);
}

document.querySelectorAll('[data-rev]').forEach(reviews => {
    const track = reviews.querySelector('.rev-track');
    const prev = reviews.querySelector('[data-rev-prev]');
    const next = reviews.querySelector('[data-rev-next]');
    if (!track || !prev || !next) return;
    function move(direction) {
        track.scrollBy({
            left: direction * track.clientWidth,
            behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth',
        });
    }
    function sync() {
        prev.disabled = track.scrollLeft < 2;
        next.disabled = track.scrollLeft + track.clientWidth >= track.scrollWidth - 2;
    }
    prev.addEventListener('click', () => move(-1));
    next.addEventListener('click', () => move(1));
    track.addEventListener('scroll', sync, { passive: true });
    window.addEventListener('resize', sync, { passive: true });
    const controls = prev.parentElement;
    controls.classList.add('is-ready');
    controls.removeAttribute('hidden');
    reviews.classList.add('is-ready');
    sync();
});

const analytics = document.querySelector('[data-analytics-settings]');
if (analytics) {
    const key = 'happy-yogis-analytics';
    const setting = analytics.querySelector('input');
    const measurementId = 'G-86VPTR7ERW';
    let enabled = false;
    try { enabled = localStorage.getItem(key) === 'allowed'; } catch {}
    window['ga-disable-' + measurementId] = !enabled;

    function loadAnalytics() {
        if (document.getElementById('happy-yogis-analytics-tag')) return;
        window.dataLayer = window.dataLayer || [];
        function gtag() { window.dataLayer.push(arguments); }
        gtag('js', new Date());
        gtag('config', measurementId, {
            allow_google_signals: false,
            allow_ad_personalization_signals: false,
        });
        const script = document.createElement('script');
        script.id = 'happy-yogis-analytics-tag';
        script.async = true;
        script.src = 'https://www.googletagmanager.com/gtag/js?id=' + measurementId;
        document.head.append(script);
    }

    setting.checked = enabled;
    setting.addEventListener('change', () => {
        const allowed = setting.checked;
        try { localStorage.setItem(key, allowed ? 'allowed' : 'declined'); } catch {}
        window['ga-disable-' + measurementId] = !allowed;
        if (allowed) loadAnalytics();
        else {
            for (const cookie of document.cookie.split(';')) {
                const name = cookie.split('=')[0].trim();
                if (!/^_ga(?:_|$)/.test(name)) continue;
                document.cookie = name + '=; Max-Age=0; Path=/';
                document.cookie = name + '=; Max-Age=0; Path=/; Domain=happyyogis.in';
            }
        }
    });
    if (enabled) loadAnalytics();
    show(analytics);
}
