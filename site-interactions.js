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
    // Guarded so an older phone without ResizeObserver still runs the rest
    // of this file (the analytics choice and the chat live further down).
    if ('ResizeObserver' in window) new ResizeObserver(resize).observe(track);
    else window.addEventListener('resize', resize, { passive: true });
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
        // Tell Clarity the visitor said yes. Without this signal Clarity
        // runs cookieless for visitors in Europe, the UK and Switzerland
        // (enforced since Oct 2025): every page view becomes its own
        // session and recordings break apart. Ads storage stays denied.
        clarityConsent(true);
        const script = document.createElement('script');
        script.id = 'happy-yogis-clarity-tag';
        script.async = true;
        script.src = 'https://www.clarity.ms/tag/' + clarityId;
        document.head.append(script);
    }

    function clarityConsent(allowed) {
        if (typeof window.clarity !== 'function') return;
        window.clarity('consentv2', {
            ad_Storage: 'denied',
            analytics_Storage: allowed ? 'granted' : 'denied',
        });
    }

    function apply(allowed) {
        try { localStorage.setItem(key, allowed ? 'allowed' : 'declined'); } catch {}
        window['ga-disable-' + measurementId] = !allowed;
        setting.checked = allowed;
        if (allowed) {
            const hadClarity = !!document.getElementById('happy-yogis-clarity-tag');
            loadAnalytics();
            // Turned back on later in the same visit: the tag is already here.
            if (hadClarity) clarityConsent(true);
        } else {
            clarityConsent(false);
            // Older call kept too: it erases Clarity's cookies at once.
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

// Chat helper (src/chat.py): the floating button opens a small tap-to-pick
// chat that helps a visitor find a plan, then either writes the WhatsApp
// message for them or takes a phone number or email for the centre to call
// back. Numbers and emails go to the centre's Google Sheet through its Apps
// Script web app. Without this script the button is a plain WhatsApp link.
const chat = document.querySelector('[data-chat]');
const chatOpener = chat && chat.querySelector('[data-chat-open]');
if (chat && chatOpener) {
    const w = JSON.parse(chat.dataset.words);
    const endpoint = chat.dataset.endpoint;
    const waBase = chatOpener.href.split('?')[0];
    const waLink = (text) => `${waBase}?text=${encodeURIComponent(text)}`;
    let panel, log, choices, state = {};
    // Every step the visitor reaches is remembered, so Back can return to the
    // one before: the chat is cut back to where that step began and redrawn.
    let steps = [];
    const go = (fn) => {
        steps.push({fn, at: log.children.length, state: {...state}});
        fn();
    };
    const back = () => {
        steps.pop();
        const prev = steps[steps.length - 1];
        if (!prev) return restart();
        while (log.children.length > prev.at) log.lastChild.remove();
        state = {...prev.state};
        prev.fn();
    };
    const restart = () => {
        steps = [];
        state = {};
        log.replaceChildren();
        go(start);
    };
    const backButton = () => {
        const b = el('button', 'ch__chip ch__chip--back', w.back);
        b.type = 'button';
        b.addEventListener('click', back);
        return b;
    };

    // Limits, so the form can't be used to flood the centre's sheet and inbox:
    // one send a minute, three a day from one browser. The sheet's script
    // keeps its own limits too, since anything in the browser can be skipped.
    const SENT_KEY = 'hy-chat-sent';
    const sentTimes = () => {
        try {
            const day = Date.now() - 864e5;
            return (JSON.parse(localStorage.getItem(SENT_KEY)) || []).filter((n) => n > day);
        } catch (e) { return []; }
    };
    const noteSent = () => {
        try { localStorage.setItem(SENT_KEY, JSON.stringify([...sentTimes(), Date.now()])); } catch (e) { /* private mode */ }
    };
    const limited = () => {
        const times = sentTimes();
        return times.length >= 3 || (times.length && Date.now() - times[times.length - 1] < 6e4);
    };

    const el = (tag, cls, text) => {
        const node = document.createElement(tag);
        if (cls) node.className = cls;
        if (text) node.textContent = text;
        return node;
    };
    // The site fonts have no rupee sign, so it gets a system font (.ch-rs).
    const withRupee = (node, text) => {
        text.split('₹').forEach((part, i) => {
            if (i) node.append(el('span', 'ch-rs', '₹'));
            node.append(part);
        });
        return node;
    };

    function say(text, who) {
        log.append(withRupee(el('p', `ch__msg ch__msg--${who || 'bot'}`), text));
        log.scrollTop = log.scrollHeight;
    }

    // Each option is [label, action]; an action that is a string is a link.
    function ask(options) {
        choices.replaceChildren();
        options.forEach(([label, action]) => {
            let chip;
            if (typeof action === 'string') {
                chip = el('a', 'ch__chip ch__chip--wa', label);
                chip.href = action;
                chip.target = '_blank';
                chip.rel = 'noopener';
            } else {
                chip = el('button', 'ch__chip', label);
                chip.type = 'button';
                chip.addEventListener('click', () => {
                    say(label, 'me');
                    choices.replaceChildren();
                    if (action === restart) return restart();
                    go(action);
                });
            }
            choices.append(chip);
        });
        if (steps.length > 1) choices.append(backButton());
        const first = choices.querySelector('button, a');
        if (first && panel && !panel.hidden) first.focus({preventScroll: true});
    }

    function message() {
        if (state.kind === 'abroad') {
            const price = state.monthly ? `${state.price} ${w.wMonth}` : state.price;
            return [w.waAbroad, `${w.wPlan}: ${state.plan} (${price})`, `${w.wCountry}: `].join('\n');
        }
        if (state.kind === 'group') {
            return [w.waGroup, `${w.wCentre}: ${state.centre}`,
                `${w.wPlan}: ${state.plan} (${state.price} ${w.wMonth})`].join('\n');
        }
        return [w.waSolo, `${w.wClasses}: ${state.plan} (${state.price} ${w.wMonth})`].join('\n');
    }

    function planText() {
        if (state.kind === 'group') return `${w.pGroup}, ${state.plan}, ${state.price}`;
        if (state.kind === 'solo') return `${w.pSolo}, ${state.plan}, ${state.price}`;
        if (state.kind === 'abroad') return `${w.pAbroad}, ${state.plan}, ${state.price}`;
        return w.pUnsure;
    }

    function start() {
        say(w.hello);
        ask([[w.oGroup, group], [w.oSolo, solo], [w.oAbroad, abroad], [w.oUnsure, unsure],
            [w.oAsk, waLink(w.waAsk)]]);
    }

    function group() {
        state.kind = 'group';
        say(w.where);
        ask([[w.cSsm, () => centre(w.cSsm, false)], [w.cPark, () => centre(w.cPark, false)],
            [w.cOnline, () => centre(w.cOnline, true)]]);
    }

    function centre(label, online) {
        state.centre = label;
        state.online = online;
        say(w.count);
        ask([[w.n1, () => count(1)], [w.n2, () => count(2)], [w.n3, () => count(3)]]);
    }

    function count(n) {
        state.plan = w['g' + n];
        state.price = w['price' + n];
        say(w['r' + n]);
        if (state.online) say(w.onlineNote);
        say(w.india);
        next();
    }

    function solo() {
        state.kind = 'solo';
        say(w.days);
        ask([[w.d3, () => days(3)], [w.d5, () => days(5)]]);
    }

    function days(n) {
        state.plan = w['d' + n];
        state.price = w['priceD' + n];
        say(w['rd' + n]);
        say(w.india);
        next();
    }

    // Students who live outside India: one-on-one only, priced in US dollars.
    function abroad() {
        state.kind = 'abroad';
        say(w.abIntro);
        ask([[w.abT, () => abroadPlan('T', false)], [w.ab3, () => abroadPlan('3', true)],
            [w.ab5, () => abroadPlan('5', true)]]);
    }

    function abroadPlan(key, monthly) {
        state.plan = w['pab' + key];
        state.price = w['priceAb' + key];
        state.monthly = monthly;
        say(w['rab' + key]);
        next();
    }

    function next() {
        say(w.next);
        ask([[w.aWa, waLink(message())], [w.aCall, () => form(w.callIntro)], [w.aRestart, restart]]);
    }

    function unsure() {
        state.kind = 'unsure';
        form(w.unsure);
    }

    function field(name, label, type, auto, max) {
        const wrap = el('label', 'ch__field');
        wrap.append(el('span', '', label));
        const input = el('input');
        input.name = name;
        input.type = type;
        input.autocomplete = auto;
        input.maxLength = max;
        wrap.append(input);
        return [wrap, input];
    }

    function waChip() {
        const wa = el('a', 'ch__chip ch__chip--wa', w.aWa);
        wa.href = state.kind && state.kind !== 'unsure' ? waLink(message()) : waLink(w.waAsk);
        wa.target = '_blank';
        wa.rel = 'noopener';
        return wa;
    }

    function form(intro) {
        if (limited()) {
            say(w.limit);
            choices.replaceChildren(waChip(), backButton());
            return;
        }
        say(intro);
        const f = el('form', 'ch__form');
        f.noValidate = true;
        const away = state.kind === 'abroad';
        // One box takes a phone number or an email, whichever the visitor has.
        const [contactWrap, contact] = field('contact', away ? w.fContactAbroad : w.fContact, 'text', 'on', 80);
        const [nameWrap, name] = field('name', w.fName, 'text', 'name', 60);
        // Students abroad also give their country, so the centre knows the time zone.
        const [countryWrap, country] = away ? field('country', w.fCountry, 'text', 'country-name', 40) : [null, null];
        // A box people never see; bots fill it in and the sheet ignores them.
        const trap = el('input');
        trap.name = 'website';
        trap.tabIndex = -1;
        trap.autocomplete = 'off';
        const trapWrap = el('div', 'ch__trap');
        trapWrap.setAttribute('aria-hidden', 'true');
        trapWrap.append(trap);
        const err = el('p', 'ch__err');
        err.setAttribute('role', 'alert');
        const send = el('button', 'ch__send', w.fSend);
        send.type = 'submit';
        const fine = el('p', 'ch__fine', w.fPrivacy + ' ');
        const policy = el('a', '', w.privacyLink);
        policy.href = w.privacyHref;
        fine.append(policy);
        const row = el('div', 'ch__row');
        row.append(send, backButton());
        f.append(contactWrap, ...(away ? [countryWrap] : []), nameWrap, trapWrap, err, row, fine);
        choices.replaceChildren(f);
        contact.focus({preventScroll: true});
        const shownAt = Date.now();

        f.addEventListener('submit', (event) => {
            event.preventDefault();
            err.textContent = '';
            const v = contact.value.trim();
            const c = country ? country.value.trim() : '';
            const isEmail = v.includes('@');
            const digits = v.replace(/\D/g, '');
            if (!v) { err.textContent = w.eNone; contact.focus(); return; }
            if (isEmail && !/^[^\s@]{1,64}@[^\s@]+\.[^\s@]{2,}$/.test(v)) { err.textContent = w.eEmail; contact.focus(); return; }
            if (!isEmail && (!/^[\d\s+().-]+$/.test(v) || digits.length < (away ? 8 : 10) || digits.length > 15)) {
                err.textContent = w.ePhone; contact.focus(); return;
            }
            if (away && !c) { err.textContent = w.eCountry; country.focus(); return; }
            const finish = () => {
                noteSent();
                choices.replaceChildren();
                say(w.done);
                steps = [];
                ask([[w.aRestart, restart]]);
            };
            // Filled in faster than a person can type, or the hidden box is
            // filled: thank them and send nothing.
            if (trap.value || Date.now() - shownAt < 1500) return finish();
            if (limited()) { err.textContent = w.limit; return; }
            send.disabled = true;
            send.textContent = w.sending;
            const body = new URLSearchParams({
                name: name.value.trim(), phone: isEmail ? '' : v, email: isEmail ? v : '', plan: planText(),
                centre: state.centre || '', lang: document.documentElement.lang || '',
                note: (c ? `Country: ${c}. ` : '') + 'Page: ' + location.pathname, website: '',
            });
            // Apps Script answers from another domain without CORS headers,
            // so the reply is opaque; a network failure is all we can see.
            fetch(endpoint, {method: 'POST', mode: 'no-cors', body})
                .then(finish)
                .catch(() => {
                    send.disabled = false;
                    send.textContent = w.fSend;
                    err.textContent = w.fail;
                    if (!f.querySelector('.ch__chip--wa')) f.append(waChip());
                });
        });
    }

    function build() {
        panel = el('section', 'ch');
        panel.id = 'chat-panel';
        panel.hidden = true;
        panel.setAttribute('role', 'dialog');
        panel.setAttribute('aria-label', `${w.title}: ${w.sub}`);
        const head = el('div', 'ch__head');
        const titles = el('div');
        titles.append(el('p', 'ch__title', w.title), el('p', 'ch__sub', w.sub));
        const close = el('button', 'ch__close', '×');
        close.type = 'button';
        close.setAttribute('aria-label', w.close);
        close.addEventListener('click', hide);
        head.append(titles, close);
        log = el('div', 'ch__log');
        log.setAttribute('role', 'log');
        log.setAttribute('aria-live', 'polite');
        choices = el('div', 'ch__choices');
        panel.append(head, log, choices);
        panel.addEventListener('keydown', (event) => { if (event.key === 'Escape') hide(); });
        chat.append(panel);
        restart();
    }

    function show() {
        panel.hidden = false;
        chat.classList.add('is-open');
        chatOpener.setAttribute('aria-expanded', 'true');
        const first = choices.querySelector('button, a, input');
        if (first) first.focus({preventScroll: true});
    }

    function hide() {
        panel.hidden = true;
        chat.classList.remove('is-open');
        chatOpener.setAttribute('aria-expanded', 'false');
        chatOpener.focus();
    }

    // The panel's styles load the first time it opens, so pages that never
    // open it carry no extra weight.
    function withStyles(done) {
        if (document.querySelector('link[data-chat-css]')) return done();
        const link = document.createElement('link');
        link.rel = 'stylesheet';
        link.href = '/chat-helper.css';
        link.dataset.chatCss = '';
        link.onload = link.onerror = () => done();
        document.head.append(link);
    }

    chatOpener.setAttribute('role', 'button');
    chatOpener.setAttribute('aria-controls', 'chat-panel');
    chatOpener.setAttribute('aria-expanded', 'false');
    chatOpener.addEventListener('keydown', (event) => {
        if (event.key === ' ') { event.preventDefault(); chatOpener.click(); }
    });
    chatOpener.addEventListener('click', (event) => {
        event.preventDefault();
        if (panel && !panel.hidden) return hide();
        if (panel) return show();
        withStyles(() => { build(); show(); });
    });
}
