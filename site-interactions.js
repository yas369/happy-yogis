'use strict';

// Strip ChatGPT's referral tag from incoming URLs before analytics can load.
function removeChatGptReferral() {
    const { protocol, pathname, search, hash } = window.location;
    if (!search || (protocol !== 'https:' && protocol !== 'http:')) return;

    const parameters = search.slice(1).split('&');
    const clean = parameters.filter(parameter => {
        const entry = new URLSearchParams(parameter);
        return entry.get('utm_source')?.toLowerCase() !== 'chatgpt.com';
    });
    if (clean.length === parameters.length) return;

    const query = clean.some(Boolean) ? '?' + clean.join('&') : '';
    window.history.replaceState(window.history.state, '', pathname + query + hash);
}

removeChatGptReferral();

const tamil = document.documentElement.lang === 'ta';
const show = (element) => { if (element) element.hidden = false; };
const selectedText = (select) => select.selectedOptions[0].textContent;

const schedule = document.querySelector('[data-trial-schedule]');
const picker = document.querySelector('[data-trial-picker]');

if (schedule && picker) {
    const centreChoices = [...schedule.querySelectorAll('[data-centre-choice]')];
    const rows = [...schedule.querySelectorAll('[data-schedule-centre]')];
    const batches = [...schedule.querySelectorAll('[data-pick-batch]')];
    const next = schedule.querySelector('[data-next-batch]');
    const centre = picker.querySelector('[data-trial-centre]');
    const mode = picker.querySelector('[data-trial-mode]');
    const batch = picker.querySelector('[data-trial-batch]');
    const link = picker.querySelector('[data-trial-link]');
    const summary = picker.querySelector('[data-trial-summary]');
    let about = '';
    const destination = new URL(link.href);
    const clock = new Intl.DateTimeFormat('en-GB', {
        timeZone: 'Asia/Kolkata', weekday: 'short', hour: '2-digit',
        minute: '2-digit', hourCycle: 'h23',
    });

    const label = (element) => element.querySelector('.slot__t').textContent;
    function updateLink() {
        const details = [selectedText(centre), selectedText(mode)];
        if (batch.value) details.push(selectedText(batch) + ' IST');
        if (about) details.unshift(about);
        destination.searchParams.set('text', picker.dataset.message + '\n' + details.join(' · '));
        link.href = destination.href;
        batches.forEach(item => item.toggleAttribute('data-picked',
            item.dataset.centre === centre.value && item.dataset.pickBatch === batch.value));
        if (summary) {
            summary.textContent = picker.dataset.summaryLabel + ': ' + details.join(' · ');
            summary.hidden = false;
        }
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
        centre.value = value;
        centreChoices.forEach(choice => choice.setAttribute('aria-pressed', String(choice.dataset.centreChoice === value)));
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

    centreChoices.forEach(choice => choice.addEventListener('click', () => updateCentre(choice.dataset.centreChoice)));
    centre.addEventListener('change', () => updateCentre(centre.value));
    mode.addEventListener('change', updateLink);
    batch.addEventListener('change', updateLink);
    const dialog = document.querySelector('[data-trial-dialog]');
    const dialogSlot = dialog?.querySelector('[data-trial-dialog-slot]');
    const supportsDialog = dialogSlot && typeof dialog.showModal === 'function';
    const isNormalClick = event => event.button === 0 && !event.altKey && !event.ctrlKey
        && !event.metaKey && !event.shiftKey && !event.defaultPrevented;
    let opener;
    let pickerHome;

    function openTrial(event, control) {
        if (!supportsDialog || !isNormalClick(event) || dialog.open) return;
        // Reuse the same picker: no duplicate state, IDs or WhatsApp handlers.
        pickerHome = document.createComment('trial picker home');
        picker.before(pickerHome);
        dialogSlot.append(picker);
        try {
            dialog.showModal();
        } catch {
            pickerHome.replaceWith(picker); // keep the normal #enquire fallback
            return;
        }
        opener = control;
        event.preventDefault();
        centre.focus({preventScroll: true});
    }

    if (supportsDialog) {
        const still = window.matchMedia('(prefers-reduced-motion: reduce)');
        // Play the exit animation first, then really close. A timer backs up
        // animationend so the dialog can never stay stuck half-closed.
        const closeTrial = () => {
            if (!dialog.open || dialog.classList.contains('is-closing')) return;
            if (still.matches) { dialog.close(); return; }
            dialog.classList.add('is-closing');
            let done = false;
            const finish = () => {
                if (done) return;
                done = true;
                dialog.classList.remove('is-closing');
                if (dialog.open) dialog.close();
            };
            dialog.addEventListener('animationend', event => {
                if (event.target === dialog) finish();
            }, {once: true});
            setTimeout(finish, 320);
        };
        dialog.querySelector('[data-trial-close]').addEventListener('click', closeTrial);
        dialog.addEventListener('cancel', event => { event.preventDefault(); closeTrial(); });
        // A tap on the dimmed area outside the sheet closes it too.
        dialog.addEventListener('click', event => {
            if (event.target !== dialog) return;
            const r = dialog.getBoundingClientRect();
            if (event.clientX < r.left || event.clientX > r.right
                || event.clientY < r.top || event.clientY > r.bottom) closeTrial();
        });
        dialog.addEventListener('close', () => {
            dialog.classList.remove('is-closing');
            pickerHome?.replaceWith(picker);
            opener?.focus({preventScroll: true});
            pickerHome = opener = undefined;
            if (about) { about = ''; updateLink(); }
        });
        document.querySelectorAll('[data-trial-open]').forEach(control => {
            control.setAttribute('aria-haspopup', 'dialog');
            control.addEventListener('click', event => {
                if (!isNormalClick(event)) return;
                about = control.dataset.trialClass || '';
                updateLink();
                openTrial(event, control);
            });
        });
    }

    for (const item of batches) {
        item.addEventListener('click', event => {
            if (!isNormalClick(event)) return;
            updateCentre(item.dataset.centre, item.dataset.pickBatch);
            openTrial(event, item);
        });
    }
    document.querySelectorAll('[data-online-batches]').forEach(control => {
        control.addEventListener('click', event => {
            if (!isNormalClick(event)) return;
            mode.value = 'online';
            updateLink();
            openTrial(event, control);
        });
    });
    updateCentre(centre.value);
    schedule.querySelectorAll('[data-enhanced]').forEach(show);
    picker.querySelectorAll('[data-enhanced]').forEach(show);
}

// Photo strip under the hero: load every photo once it comes near the
// screen (lazy images that are clipped sideways would otherwise scroll in
// blank), and pause the drift while it is out of view.
const photoStrip = document.querySelector('[data-photo-strip]');
if (photoStrip) {
    const loadAll = () => photoStrip.querySelectorAll('img[loading="lazy"]')
        .forEach(img => { img.loading = 'eager'; });
    if ('IntersectionObserver' in window) {
        new IntersectionObserver(entries => {
            for (const entry of entries) {
                if (entry.isIntersecting) loadAll();
                photoStrip.toggleAttribute('data-paused', !entry.isIntersecting);
            }
        }, {rootMargin: '400px 0px'}).observe(photoStrip);
    } else {
        loadAll();
    }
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

const reel = document.querySelector('[data-studio-reel]');
if (reel) {
    const track = reel.querySelector('.studio-reel__track');
    const toggle = reel.querySelector('[data-reel-pause]');
    const reduce = matchMedia('(prefers-reduced-motion: reduce)');
    let paused = reduce.matches;
    let visible = false;
    let hovering = false;
    let frame = 0;
    let lastTime = 0;
    let direction = 1;
    let offset = 0;
    let width = 0;
    let pointer;
    let dragged = false;

    function animate(time) {
        const elapsed = lastTime ? Math.min(40, time - lastTime) : 0;
        lastTime = time;
        offset += direction * elapsed * .025;
        if (offset >= width) {
            offset = width;
            direction = -1;
        } else if (offset <= 0) {
            offset = 0;
            direction = 1;
        }
        track.scrollLeft = offset;
        frame = requestAnimationFrame(animate);
    }

    function sync() {
        const moving = visible && width > 0 && !paused && !hovering
            && !document.hidden && !reel.contains(document.activeElement);
        if (moving && !frame) {
            lastTime = 0;
            offset = track.scrollLeft;
            frame = requestAnimationFrame(animate);
        } else if (!moving && frame) {
            cancelAnimationFrame(frame);
            frame = 0;
        }
    }

    function setPaused(value) {
        paused = value;
        toggle.textContent = paused ? toggle.dataset.pausedLabel : toggle.dataset.runningLabel;
        sync();
    }

    function resize() {
        width = Math.max(0, track.scrollWidth - track.clientWidth);
        sync();
    }

    toggle.hidden = false;
    toggle.addEventListener('click', () => setPaused(!paused));
    // Progressive enhancement retains the native scrollbar without scripting.
    track.setAttribute('data-moving', '');
    new ResizeObserver(resize).observe(track);
    new IntersectionObserver(([entry]) => {
        visible = entry.isIntersecting;
        sync();
    }, {threshold:.35}).observe(track);
    reduce.addEventListener('change', () => setPaused(reduce.matches));
    setPaused(paused);
    document.addEventListener('visibilitychange', sync);
    reel.addEventListener('focusin', sync);
    reel.addEventListener('focusout', () => requestAnimationFrame(sync));
    track.addEventListener('pointerenter', event => {
        if (event.pointerType !== 'mouse') return;
        hovering = true;
        sync();
    });
    track.addEventListener('pointerleave', () => {
        hovering = false;
        if (pointer && !dragged) pointer = undefined;
        sync();
    });
    track.addEventListener('pointerdown', event => {
        dragged = false;
        if (event.pointerType !== 'mouse') {
            setPaused(true);
        } else if (event.button === 0) {
            pointer = {id:event.pointerId, x:event.clientX, start:track.scrollLeft};
        }
    });
    track.addEventListener('pointermove', event => {
        if (pointer?.id !== event.pointerId) return;
        const delta = event.clientX - pointer.x;
        if (!dragged && Math.abs(delta) < 7) return;
        if (!dragged) {
            dragged = true;
            setPaused(true);
            track.setPointerCapture(event.pointerId);
            track.setAttribute('data-dragging', '');
        }
        track.scrollLeft = pointer.start - delta;
    });
    function endDrag() {
        pointer = undefined;
        track.removeAttribute('data-dragging');
    }
    track.addEventListener('pointerup', endDrag);
    track.addEventListener('pointercancel', endDrag);
    track.addEventListener('dragstart', event => event.preventDefault());
    track.addEventListener('click', event => {
        if (dragged && event.detail) {
            event.preventDefault();
            event.stopPropagation();
            dragged = false;
        } else if (event.target.closest('.gallery-item')) {
            setPaused(true);
        }
    }, true);

    track.addEventListener('keydown', event => {
        if (event.target !== track) return;
        if (event.key === ' ') {
            event.preventDefault();
            setPaused(!paused);
            return;
        }
        const step = Math.round(track.clientWidth * .65);
        const destinations = {ArrowLeft: track.scrollLeft - step, ArrowRight: track.scrollLeft + step,
            Home: 0, End: width};
        if (!Object.hasOwn(destinations, event.key)) return;
        event.preventDefault();
        setPaused(true);
        track.scrollTo({left: destinations[event.key], behavior: reduce.matches ? 'instant' : 'smooth'});
    });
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
    const clarityId = 'zrqjb0ugjj';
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
        loadClarity();
    }

    // Microsoft Clarity shares the same opt-in as Google Analytics.
    function loadClarity() {
        if (document.getElementById('happy-yogis-clarity-tag')) return;
        window.clarity = window.clarity || function () { (window.clarity.q = window.clarity.q || []).push(arguments); };
        const script = document.createElement('script');
        script.id = 'happy-yogis-clarity-tag';
        script.async = true;
        script.src = 'https://www.clarity.ms/tag/' + clarityId;
        document.head.append(script);
    }

    function apply(allowed) {
        try { localStorage.setItem(key, allowed ? 'allowed' : 'declined'); } catch {}
        window['ga-disable-' + measurementId] = !allowed;
        setting.checked = allowed;
        if (allowed) loadAnalytics();
        else {
            if (typeof window.clarity === 'function') window.clarity('consent', false);
            for (const cookie of document.cookie.split(';')) {
                const name = cookie.split('=')[0].trim();
                if (!/^(?:_ga(?:_|$)|_clck$|_clsk$)/.test(name)) continue;
                document.cookie = name + '=; Max-Age=0; Path=/';
                document.cookie = name + '=; Max-Age=0; Path=/; Domain=happyyogis.in';
            }
        }
    }

    // First-visit prompt: slides up from the bottom until a choice is stored.
    // Skipped when storage is unavailable, since the choice could not stick
    // and the prompt would return on every page.
    const banner = document.querySelector('[data-consent-banner]');
    let undecided = false;
    try { undecided = localStorage.getItem(key) === null; } catch {}
    let watchHeight = null;
    function closeBanner() {
        if (!banner || banner.hidden) return;
        banner.classList.remove('is-open');
        document.body.classList.remove('consent-open');
        if (watchHeight) watchHeight.disconnect();
        setTimeout(() => { banner.hidden = true; }, 400);
    }
    if (banner && undecided) {
        banner.hidden = false;
        const measure = () => document.body.style.setProperty('--consent-h', banner.offsetHeight + 'px');
        measure();
        if ('ResizeObserver' in window) {
            watchHeight = new ResizeObserver(measure);
            watchHeight.observe(banner);
        }
        // Two frames, so the closed position paints before the slide starts.
        requestAnimationFrame(() => requestAnimationFrame(() => {
            banner.classList.add('is-open');
            document.body.classList.add('consent-open');
        }));
        for (const button of banner.querySelectorAll('[data-consent]')) {
            button.addEventListener('click', () => {
                apply(button.dataset.consent === 'allowed');
                closeBanner();
            });
        }
    }

    setting.checked = enabled;
    setting.addEventListener('change', () => {
        apply(setting.checked);
        closeBanner();
    });
    if (enabled) loadAnalytics();
    show(analytics);
}

// Monthly plans (src/plans.py): tap a plan, then the options under it, and
// the WhatsApp button carries a message built from those choices. Without
// this script the plan cards are plain content and the button opens a
// general plans message.
const plans = document.querySelector('[data-plans]');
// The Happy sale banner shows only until its end date (plans.py SALE_ENDS).
document.querySelectorAll('[data-pl-sale]').forEach(sale => {
    const ends = Date.parse(sale.dataset.ends);
    if (Date.now() < ends) sale.hidden = false; else sale.remove();
});
if (plans) {
    const w = (key) => plans.dataset['w' + key[0].toUpperCase() + key.slice(1)];
    const cards = [...plans.querySelectorAll('[data-pl-plan]')];
    const flows = [...plans.querySelectorAll('[data-pl-flow]')];
    const nameStep = plans.querySelector('[data-pl-namestep]');
    const nameInput = plans.querySelector('[data-pl-name]');
    const preview = plans.querySelector('[data-pl-preview]');
    const status = plans.querySelector('[data-pl-status]');
    const link = plans.querySelector('[data-pl-link]');
    const batchChips = [...plans.querySelectorAll('[data-pl-batch]')];
    const state = {plan: null, centre: '', batch: '', count: '', time: ''};
    const label = (el) => el ? el.querySelector('span').textContent.trim() : '';
    const pressed = (group) => plans.querySelector(`[data-pl-${group}][aria-pressed="true"]`);

    function press(group, button) {
        plans.querySelectorAll(`[data-pl-${group}]`).forEach(b => {
            b.setAttribute('aria-pressed', String(b === button));
        });
    }

    function filterBatches() {
        const centre = state.centre;
        batchChips.forEach(chip => {
            const at = chip.dataset.centre;
            chip.hidden = Boolean(centre) && centre !== 'online' && at !== 'all' && at !== centre;
        });
        const current = pressed('batch');
        if (current && current.hidden) { press('batch', null); state.batch = ''; }
    }

    function message() {
        const plan = state.plan;
        if (!plan) return '';
        const lines = [w('hello')];
        const name = nameInput.value.trim();
        if (plan.dataset.kind === 'one') {
            lines.push(w('one'));
            if (state.count) {
                const chip = pressed('count');
                const price = chip.dataset.price ? ` (${chip.dataset.price} ${w('month')})` : '';
                lines.push(`${w('count')}: ${label(chip)}${price}`);
            }
            if (state.time) lines.push(`${w('time')}: ${label(pressed('time'))}`);
        } else {
            lines.push(w('group'));
            lines.push(`${w('plan')}: ${plan.dataset.label} (${plan.dataset.price} ${w('month')})`);
            if (state.centre) lines.push(`${w('centre')}: ${label(pressed('centre'))}`);
            if (state.batch) {
                const chip = pressed('batch');
                const where = state.centre === 'online' && chip.dataset.centre !== 'all'
                    ? ` (${label(plans.querySelector(`[data-pl-centre="${chip.dataset.centre}"]`))})` : '';
                lines.push(`${w('batch')}: ${label(chip)}${where}`);
            }
        }
        if (name) lines.push(`${w('name')}: ${name}`);
        return lines.join('\n');
    }

    function update() {
        const text = message();
        if (text) {
            link.href = `${plans.dataset.wa}?text=${encodeURIComponent(text)}`;
            if (preview.textContent !== text) {
                preview.textContent = text;
                preview.classList.remove('is-new');
                void preview.offsetWidth;
                preview.classList.add('is-new');
            }
            status.textContent = w('ready');
        } else {
            link.href = `${plans.dataset.wa}?text=${encodeURIComponent(w('fallback'))}`;
            preview.textContent = '';
            status.textContent = w('pick');
        }
    }

    cards.forEach(card => card.addEventListener('click', () => {
        const changed = state.plan !== card;
        state.plan = card;
        press('plan', card);
        const kind = card.dataset.kind;
        flows.forEach(flow => { flow.hidden = flow.dataset.plFlow !== kind; });
        nameStep.hidden = false;
        update();
        if (changed && window.matchMedia('(max-width: 767px)').matches) {
            const target = plans.querySelector(`[data-pl-flow="${kind}"]`);
            const smooth = !window.matchMedia('(prefers-reduced-motion: reduce)').matches;
            target.scrollIntoView({behavior: smooth ? 'smooth' : 'auto', block: 'nearest'});
        }
    }));

    for (const group of ['centre', 'batch', 'count', 'time']) {
        plans.querySelectorAll(`[data-pl-${group}]`).forEach(button => button.addEventListener('click', () => {
            const again = button.getAttribute('aria-pressed') === 'true';
            press(group, again ? null : button);
            state[group] = again ? '' : button.dataset['pl' + group[0].toUpperCase() + group.slice(1)];
            if (group === 'centre') filterBatches();
            update();
        }));
    }
    nameInput.addEventListener('input', update);

    plans.querySelectorAll('[data-enhanced]').forEach(show);
    update();
}
