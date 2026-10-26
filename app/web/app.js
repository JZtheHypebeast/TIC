const $ = (selector, root = document) => root.querySelector(selector);
const content = $('#content');
const titles = { dashboard: 'Dashboard', collections: 'Collections', reports: 'Reports', results: 'Results', ip: 'IP Reputation', configuration: 'Configuration', system: 'System' };
const subtitles = {
  dashboard: 'Live collections, recent runs and activity at a glance.',
  collections: 'Start pipelines and follow their progress in real time.',
  reports: 'Generate category reports and executive summaries.',
  results: 'Browse every collection run by day, or by folder.',
  ip: 'Check public IP addresses against reputation providers.',
  configuration: 'Source profile and application settings.',
  system: 'Verify the local runtime connections.',
};
const ICON_PATHS = {
  chevron: '<path d="m9 18 6-6-6-6"/>',
  play: '<path d="M7 4.8v14.4a1 1 0 0 0 1.5.86l11.4-7.2a1 1 0 0 0 0-1.72L8.5 3.94A1 1 0 0 0 7 4.8Z"/>',
  layers: '<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
  shield: '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/>',
  file: '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M16 13H8"/><path d="M16 17H8"/>',
  globe: '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
  calendar: '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4"/><path d="M8 2v4"/><path d="M3 10h18"/>',
  page: '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M3 9h18"/><path d="M9 21V9"/>',
  activity: '<path d="M22 12h-2.48a2 2 0 0 0-1.93 1.46l-2.35 8.36a.25.25 0 0 1-.48 0L9.24 2.18a.25.25 0 0 0-.48 0l-2.35 8.36A2 2 0 0 1 4.49 12H2"/>',
  network: '<rect x="16" y="16" width="6" height="6" rx="1"/><rect x="2" y="16" width="6" height="6" rx="1"/><rect x="9" y="2" width="6" height="6" rx="1"/><path d="M5 16v-3a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v3"/><path d="M12 12V8"/>',
};
function icon(name) { return `<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">${ICON_PATHS[name] || ''}</svg>`; }
let jobTimer = null;
let currentView = 'dashboard';
let toastTimer = null;
let resultsBaseDir = 'results';

async function api(path, body) {
  let response;
  try {
    response = await fetch(path, body === undefined ? {} : { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
  } catch {
    pollInstance(); // update the sidebar indicator now instead of at the next poll
    throw new Error('The TIC server is not responding');
  }
  const type = response.headers.get('content-type') || '';
  const data = type.includes('application/json') ? await response.json() : {};
  if (!response.ok) throw new Error(data.error || data.message || `Request failed (${response.status})`);
  return data;
}

function toast(message, kind = '', ms = 3500) {
  const element = $('#toast');
  element.textContent = message;
  element.dataset.kind = kind;
  element.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => element.classList.remove('show'), ms);
}

function esc(value) {
  return String(value ?? '').replace(/[&<>"']/g, char => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[char]);
}

function show(view, options) {
  if (!titles[view]) view = 'dashboard';
  currentView = view;
  clearInterval(jobTimer);
  jobTimer = null;
  cancelAnimationFrame(jobFrame);
  jobFrame = null;
  document.querySelectorAll('.nav').forEach(button => {
    button.classList.toggle('active', button.dataset.view === view);
    if (button.dataset.view === view) button.setAttribute('aria-current', 'page'); else button.removeAttribute('aria-current');
  });
  $('#title').textContent = titles[view];
  $('#subtitle').textContent = subtitles[view];
  if (location.hash !== `#${view}`) history.replaceState(null, '', `#${view}`);
  window.scrollTo({ top: 0 });
  const renderers = { dashboard, collections, reports, results, ip, configuration, system };
  return renderers[view](options);
}

document.addEventListener('click', event => {
  const navigation = event.target.closest('[data-nav]');
  if (navigation) { show(navigation.dataset.nav); return; }
  const runLink = event.target.closest('[data-open-run]');
  if (runLink) {
    const [day, path] = runLink.dataset.openRun.split('|');
    show('results', { day, path });
    return;
  }
  const fileButton = event.target.closest('[data-open-file]');
  if (fileButton) openFile(fileButton.dataset.openFile);
  const openUrl = event.target.closest('[data-open-url]');
  if (openUrl) window.open(openUrl.dataset.openUrl, '_blank', 'noopener');
  const anchor = event.target.closest('[data-md-anchor]');
  if (anchor) {
    event.preventDefault();
    document.getElementById(anchor.dataset.mdAnchor)?.scrollIntoView({ behavior: reducedMotion() ? 'auto' : 'smooth', block: 'start' });
  }
});

function reducedMotion() { return window.matchMedia('(prefers-reduced-motion: reduce)').matches; }
function jsonInto(target, value) {
  target.innerHTML = '<div class="json-view"></div>';
  TICRender.mountJson($('.json-view', target), value);
}

document.querySelectorAll('.nav').forEach(button => button.addEventListener('click', () => show(button.dataset.view)));

function applyTheme(theme) {
  document.documentElement.dataset.theme = theme;
  $('#themeToggle').setAttribute('aria-label', theme === 'dark' ? 'Switch to light theme' : 'Switch to dark theme');
  $('meta[name="theme-color"]').content = theme === 'dark' ? '#1b1e23' : '#f6dcc0';
}
$('#themeToggle').addEventListener('click', () => {
  const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
  applyTheme(next);
  try { localStorage.setItem('tic-theme', next); } catch { /* storage unavailable; theme lasts for this page only */ }
});
applyTheme(document.documentElement.dataset.theme === 'dark' ? 'dark' : 'light');

function initials(text) {
  const words = String(text || '').replace(/[_-]+/g, ' ').trim().split(/\s+/).filter(Boolean);
  return (words.length > 1 ? words[0][0] + words[1][0] : (words[0] || 'TI').slice(0, 2)).toUpperCase();
}
function setProfile(name) {
  $('#profile').textContent = name || 'Unknown';
  $('#profileAvatar').textContent = initials(name);
}
function setText(element, value) { if (element && element.textContent !== value) element.textContent = value; }

let runsCache = null;
async function loadRuns(force = false) {
  if (!runsCache || force) runsCache = (await api('/api/results/runs')).runs || [];
  return runsCache;
}
function refreshSidebar() { loadRuns(true).then(renderRecentRuns).catch(() => {}); }
function renderRecentRuns(runs) {
  const groups = new Map();
  runs.slice(0, 6).forEach(run => { if (!groups.has(run.date)) groups.set(run.date, []); groups.get(run.date).push(run); });
  $('#recentRuns').innerHTML = groups.size ? [...groups].map(([date, list]) => {
    const day = keyDate(date).toLocaleDateString([], { weekday: 'short', day: 'numeric' });
    const label = ['Today', 'Yesterday'].includes(dayLabel(date)) ? `${dayLabel(date)} · ${day}` : keyDate(date).toLocaleDateString([], { weekday: 'short', day: 'numeric', month: 'short' });
    return `<div><p class="agenda-day">${esc(label)}</p>${list.map(run => {
      const total = run.files.reduce((sum, file) => sum + (file.size || 0), 0);
      return `<button type="button" class="agenda-item" data-cat="${esc(run.category)}" data-open-run="${esc(run.date)}|${esc(run.path)}"><time>${runTime(run).slice(0, 5)}</time><span class="agenda-bar"></span><span><strong>${esc(categoryName(run.category))}</strong><small>${run.files.length ? `${plural(run.files.length, 'file')} · ${fileSize(total)}` : 'No output files'}</small></span></button>`;
    }).join('')}</div>`;
  }).join('') : '<p class="muted">No runs yet</p>';
  fitRecentRuns();
}
// Short windows have room for fewer runs: drop the ones that would be cut off instead of clipping one in half.
function fitRecentRuns() {
  const list = $('#recentRuns');
  const groups = [...list.querySelectorAll(':scope > div')];
  const items = [...list.querySelectorAll('.agenda-item')];
  [...groups, ...items].forEach(element => { element.hidden = false; });
  const bottom = list.parentElement.getBoundingClientRect().bottom;
  let full = false;
  items.forEach(item => { full = full || item.getBoundingClientRect().bottom > bottom + 0.5; item.hidden = full; });
  groups.forEach(group => { group.hidden = !group.querySelector('.agenda-item:not([hidden])'); });
}
addEventListener('resize', fitRecentRuns);

let lastActiveJobs = 0;
function updateJobIndicators(jobs) {
  const active = jobs.filter(job => ['queued', 'running'].includes(jobStatus(job))).length;
  const badge = $('#jobBadge');
  badge.hidden = !active;
  badge.textContent = String(active);
  if (lastActiveJobs && !active) {
    // A job just finished: new runs exist on disk.
    if (currentView === 'dashboard' && $('#statRuns')) loadDashboardData().catch(() => {});
    else refreshSidebar();
  }
  lastActiveJobs = active;
  notifications.jobs = jobs;
  announceFinishedJobs(jobs);
  renderBell();
}
function pollJobIndicators() {
  if (jobTimer || document.visibilityState !== 'visible') return;
  api('/api/jobs').then(data => updateJobIndicators(data.jobs || [])).catch(() => {});
}
(function scheduleJobPoll() {
  // Poll faster while something is running so the finish notification arrives promptly.
  setTimeout(() => { pollJobIndicators(); scheduleJobPoll(); }, lastActiveJobs ? 3000 : 10000);
})();

// Sidebar instance indicator: whether the TIC server answers, its address, and other devices using it.
const instance = { state: 'checking', devices: null, timer: null, polling: false };
async function pollInstance() {
  if (instance.polling) return;
  instance.polling = true;
  clearTimeout(instance.timer);
  let response = null, data = null;
  try {
    response = await fetch('/api/status', { cache: 'no-store', signal: AbortSignal.timeout(5000) });
    if (response.ok) data = await response.json();
  } catch { /* unreachable or too slow: offline */ }
  const state = response ? 'online' : 'offline';
  if (instance.state === 'online' && state === 'offline') toast('Lost connection to the TIC server', 'bad', 6000);
  if (instance.state === 'offline' && state === 'online') { toast('Reconnected to the TIC server', 'good'); refreshSidebar(); }
  instance.state = state;
  renderInstance(data);
  instance.polling = false;
  // Retry quickly while offline so the indicator recovers soon after TIC restarts.
  instance.timer = setTimeout(pollInstance, state === 'online' ? 10000 : 3000);
}
function renderInstance(data) {
  const box = $('#instance');
  const online = instance.state === 'online';
  const address = data?.address || location.host;
  box.dataset.state = instance.state;
  $('#instanceLabel').textContent = online ? 'Local instance' : instance.state === 'offline' ? 'Server offline' : 'Connecting…';
  $('#instanceAddress').textContent = address;
  const devices = data?.network_devices || [];
  const row = $('#instanceDevices');
  row.hidden = !online || !data;
  row.toggleAttribute('data-active', devices.length > 0);
  if (!data) {
    box.title = online ? `TIC server at ${address}` : `The TIC server at ${address} is not responding. Retrying…`;
    return;
  }
  const summary = !data.network_access ? 'Network access off' : devices.length ? plural(devices.length, 'network device') : 'No network devices';
  row.title = data.network_access ? 'Other devices on your network that have TIC open' : 'Only this computer can open TIC. Devices on your network appear here once network access is enabled.';
  row.innerHTML = `${icon('network')}<span>${esc(summary)}${devices.length ? `<ul>${devices.slice(0, 3).map(device => `<li>${esc(device.address)}</li>`).join('')}${devices.length > 3 ? `<li>+${devices.length - 3} more</li>` : ''}</ul>` : ''}</span>`;
  box.title = `TIC server at ${address} · ${summary.toLowerCase()}`;
  // Announce devices that joined since the last poll; the ones already there on page load are just listed.
  const addresses = new Set(devices.map(device => device.address));
  if (instance.devices) addresses.forEach(device => { if (!instance.devices.has(device)) toast(`A device on your network connected: ${device}`); });
  instance.devices = addresses;
}
pollInstance();
document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible') pollInstance(); });

// Notifications: finished and failed jobs the user has not seen yet. Job timestamps all come from the
// server in one ISO format, so they compare correctly as strings.
const FINISHED = ['completed', 'failed', 'cancelled'];
const notifications = { jobs: [], statuses: new Map(), primed: false, seen: '', panelSeen: '' };
try { notifications.seen = localStorage.getItem('tic-notifications-seen') || ''; } catch { /* storage unavailable */ }

function isUnread(job, seen = notifications.seen) { return FINISHED.includes(jobStatus(job)) && Boolean(job.finished_at) && job.finished_at > seen; }
function markNotificationsRead() {
  const latest = notifications.jobs.map(job => job.finished_at || '').filter(Boolean).sort().pop();
  if (!latest || latest <= notifications.seen) return;
  notifications.seen = latest;
  try { localStorage.setItem('tic-notifications-seen', latest); } catch { /* storage unavailable; read state lasts for this page only */ }
}
function announceFinishedJobs(jobs) {
  // Toast only for jobs that finish while this page is open, not for history loaded on the first poll.
  const finished = [];
  for (const job of jobs) {
    const status = jobStatus(job);
    const before = notifications.statuses.get(job.id);
    notifications.statuses.set(job.id, status);
    if (notifications.primed && ['completed', 'failed'].includes(status) && !FINISHED.includes(before)) finished.push(job);
  }
  notifications.primed = true;
  if (!finished.length) return;
  const failed = finished.filter(job => jobStatus(job) === 'failed');
  if (finished.length > 1) {
    // Several jobs can finish between two polls; one toast keeps a failure from being overwritten.
    toast(`${finished.length} collections finished${failed.length ? `, ${failed.length} failed. Open the bell for details.` : '.'}`, failed.length ? 'bad' : 'good', failed.length ? 8000 : 6000);
  } else if (failed.length) {
    toast(`${kindName(failed[0].kind)} collection failed. Open the bell for details.`, 'bad', 8000);
  } else {
    const records = finished[0].progress?.records;
    toast(`${kindName(finished[0].kind)} collection completed${records ? ` · ${records} records` : ''}`, 'good', 6000);
  }
}
function renderBell() {
  const unread = notifications.jobs.filter(job => isUnread(job));
  const failed = unread.filter(job => jobStatus(job) === 'failed').length;
  const count = $('#bellCount');
  count.hidden = !unread.length;
  count.textContent = unread.length > 9 ? '9+' : String(unread.length);
  count.classList.toggle('is-bad', failed > 0);
  const parts = [unread.length - failed ? `${unread.length - failed} completed` : '', failed ? `${failed} failed` : ''].filter(Boolean);
  $('#bellButton').setAttribute('aria-label', parts.length ? `Notifications: ${parts.join(', ')}` : 'Notifications');
  if (!$('#notifyPanel').hidden) renderNotifyPanel();
}
function timeAgo(iso) {
  const seconds = Math.max(0, (Date.now() - Date.parse(iso)) / 1000);
  if (seconds < 45) return 'just now';
  if (seconds < 3600) return `${Math.round(seconds / 60)}m ago`;
  if (seconds < 86400) return `${Math.round(seconds / 3600)}h ago`;
  return new Date(iso).toLocaleDateString([], { day: 'numeric', month: 'short' });
}
function jobRunTarget(job) {
  // First run folder a job wrote, as a Results focus target ({ day, path }).
  const dirs = [];
  const collect = value => {
    if (Array.isArray(value)) value.forEach(collect);
    else if (value && typeof value === 'object') { if (typeof value.run_dir === 'string') dirs.push(value.run_dir); Object.values(value).forEach(collect); }
  };
  collect(job.output_paths || job.result);
  for (const dir of dirs) {
    const match = relativeResultPath(dir).match(/^[^/]+\/(\d{8})\/\d{6}/);
    if (match) return { day: match[1], path: match[0] };
  }
  return null;
}
function notifyItem(job) {
  const status = jobStatus(job);
  const name = kindName(job.kind);
  const progress = job.progress || {};
  const took = job.started_at && job.finished_at ? duration((Date.parse(job.finished_at) - Date.parse(job.started_at)) / 1000) : '';
  const details = {
    completed: [`${name} collection completed`, [progress.records != null ? `${progress.records} records` : '', took ? `took ${took}` : ''].filter(Boolean).join(' · ') || 'Results are ready'],
    failed: [`${name} collection failed`, job.error || 'The job stopped with an error.'],
    cancelled: [`${name} collection cancelled`, 'Stopped before it started.'],
    running: [`${name} collection running`, `${Math.floor(Number(progress.percent) || 0)}% · ${progress.stage?.label || progress.label || 'Working'}`],
    queued: [`${name} collection queued`, 'Waiting for the collection worker'],
  }[status];
  const glyph = { completed: '✓', failed: '!', cancelled: '–', running: '<span class="live-dot"></span>', queued: '<span class="live-dot queued"></span>' }[status];
  const when = job.finished_at || job.started_at || job.created_at;
  const target = status === 'completed' ? jobRunTarget(job) : null;
  const action = target ? `data-open-run="${esc(target.day)}|${esc(target.path)}"` : 'data-nav="collections"';
  return `<li><button type="button" class="notify-item ${status}${isUnread(job, notifications.panelSeen) ? ' is-unread' : ''}" ${action}>
    <span class="notify-icon ${status}" aria-hidden="true">${glyph}</span>
    <span class="notify-body"><strong>${esc(details[0])}</strong><small title="${esc(details[1])}">${esc(details[1])}</small></span>
    <time datetime="${esc(when || '')}">${when ? esc(timeAgo(when)) : ''}</time></button></li>`;
}
function renderNotifyPanel() {
  const jobs = notifications.jobs.slice(0, 12);
  const unread = jobs.filter(job => isUnread(job, notifications.panelSeen)).length;
  $('#notifyPanel').innerHTML = `<div class="notify-head"><strong>Notifications</strong><span class="muted">${unread ? `${unread} new` : 'All caught up'}</span></div>
    ${jobs.length ? `<ul class="notify-list">${jobs.map(notifyItem).join('')}</ul>` : '<p class="notify-empty">No collection activity yet. Finished and failed jobs show up here.</p>'}
    <div class="notify-foot"><button type="button" class="link-more" data-nav="collections">All collection jobs${icon('chevron')}</button></div>`;
}
function toggleNotifyPanel(open) {
  const panel = $('#notifyPanel');
  const button = $('#bellButton');
  if (open === !panel.hidden) return;
  if (open) {
    // Highlight what was new when the panel opened, then count it as read.
    notifications.panelSeen = notifications.seen;
    panel.hidden = false;
    renderNotifyPanel();
    markNotificationsRead();
    renderBell();
    api('/api/jobs').then(data => updateJobIndicators(data.jobs || [])).catch(() => {});
  } else {
    panel.hidden = true;
  }
  button.setAttribute('aria-expanded', String(open));
}
$('#bellButton').addEventListener('click', () => toggleNotifyPanel($('#notifyPanel').hidden));
$('#notifyPanel').addEventListener('click', event => { if (event.target.closest('[data-nav], [data-open-run]')) toggleNotifyPanel(false); });
document.addEventListener('click', event => { if (!event.target.closest('.notify')) toggleNotifyPanel(false); });
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && !$('#notifyPanel').hidden) { toggleNotifyPanel(false); $('#bellButton').focus(); }
});

const search = { items: [], active: -1 };
function searchEntries(query) {
  const q = query.trim().toLowerCase();
  const pages = Object.entries(titles)
    .filter(([view, title]) => !q || title.toLowerCase().includes(q) || subtitles[view].toLowerCase().includes(q))
    .map(([view, title]) => ({ kind: 'page', label: title, meta: 'Page', icon: 'page', run: () => show(view) }));
  if (!q) return pages;
  const runs = [], files = [];
  for (const run of runsCache || []) {
    const name = categoryName(run.category);
    const haystack = `${name} ${run.category} ${run.date} ${longDate(run.date)} ${runTime(run)} ${dayLabel(run.date)}`.toLowerCase();
    if (runs.length < 6 && haystack.includes(q)) runs.push({ kind: 'run', label: `${name} · ${dayLabel(run.date)} ${runTime(run).slice(0, 5)}`, meta: run.files.length ? plural(run.files.length, 'file') : 'empty', icon: 'calendar', run: () => show('results', { day: run.date, path: run.path }) });
    for (const file of run.files) {
      if (files.length < 6 && file.name.toLowerCase().includes(q)) files.push({ kind: 'file', label: file.name, meta: `${dayLabel(run.date)} ${runTime(run).slice(0, 5)}`, icon: 'file', run: () => openFile(file.path) });
    }
  }
  return [...pages.slice(0, 4), ...runs, ...files];
}
function renderSearch() {
  const box = $('#searchResults');
  const input = $('#search');
  const groups = [['page', 'Pages'], ['run', 'Runs'], ['file', 'Files']];
  const html = groups.map(([kind, label]) => {
    const items = search.items.map((item, index) => [item, index]).filter(([item]) => item.kind === kind);
    if (!items.length) return '';
    return `<p class="sr-group">${label}</p>${items.map(([item, index]) => `<button type="button" class="sr-item" role="option" id="sr-${index}" data-sr="${index}" aria-selected="${index === search.active}">${icon(item.icon)}<span class="sr-text">${esc(item.label)}</span><span class="sr-meta">${esc(item.meta)}</span></button>`).join('')}`;
  }).join('');
  box.innerHTML = html || '<p class="sr-empty">No pages, runs or files match.</p>';
  box.hidden = false;
  input.setAttribute('aria-expanded', 'true');
  if (search.active >= 0) input.setAttribute('aria-activedescendant', `sr-${search.active}`); else input.removeAttribute('aria-activedescendant');
}
function closeSearch() {
  $('#searchResults').hidden = true;
  $('#search').setAttribute('aria-expanded', 'false');
  $('#search').removeAttribute('aria-activedescendant');
}
function runSearchItem(index) {
  const item = search.items[index];
  if (!item) return;
  const input = $('#search');
  input.value = '';
  input.blur();
  closeSearch();
  item.run();
}
function wireSearch() {
  const input = $('#search');
  const box = $('#searchResults');
  const update = () => { search.items = searchEntries(input.value); search.active = search.items.length ? 0 : -1; renderSearch(); };
  input.addEventListener('focus', () => { update(); if (!runsCache) loadRuns().then(() => { if (document.activeElement === input) update(); }).catch(() => {}); });
  input.addEventListener('input', update);
  input.addEventListener('blur', closeSearch);
  input.addEventListener('keydown', event => {
    if (event.key === 'ArrowDown' || event.key === 'ArrowUp') {
      event.preventDefault();
      if (!search.items.length) return;
      search.active = (search.active + (event.key === 'ArrowDown' ? 1 : -1) + search.items.length) % search.items.length;
      renderSearch();
      $(`#sr-${search.active}`)?.scrollIntoView({ block: 'nearest' });
    } else if (event.key === 'Enter') { event.preventDefault(); runSearchItem(search.active); }
    else if (event.key === 'Escape') { input.blur(); }
  });
  // Keep focus in the input while clicking a result so blur does not close the list first.
  box.addEventListener('mousedown', event => event.preventDefault());
  box.addEventListener('click', event => { const item = event.target.closest('[data-sr]'); if (item) runSearchItem(Number(item.dataset.sr)); });
  document.addEventListener('keydown', event => {
    const typing = event.target.closest?.('input, textarea, select, [contenteditable="true"]');
    if ((event.key === '/' && !typing) || (event.key.toLowerCase() === 'k' && (event.ctrlKey || event.metaKey))) { event.preventDefault(); input.focus(); input.select(); }
  });
}
wireSearch();

function errorCard(error) { return `<article class="card danger" role="alert">${esc(error.message || error)}</article>`; }
function pathFrom(value) {
  if (!value) return '';
  if (Array.isArray(value)) return [...new Set(value.map(pathFrom).filter(Boolean))].join(' · ');
  if (typeof value === 'object') {
    const direct = [value.run_dir, value.output_dir, value.output_path, value.path].filter(item => typeof item === 'string' && item);
    const nested = Object.entries(value).filter(([key]) => !['run_dir', 'output_dir', 'output_path', 'path'].includes(key)).map(([, item]) => pathFrom(item)).filter(Boolean);
    return [...new Set([...direct, ...nested])].join(' · ');
  }
  return String(value);
}
function relativeResultPath(value) {
  let path = String(value ?? '').replaceAll('\\', '/');
  const configured = resultsBaseDir.replaceAll('\\', '/').replace(/^\/+|\/+$/g, '');
  if (configured && path.includes(`/${configured}/`)) path = path.slice(path.lastIndexOf(`/${configured}/`) + configured.length + 2);
  else if (configured && path.startsWith(`${configured}/`)) path = path.slice(configured.length + 1);
  const marker = '/results/';
  if (configured === 'results' && path.includes(marker)) path = path.slice(path.lastIndexOf(marker) + marker.length);
  else if (configured === 'results' && path.startsWith('results/')) path = path.slice('results/'.length);
  return path.replace(/^\/+/, '');
}
function fileUrl(path) { return '/api/file/' + relativeResultPath(path).split('/').map(encodeURIComponent).join('/'); }
function setResultsBaseDir(value) { resultsBaseDir = String(value || 'results').replaceAll('\\', '/').replace(/^(?:\.\/)+/, '').replace(/^\/+|\/+$/g, ''); }

const KIND_NAMES = { organizational_awareness: 'Organizational awareness', articles: 'Articles', geofeed: 'GeoFeed', all: 'All collections' };
const ITEM_UNITS = { organizational_awareness: 'CVEs', articles: 'articles', geofeed: 'entries' };
const jobLive = new Map();
let jobFrame = null;

function kindName(kind) { return KIND_NAMES[kind] || String(kind || 'Collection').replaceAll('_', ' '); }
function jobStatus(job) {
  const status = String(job.status || 'queued').toLowerCase();
  return ['queued', 'running', 'completed', 'failed', 'cancelled'].includes(status) ? status : 'queued';
}
function duration(seconds) {
  const total = Math.max(0, Math.round(Number(seconds) || 0));
  const h = Math.floor(total / 3600), m = Math.floor(total % 3600 / 60), s = total % 60;
  if (h) return `${h}h ${String(m).padStart(2, '0')}m`;
  if (m) return `${m}m ${String(s).padStart(2, '0')}s`;
  return `${s}s`;
}
function clockTime(value) { return value ? new Date(value).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' }) : ''; }
function itemMarkup(item) {
  const text = String(item || '');
  return /^CVE-\d{4}-\d{4,}$/i.test(text)
    ? `<a class="job-item-code" href="https://nvd.nist.gov/vuln/detail/${encodeURIComponent(text)}" target="_blank" rel="noopener noreferrer">${esc(text)}</a>`
    : `<span class="job-item-text" title="${esc(text)}">${esc(text)}</span>`;
}

function activeJobCard(job) {
  const status = jobStatus(job);
  const name = kindName(job.kind);
  const total = Number(job.progress?.total) || 1;
  const ticks = total > 1 ? Array.from({ length: total - 1 }, (_, index) => `<i class="pbar-tick" data-left="${(index + 1) / total}"></i>`).join('') : '';
  return `<article class="job-card" data-job-id="${esc(job.id)}" data-status="${status}">
    <div class="job-top">
      <div class="job-name"><span class="live-dot ${status}" aria-hidden="true"></span><strong>${esc(name)}</strong><span class="badge status-${status}">${status}</span></div>
      <div class="job-pct" aria-hidden="true"><span data-f="pct">0</span><small>%</small></div>
    </div>
    <div class="job-meta muted"><span>${esc((job.id || '').slice(0, 8))}</span><span>Started ${esc(clockTime(job.started_at || job.created_at))}</span><span data-f="pipeline" hidden></span></div>
    <div class="pbar ${status === 'queued' ? 'waiting' : ''}" role="progressbar" aria-label="${esc(name)} progress" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"><div class="pbar-fill"></div><div class="pbar-glow"></div>${ticks}</div>
    ${status === 'queued' ? '<p class="job-status muted">Waiting for the collection worker…</p>' : `
    <div class="job-stats">
      <div class="stat"><span class="stat-label">Stage</span><span class="stat-value" data-f="stage">Starting</span><span class="stat-sub" data-f="step"></span></div>
      <div class="stat"><span class="stat-label">Processed</span><span class="stat-value" data-f="count">—</span><span class="stat-sub" data-f="stageEta"></span></div>
      <div class="stat"><span class="stat-label">Time left</span><span class="stat-value" data-f="eta">Estimating…</span><span class="stat-sub" data-f="finish"></span></div>
      <div class="stat"><span class="stat-label">Elapsed</span><span class="stat-value" data-f="elapsed">0s</span><span class="stat-sub" data-f="records"></span></div>
    </div>
    <div class="job-now" data-f="now" hidden><span class="stat-label">Now processing</span><span data-f="item"></span></div>
    <p class="job-status muted" data-f="status" hidden></p>
    <details class="job-log"><summary>Activity log <small class="muted" data-f="logCount"></small></summary><ol data-f="log"></ol></details>`}
  </article>`;
}

function finishedJobCard(job) {
  const status = jobStatus(job);
  const progress = job.progress || {};
  const took = job.started_at && job.finished_at ? (Date.parse(job.finished_at) - Date.parse(job.started_at)) / 1000 : null;
  const output = pathFrom(job.output_paths || job.result?.output_paths || job.result);
  const icon = status === 'completed' ? '✓' : status === 'failed' ? '!' : '–';
  const facts = [
    took != null ? `${status === 'completed' ? 'Finished' : 'Stopped'} in ${duration(took)}` : '',
    progress.records != null && status === 'completed' ? `${progress.records} records` : '',
    status === 'failed' && progress.stage?.label ? `Failed during ${progress.stage.label.toLowerCase()}` : '',
  ].filter(Boolean);
  return `<article class="job-card finished" data-job-id="${esc(job.id)}" data-status="${status}">
    <div class="job-top"><div class="job-name"><span class="job-icon ${status}" aria-hidden="true">${icon}</span><strong>${esc(kindName(job.kind))}</strong><span class="badge status-${status}">${status}</span></div></div>
    <div class="job-meta muted"><span>${esc((job.id || '').slice(0, 8))}</span>${job.created_at ? `<span>${esc(new Date(job.created_at).toLocaleString())}</span>` : ''}${facts.map(fact => `<span>${esc(fact)}</span>`).join('')}</div>
    ${output ? `<div class="job-detail"><button class="filelink" data-nav="results" title="Browse output in Results">${esc(output)}</button></div>` : ''}
    ${job.error ? `<p class="danger job-detail">${esc(job.error)}</p>` : ''}
  </article>`;
}

function setField(card, name, value, html = false) {
  const target = card.querySelector(`[data-f="${name}"]`);
  if (!target) return;
  const next = String(value ?? '');
  if (target.dataset.v === next) return;
  target.dataset.v = next;
  if (html) target.innerHTML = next; else target.textContent = next;
}

function updateJobCard(card, job) {
  const progress = job.progress || {};
  const previous = jobLive.get(job.id);
  jobLive.set(job.id, { progress, fetchedAt: performance.now(), shown: previous?.shown ?? (Number(progress.percent) || 0), lastFrame: 0 });
  if (jobStatus(job) !== 'running') return;
  const stage = progress.stage;
  const unit = stage?.key === 'feeds' ? 'feeds' : ITEM_UNITS[progress.pipeline] || 'items';
  const pipelineField = card.querySelector('[data-f="pipeline"]');
  if (progress.total > 1 && progress.pipeline) { pipelineField.hidden = false; setField(card, 'pipeline', `Pipeline ${progress.pipeline_index} of ${progress.total} · ${kindName(progress.pipeline)}`); }
  setField(card, 'stage', stage?.label || progress.label || 'Running');
  setField(card, 'step', stage ? `Step ${stage.index} of ${stage.count}` : '');
  setField(card, 'count', stage?.countable ? `${stage.current} / ${stage.total} ${unit}` : '—');
  setField(card, 'records', progress.records ? `${progress.records} records collected` : '');
  card.querySelector('[data-f="now"]').hidden = !progress.item;
  if (progress.item) setField(card, 'item', itemMarkup(progress.item), true);
  card.querySelector('[data-f="status"]').hidden = Boolean(stage) || !progress.status;
  setField(card, 'status', stage ? '' : progress.status);
  const events = progress.events || [];
  setField(card, 'logCount', events.length ? `(${events.length})` : '');
  setField(card, 'log', events.slice().reverse().map(event => `<li><time>${esc(clockTime(event.at))}</time><span>${esc(event.text)}</span></li>`).join(''), true);
}

function tickJobs(now) {
  jobFrame = null;
  let running = false;
  let gaugeDone = false;
  document.querySelectorAll('.job-card[data-status="running"]').forEach(card => {
    const live = jobLive.get(card.dataset.jobId);
    if (!live) return;
    running = true;
    const p = live.progress;
    const since = (now - live.fetchedAt) / 1000;
    // Between polls, glide toward the point the current item (or stage) reaches when it finishes.
    let target = Number(p.percent) || 0;
    if (p.next_percent != null && p.next_percent > target) {
      const spent = (Number(p.item_elapsed_seconds) || 0) + since;
      const fraction = p.item_seconds ? Math.min(0.92, spent / p.item_seconds) : 0.85 * (1 - Math.exp(-spent / 25));
      target += (p.next_percent - target) * fraction;
    }
    const frame = live.lastFrame ? Math.min(0.1, (now - live.lastFrame) / 1000) : 0.016;
    live.lastFrame = now;
    if (target > live.shown) live.shown = Math.min(target, live.shown + Math.max(0.01, (target - live.shown) * frame * 3));
    const shown = Math.min(100, live.shown);
    card.querySelector('.pbar-fill').style.clipPath = `inset(0 ${100 - shown}% 0 0 round 999px)`;
    card.querySelector('.pbar-glow').style.left = `${shown}%`;
    const bar = card.querySelector('.pbar');
    const whole = String(Math.floor(shown));
    if (bar.getAttribute('aria-valuenow') !== whole) { bar.setAttribute('aria-valuenow', whole); setField(card, 'pct', whole); }
    setField(card, 'elapsed', duration((Number(p.elapsed_seconds) || 0) + since));
    const eta = p.eta_seconds == null ? null : Math.max(0, p.eta_seconds - since);
    setField(card, 'eta', eta == null ? 'Estimating…' : eta < 1 ? 'Finishing up…' : `~${duration(eta)}`);
    setField(card, 'finish', eta != null && eta >= 1 ? `Done around ${clockTime(new Date(Date.now() + eta * 1000))}` : '');
    const stageEta = p.stage_eta_seconds == null ? null : Math.max(0, p.stage_eta_seconds - since);
    setField(card, 'stageEta', stageEta != null && stageEta >= 1 ? `~${duration(stageEta)} left in stage` : '');
    if (!gaugeDone) { gaugeDone = true; updateGauge(shown, p, eta); }
  });
  if (running) jobFrame = requestAnimationFrame(tickJobs);
}

const GAUGE_RADIUS = 88;
const GAUGE_CIRCUMFERENCE = 2 * Math.PI * GAUGE_RADIUS;
function setGaugeArc(percent) {
  const fill = $('#gaugeFill');
  if (!fill) return;
  const fraction = Math.max(0, Math.min(100, percent)) / 100;
  fill.setAttribute('stroke-dasharray', `${(GAUGE_CIRCUMFERENCE * 0.75 * fraction).toFixed(2)} ${GAUGE_CIRCUMFERENCE.toFixed(2)}`);
  // The arc starts at 135° (bottom left) and sweeps 270° clockwise.
  const angle = (135 + 270 * fraction) * Math.PI / 180;
  const knob = $('#gaugeKnob');
  knob.setAttribute('cx', (104 + GAUGE_RADIUS * Math.cos(angle)).toFixed(2));
  knob.setAttribute('cy', (104 + GAUGE_RADIUS * Math.sin(angle)).toFixed(2));
}
function updateGauge(percent, progress, eta) {
  const gauge = $('#gauge');
  if (!gauge) return;
  gauge.classList.remove('idle');
  setGaugeArc(percent);
  setText($('#gaugePct'), String(Math.floor(percent)));
  setText($('#gaugeSub'), progress.stage?.label || progress.label || 'Running');
  setText($('#gaugeItem'), progress.item || (eta != null && eta >= 1 ? `~${duration(eta)} left` : ''));
  gauge.setAttribute('aria-label', `Collection ${Math.floor(percent)}% complete`);
}
function syncGauge(jobs) {
  const gauge = $('#gauge');
  if (!gauge) return;
  const runningJob = jobs.find(job => jobStatus(job) === 'running');
  const queued = jobs.filter(job => jobStatus(job) === 'queued').length;
  const state = $('#gaugeState');
  state.className = `badge status-${runningJob ? 'running' : queued ? 'queued' : 'completed'}`;
  setText(state, runningJob ? 'Running' : queued ? 'Queued' : 'Idle');
  const pipeline = runningJob ? (runningJob.progress?.pipeline || runningJob.kind) : null;
  document.querySelectorAll('[data-quick]').forEach(button => button.classList.toggle('is-running', Boolean(runningJob) && (button.dataset.quick === pipeline || button.dataset.quick === runningJob.kind)));
  if (runningJob) return; // tickJobs animates the running state
  gauge.classList.add('idle');
  setGaugeArc(0);
  setText($('#gaugePct'), queued ? String(queued) : 'Idle');
  setText($('#gaugeSub'), queued ? `${plural(queued, 'job')} waiting` : 'Ready to collect');
  setText($('#gaugeItem'), '');
  gauge.setAttribute('aria-label', queued ? `${plural(queued, 'collection job')} queued` : 'No collection running');
}

function renderJobList(target, jobs) {
  if (!jobs.length) { target.innerHTML = '<p class="muted">No collection jobs yet.</p>'; return; }
  [...target.childNodes].forEach(child => { if (!child.classList?.contains('job-card')) child.remove(); });
  const existing = new Map([...target.children].map(card => [card.dataset.jobId, card]));
  let previous = null;
  for (const job of jobs) {
    const status = jobStatus(job);
    let card = existing.get(job.id);
    existing.delete(job.id);
    if (!card || card.dataset.status !== status) {
      const template = document.createElement('template');
      template.innerHTML = (['queued', 'running'].includes(status) ? activeJobCard(job) : finishedJobCard(job)).trim();
      const fresh = template.content.firstElementChild;
      fresh.querySelectorAll('.pbar-tick').forEach(tick => { tick.style.left = `${Number(tick.dataset.left) * 100}%`; });
      if (card) card.replaceWith(fresh);
      card = fresh;
    }
    const expected = previous ? previous.nextElementSibling : target.firstElementChild;
    if (expected !== card) target.insertBefore(card, expected);
    previous = card;
    if (['queued', 'running'].includes(status)) updateJobCard(card, job);
  }
  existing.forEach(card => card.remove());
}

async function refreshJobs() {
  const targets = [...document.querySelectorAll('[data-job-list]')];
  if (!targets.length) return;
  try {
    const jobs = (await api('/api/jobs')).jobs || [];
    targets.forEach(target => { if (target.isConnected) renderJobList(target, jobs); });
    syncGauge(jobs);
    updateJobIndicators(jobs);
    const active = jobs.some(job => ['queued', 'running'].includes(jobStatus(job)));
    if (active && !jobFrame) jobFrame = requestAnimationFrame(tickJobs);
    if (!active && jobTimer) { clearInterval(jobTimer); jobTimer = null; }
  } catch (error) { targets.forEach(target => { if (target.isConnected) target.innerHTML = errorCard(error); }); }
}
function watchJobs() {
  refreshJobs();
  if (!jobTimer) jobTimer = setInterval(refreshJobs, 1000);
}

const CATEGORY_ORDER = ['organizational_awareness', 'articles', 'geofeed', 'ip_reputation', 'reporting'];
const QUICK_PIPELINES = [['all', 'All', 'layers'], ['organizational_awareness', 'Org', 'shield'], ['articles', 'Articles', 'file'], ['geofeed', 'GeoFeed', 'globe']];
let quickPipeline = 'all';

function greeting() {
  const hour = new Date().getHours();
  return hour < 12 ? 'Good morning' : hour < 18 ? 'Good afternoon' : 'Good evening';
}
function daysAgoKey(days) {
  const date = new Date();
  date.setHours(0, 0, 0, 0);
  date.setDate(date.getDate() - days);
  return dayKey(date.getFullYear(), date.getMonth(), date.getDate());
}
function dayLabel(key) {
  if (key === daysAgoKey(0)) return 'Today';
  if (key === daysAgoKey(1)) return 'Yesterday';
  return keyDate(key).toLocaleDateString([], { weekday: 'short', day: 'numeric', month: 'short' });
}
function niceMax(value) {
  const step = [1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000].find(size => size * 4 >= value) || Math.ceil(value / 4);
  return step * 4;
}
function axisMarkup(max) { return [1, 0.75, 0.5, 0.25, 0].map(fraction => `<span>${Math.round(max * fraction)}</span>`).join(''); }
function growBars(root) {
  // Start from zero and let the CSS height transition grow each bar to its value.
  const bars = [...root.querySelectorAll('[data-h]')];
  bars.forEach(bar => { bar.style.height = '0%'; });
  void root.offsetHeight;
  bars.forEach(bar => { bar.style.height = `${Number(bar.dataset.h) * 100}%`; });
}
function sparkline(values, trend) {
  const width = 120, height = 42, max = Math.max(1, ...values);
  const step = values.length > 1 ? width / (values.length - 1) : width;
  const points = values.map((value, index) => [index * step, height - 4 - (value / max) * (height - 10)]);
  const clamp = y => Math.min(height - 1, Math.max(1, y));
  let path = `M${points[0][0].toFixed(1)} ${points[0][1].toFixed(1)}`;
  for (let index = 0; index < points.length - 1; index++) {
    const p0 = points[index - 1] || points[index], p1 = points[index], p2 = points[index + 1], p3 = points[index + 2] || p2;
    path += ` C${(p1[0] + (p2[0] - p0[0]) / 6).toFixed(1)} ${clamp(p1[1] + (p2[1] - p0[1]) / 6).toFixed(1)} ${(p2[0] - (p3[0] - p1[0]) / 6).toFixed(1)} ${clamp(p2[1] - (p3[1] - p1[1]) / 6).toFixed(1)} ${p2[0].toFixed(1)} ${p2[1].toFixed(1)}`;
  }
  return `<svg class="spark ${trend}" viewBox="0 0 ${width} ${height}" aria-hidden="true"><path class="area" d="${path} L${width} ${height} L0 ${height}Z"/><path class="line" d="${path}"/></svg>`;
}
function bucketed(runs, buckets, size, weight) {
  // Oldest bucket first; each bucket sums `size` consecutive days.
  const totals = new Map();
  runs.forEach(run => totals.set(run.date, (totals.get(run.date) || 0) + weight(run)));
  return Array.from({ length: buckets }, (_, bucket) => {
    let sum = 0;
    for (let day = 0; day < size; day++) sum += totals.get(daysAgoKey((buckets - 1 - bucket) * size + day)) || 0;
    return sum;
  });
}
function statCard(target, title, current, previous, series, unit) {
  const trend = current > previous ? 'up' : current < previous ? 'down' : 'flat';
  const delta = previous ? `${current >= previous ? '+' : ''}${((current - previous) / previous * 100).toFixed(1)}%` : current ? 'New' : '±0%';
  target.innerHTML = `<h2>${esc(title)}</h2><div class="stat-row"><span class="stat-big">${current.toLocaleString()}</span>${sparkline(series, trend)}</div><div class="stat-foot"><span>${esc(unit)} vs previous 30 days</span><span class="delta ${trend}">${delta}</span></div>`;
}
function inWindow(run, from, to) { return run.date >= daysAgoKey(from) && run.date <= daysAgoKey(to); }
function fileExt(name) { return (name.includes('.') ? name.split('.').pop() : 'file').toLowerCase(); }
function fileChip(file) {
  const ext = fileExt(file.name);
  return `<button type="button" class="file-chip" data-open-file="${esc(file.path)}" title="${ext === 'pdf' ? 'View PDF' : 'Preview'} ${esc(file.name)}"><span class="file-ext" data-ext="${esc(ext)}">${esc(ext)}</span><span class="file-name">${esc(file.name)}</span><small>${fileSize(file.size || 0)}</small></button>`;
}

function gaugeMarkup() {
  const arc = (GAUGE_CIRCUMFERENCE * 0.75).toFixed(2), full = GAUGE_CIRCUMFERENCE.toFixed(2);
  return `<div class="card-head"><h2>Live collection</h2><span class="badge" id="gaugeState">Idle</span></div>
    <div class="gauge idle" id="gauge" role="img" aria-label="No collection running">
      <svg viewBox="0 0 208 208" aria-hidden="true"><defs><linearGradient id="gaugeGradient" x1="0" y1="1" x2="1" y2="0"><stop class="gauge-stop-a" offset="0"/><stop class="gauge-stop-b" offset=".55"/><stop class="gauge-stop-c" offset="1"/></linearGradient></defs>
        <circle class="gauge-track" cx="104" cy="104" r="${GAUGE_RADIUS}" stroke-dasharray="${arc} ${full}" transform="rotate(135 104 104)"/>
        <circle class="gauge-fill" id="gaugeFill" cx="104" cy="104" r="${GAUGE_RADIUS}" stroke-dasharray="0 ${full}" transform="rotate(135 104 104)"/>
        <circle class="gauge-knob" id="gaugeKnob" r="8" cx="41.77" cy="166.23"/></svg>
      <div class="gauge-center"><span class="gauge-value"><span id="gaugePct">Idle</span><small>%</small></span><span class="gauge-sub" id="gaugeSub">Ready to collect</span><span class="gauge-item" id="gaugeItem"></span></div>
    </div>
    <div class="mode-grid" role="group" aria-label="Pipeline for a quick collection">${QUICK_PIPELINES.map(([value, label, iconName]) => `<button type="button" class="mode" data-quick="${value}" aria-pressed="${value === quickPipeline}" title="${esc(kindName(value))}">${icon(iconName)}<span>${label}</span></button>`).join('')}</div>
    <button class="button" type="button" id="quickStart">${icon('play')}Start 24-hour collection</button>`;
}

async function dashboard() {
  content.innerHTML = `<div class="dash">
    <div class="dash-main">
      <div class="tiles">
        <article class="card hello-card"><div><span class="avatar" id="helloAvatar" aria-hidden="true">TI</span><h2 class="hello-title">${esc(greeting())}</h2><p class="muted" id="helloSub">Loading activity…</p></div></article>
        <article class="card stat-card" id="statRuns"><h2>Collection runs</h2><p class="muted">Loading…</p></article>
        <article class="card stat-card" id="statFiles"><h2>Output files</h2><p class="muted">Loading…</p></article>
      </div>
      <article class="card"><div class="card-head"><h2>Collection jobs</h2><button class="link-more" data-nav="collections">Open collections${icon('chevron')}</button></div><div data-job-list class="job-list">Loading…</div></article>
      <div class="split">
        <article class="card"><div class="card-head"><h2>Runs per month</h2><span class="muted" id="monthTotal"></span></div><div id="monthChart"><p class="muted">Loading…</p></div></article>
        <article class="card"><div class="card-head"><h2>Run breakdown</h2><button class="link-more" data-nav="results">Calendar${icon('chevron')}</button></div><div id="categoryChart"><p class="muted">Loading…</p></div></article>
      </div>
      <article class="card"><div class="card-head"><h2>Latest results</h2><button class="link-more" data-nav="results">See all${icon('chevron')}</button></div><div id="latestResults" class="table-wrap"><p class="muted">Loading…</p></div></article>
    </div>
    <aside class="dash-side">
      <article class="card gauge-card">${gaugeMarkup()}</article>
    </aside>
  </div>`;
  document.querySelectorAll('[data-quick]').forEach(button => button.addEventListener('click', () => {
    quickPipeline = button.dataset.quick;
    document.querySelectorAll('[data-quick]').forEach(other => other.setAttribute('aria-pressed', String(other === button)));
  }));
  $('#quickStart').addEventListener('click', async event => {
    const button = event.currentTarget;
    button.disabled = true;
    try {
      await api('/api/collections', { category: quickPipeline, lookback_hours: 24 });
      toast(`${kindName(quickPipeline)} collection queued`);
      watchJobs();
    } catch (error) { toast(error.message); }
    finally { if (button.isConnected) button.disabled = false; }
  });
  watchJobs();
  try { await loadDashboardData(); }
  catch (error) { if ($('#latestResults')) $('#latestResults').innerHTML = errorCard(error); }
}

async function loadDashboardData() {
  const [data, runs] = await Promise.all([api('/api/dashboard'), loadRuns(true)]);
  setResultsBaseDir(data.results_base_dir);
  setProfile(data.profile);
  renderRecentRuns(runs);
  if (!$('#statRuns')) return; // navigated away while loading
  const today = runs.filter(run => run.date === daysAgoKey(0)).length;
  $('#helloAvatar').textContent = initials(data.profile);
  $('#helloSub').textContent = today ? `${plural(today, 'collection run')} today on the ${data.profile || 'active'} profile.` : `No runs yet today. Profile: ${data.profile || 'unknown'}.`;
  const files = run => run.files.length;
  statCard($('#statRuns'), 'Collection runs', runs.filter(run => inWindow(run, 29, 0)).length, runs.filter(run => inWindow(run, 59, 30)).length, bucketed(runs, 10, 3, () => 1), 'Runs');
  statCard($('#statFiles'), 'Output files', runs.filter(run => inWindow(run, 29, 0)).reduce((sum, run) => sum + files(run), 0), runs.filter(run => inWindow(run, 59, 30)).reduce((sum, run) => sum + files(run), 0), bucketed(runs, 10, 3, files), 'Files');
  renderMonthChart(runs);
  renderBreakdown(runs);
  renderLatest(runs);
}

function renderMonthChart(runs) {
  const now = new Date();
  const months = Array.from({ length: 6 }, (_, index) => {
    const date = new Date(now.getFullYear(), now.getMonth() - 5 + index, 1);
    return { key: `${date.getFullYear()}${String(date.getMonth() + 1).padStart(2, '0')}`, label: date.toLocaleDateString([], { month: 'short' }), name: date.toLocaleDateString([], { month: 'long', year: 'numeric' }), count: 0 };
  });
  const byKey = new Map(months.map(month => [month.key, month]));
  runs.forEach(run => { const month = byKey.get(run.date.slice(0, 6)); if (month) month.count++; });
  const max = niceMax(Math.max(...months.map(month => month.count)));
  const target = $('#monthChart');
  target.innerHTML = `<div class="bars" role="img" aria-label="${esc(months.map(month => `${month.name}: ${plural(month.count, 'run')}`).join(', '))}"><div class="bars-axis" aria-hidden="true">${axisMarkup(max)}</div><div class="bars-plot">${months.map((month, index) => `<div class="bar${index === months.length - 1 ? ' is-current' : ''}" data-h="${month.count / max}" title="${esc(month.name)}: ${plural(month.count, 'run')}">${index === months.length - 1 ? `<span class="bar-tip">${plural(month.count, 'run')}</span>` : ''}</div>`).join('')}</div><div class="bars-labels" aria-hidden="true">${months.map(month => `<span>${esc(month.label)}</span>`).join('')}</div></div>`;
  $('#monthTotal').textContent = `${months.reduce((sum, month) => sum + month.count, 0)} in 6 months`;
  growBars(target);
}

function renderBreakdown(runs) {
  const categories = [...CATEGORY_ORDER, ...new Set(runs.map(run => run.category).filter(category => !CATEGORY_ORDER.includes(category)))];
  const counts = categories.map(category => [category, runs.filter(run => run.category === category).length]);
  const max = niceMax(Math.max(0, ...counts.map(([, count]) => count)));
  const target = $('#categoryChart');
  target.innerHTML = `<div class="breakdown"><div class="mini-chart" aria-hidden="true"><div class="mini-axis">${axisMarkup(max)}</div><div class="mini-plot">${counts.map(([category, count]) => `<span class="mini-bar" data-cat="${esc(category)}" data-h="${count / max}" title="${esc(categoryName(category))}: ${count}"></span>`).join('')}</div></div>
    <ul class="legend">${counts.map(([category, count]) => `<li><i class="cat-dot" data-cat="${esc(category)}"></i>${esc(categoryName(category))}<strong>${count}</strong></li>`).join('')}</ul></div>`;
  growBars(target);
}

function renderLatest(runs) {
  const rows = CATEGORY_ORDER.map(category => {
    const list = runs.filter(run => run.category === category);
    const last = list[0];
    const current = list.filter(run => inWindow(run, 29, 0)).length;
    const previous = list.filter(run => inWindow(run, 59, 30)).length;
    const trend = current > previous ? 'up' : current < previous ? 'down' : 'flat';
    const change = previous ? `${Math.abs((current - previous) / previous * 100).toFixed(1)}%` : current ? 'new' : '—';
    const name = `<span class="cat-name"><i class="cat-dot" data-cat="${category}"></i>${esc(categoryName(category))}</span>`;
    return `<tr><td>${last ? `<button type="button" class="filelink" data-open-run="${esc(last.date)}|${esc(last.path)}">${name}</button>` : name}</td><td>${last ? `${esc(dayLabel(last.date))} · ${runTime(last).slice(0, 5)}` : '<span class="muted">Never</span>'}</td><td class="num">${current}</td><td class="num"><span class="trend ${trend}">${trend === 'up' ? '↑ ' : trend === 'down' ? '↓ ' : ''}${change}</span></td></tr>`;
  });
  $('#latestResults').innerHTML = `<table class="table"><thead><tr><th>Category</th><th>Last run</th><th class="num">Runs · 30 days</th><th class="num">Trend</th></tr></thead><tbody>${rows.join('')}</tbody></table>`;
}

function collections() {
  const options = [['all', 'All collections'], ['organizational_awareness', 'Organizational awareness'], ['articles', 'Articles'], ['geofeed', 'GeoFeed']];
  content.innerHTML = `<div class="grid">
    <article class="card two"><h2>Run collection</h2><p class="muted">Jobs execute in the background, one at a time. You can keep using TIC while they run.</p>
      <form class="form-stack" id="collect">
        <div class="field"><span class="field-label" id="categoryLabel">Collection</span><div class="pill-tabs" role="radiogroup" aria-labelledby="categoryLabel">${options.map(([value, label], index) => `<label><input type="radio" name="category" value="${value}" ${index === 0 ? 'checked' : ''}><span>${label}</span></label>`).join('')}</div></div>
        <div class="field"><label for="hours">Lookback window (hours)</label><div class="lookback"><input id="hours" type="number" value="24" min="1" max="8760" required><div class="chips" role="group" aria-label="Lookback presets">${[24, 48, 72, 168].map(hours => `<button type="button" class="chip-button${hours === 24 ? ' is-on' : ''}" data-hours="${hours}">${hours === 168 ? '7 days' : `${hours}h`}</button>`).join('')}</div></div></div>
        <div class="form-actions"><button class="button">${icon('play')}Start collection</button></div>
      </form>
      <div id="collectResult" aria-live="polite"></div></article>
    <article class="card"><div class="card-head"><h2>Pipelines</h2><button class="link-more" data-nav="results">Results${icon('chevron')}</button></div><div id="pipelineInfo"><p class="muted">Loading…</p></div></article>
    <article class="card wide"><div class="card-head"><h2>Collection jobs</h2></div><div data-job-list class="job-list">Loading…</div></article>
  </div>`;
  const syncChips = () => document.querySelectorAll('[data-hours]').forEach(chip => chip.classList.toggle('is-on', chip.dataset.hours === $('#hours').value));
  document.querySelectorAll('[data-hours]').forEach(chip => chip.addEventListener('click', () => { $('#hours').value = chip.dataset.hours; syncChips(); }));
  $('#hours').addEventListener('input', syncChips);
  $('#collect').addEventListener('submit', async event => {
    event.preventDefault();
    const button = event.submitter;
    button.disabled = true;
    try {
      const job = await api('/api/collections', { category: $('input[name="category"]:checked').value, lookback_hours: Number($('#hours').value) });
      $('#collectResult').innerHTML = `<div class="notice" role="status">Collection queued${job.id ? ` · ${esc(job.id.slice(0, 8))}` : ''}. It will stay visible here and on the dashboard.</div>`;
      watchJobs();
    } catch (error) { $('#collectResult').innerHTML = errorCard(error); }
    finally { if (button.isConnected) button.disabled = false; }
  });
  loadRuns().then(runs => {
    if (!$('#pipelineInfo')) return;
    $('#pipelineInfo').innerHTML = ['organizational_awareness', 'articles', 'geofeed'].map(category => {
      const last = runs.find(run => run.category === category);
      return `<div class="row"><span class="cat-name"><i class="cat-dot" data-cat="${category}"></i>${esc(categoryName(category))}</span>${last ? `<button type="button" class="filelink" data-open-run="${esc(last.date)}|${esc(last.path)}">${esc(dayLabel(last.date))} · ${runTime(last).slice(0, 5)}</button>` : '<span class="muted">Never run</span>'}</div>`;
    }).join('');
  }).catch(error => { if ($('#pipelineInfo')) $('#pipelineInfo').innerHTML = errorCard(error); });
  watchJobs();
}

function reports() {
  const types = [['organizational_awareness', 'Organizational awareness'], ['articles', 'Articles'], ['geofeed', 'GeoFeed'], ['executive_summary', 'Executive summary']];
  content.innerHTML = `<div class="grid">
    <article class="card two"><h2>Generate report</h2>
      <form class="form-stack" id="report">
        <div class="field"><span class="field-label" id="reportTypeLabel">Report</span><div class="pill-tabs" role="radiogroup" aria-labelledby="reportTypeLabel">${types.map(([value, label], index) => `<label><input type="radio" name="reportType" value="${value}" ${index === 0 ? 'checked' : ''}><span>${label}</span></label>`).join('')}</div></div>
        <div class="field" id="daysField" hidden><span class="field-label" id="daysLabel">Lookback days</span><div class="pill-tabs" role="radiogroup" aria-labelledby="daysLabel">${[2, 7, 30].map(days => `<label><input type="radio" name="days" value="${days}" ${days === 7 ? 'checked' : ''}><span>${days} days</span></label>`).join('')}</div></div>
        <div class="form-actions"><button class="button">${icon('file')}Generate report</button></div>
      </form>
      <div id="reportResult" aria-live="polite"></div></article>
    <article class="card"><div class="card-head"><h2>Recent reports</h2><button class="link-more" data-nav="results">Results${icon('chevron')}</button></div><div id="recentReports"><p class="muted">Loading…</p></div><p class="muted">PDF reports open in your browser’s built-in viewer.</p></article>
  </div>`;
  const reportType = () => $('input[name="reportType"]:checked').value;
  document.querySelectorAll('input[name="reportType"]').forEach(input => input.addEventListener('change', () => { $('#daysField').hidden = reportType() !== 'executive_summary'; }));
  $('#report').addEventListener('submit', async event => {
    event.preventDefault();
    const submit = event.submitter;
    submit.disabled = true;
    const result = $('#reportResult'); result.innerHTML = '<p class="muted">Generating report…</p>';
    try {
      const response = await api('/api/reports', { category: reportType(), lookback_days: Number($('input[name="days"]:checked').value) });
      const artifacts = response.artifacts || response.outputs || {};
      const values = Object.entries(artifacts).filter(([, path]) => typeof path === 'string');
      result.innerHTML = `<div class="notice" role="status">Report generated: ${esc(response.report_name || 'report')}</div>${values.length ? values.map(([name, path]) => `<div class="row"><span>${esc(name)}</span><button class="filelink" data-open-file="${esc(relativeResultPath(path))}">${esc(path)}</button></div>`).join('') : '<div id="reportJson"></div>'}`;
      if (!values.length) jsonInto($('#reportJson'), response);
      renderRecentReports(true);
    } catch (error) { result.innerHTML = errorCard(error); }
    finally { if (submit.isConnected) submit.disabled = false; }
  });
  renderRecentReports(false);
}

function renderRecentReports(force) {
  loadRuns(force).then(runs => {
    const target = $('#recentReports');
    if (!target) return;
    const recent = runs.filter(run => run.category === 'reporting' && run.files.length).slice(0, 3);
    target.innerHTML = recent.length ? `<div class="report-runs">${recent.map(run => `<div><p class="agenda-day">${esc(dayLabel(run.date))} · ${runTime(run).slice(0, 5)}</p><div class="run-files">${run.files.map(fileChip).join('')}</div></div>`).join('')}</div>` : '<p class="muted">No reports generated yet.</p>';
  }).catch(error => { if ($('#recentReports')) $('#recentReports').innerHTML = errorCard(error); });
}

function normalizeResultTree(tree) {
  if (!Array.isArray(tree)) return [];
  const root = { name: 'results', path: '', type: 'directory', children: [] };
  for (const item of tree) {
    const path = String(item.path || '').replaceAll('\\', '/').replace(/^\/+|\/+$/g, '');
    if (!path) continue;
    const parts = path.split('/').filter(Boolean);
    let parent = root;
    parts.forEach((part, index) => {
      const fullPath = parts.slice(0, index + 1).join('/');
      let node = parent.children.find(child => child.path === fullPath);
      const final = index === parts.length - 1;
      if (!node) {
        node = { name: part, path: fullPath, type: final ? item.type : 'directory', size: item.size, children: [] };
        parent.children.push(node);
      } else if (final) { node.type = item.type; node.size = item.size; }
      parent = node;
    });
  }
  const sort = nodes => { nodes.sort((a, b) => a.type === b.type ? a.name.localeCompare(b.name) : a.type === 'directory' ? -1 : 1); nodes.forEach(node => sort(node.children)); };
  sort(root.children);
  return root.children;
}
function renderTree(nodes, depth = 0) {
  return nodes.map(node => node.type === 'directory'
    ? `<details class="tree-folder" ${depth === 0 ? 'open' : ''}><summary aria-label="Directory: ${esc(node.name)}"><svg class="folder-icon" aria-hidden="true" viewBox="0 0 24 24" focusable="false"><path d="M3.5 6.5h6l2 2h9A1.5 1.5 0 0 1 22 10v8a1.5 1.5 0 0 1-1.5 1.5h-17A1.5 1.5 0 0 1 2 18V8a1.5 1.5 0 0 1 1.5-1.5Z"/><path class="folder-tab" d="M3.5 6.5v-1A1.5 1.5 0 0 1 5 4h4l2 2"/></svg><span class="tree-disclosure" aria-hidden="true">›</span><span>${esc(node.name)}</span></summary>${node.children.length ? renderTree(node.children, depth + 1) : '<p class="muted tree-empty">Empty folder</p>'}</details>`
    : `<div class="tree-file"><span class="tree-file-name">${esc(node.name)} <small class="muted">${((node.size || 0) / 1024).toFixed(1)} KB</small></span><button class="filelink" data-open-file="${esc(node.path)}">${node.name.toLowerCase().endsWith('.pdf') ? 'View PDF' : 'Preview'}</button></div>`).join('');
}
const CALENDAR_START = 2026 * 12 + 7; // August 2026, as year * 12 + zero-based month
const CATEGORY_NAMES = { ...KIND_NAMES, ip_reputation: 'IP reputation', reporting: 'Reports' };
const calendar = { runs: [], byDay: new Map(), year: 0, month: 0, selected: null, hideTimer: null };

function categoryName(category) { return CATEGORY_NAMES[category] || String(category).replaceAll('_', ' '); }
function dayKey(year, month, day) { return `${year}${String(month + 1).padStart(2, '0')}${String(day).padStart(2, '0')}`; }
function keyDate(key) { return new Date(Number(key.slice(0, 4)), Number(key.slice(4, 6)) - 1, Number(key.slice(6, 8))); }
function longDate(key) { return keyDate(key).toLocaleDateString([], { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' }); }
function runTime(run) { return `${run.time.slice(0, 2)}:${run.time.slice(2, 4)}:${run.time.slice(4, 6)}`; }
function fileSize(bytes) { return bytes >= 1048576 ? `${(bytes / 1048576).toFixed(1)} MB` : `${Math.max(0.1, bytes / 1024).toFixed(1)} KB`; }
function plural(count, word) { return `${count} ${word}${count === 1 ? '' : 's'}`; }
function firstWeekday() {
  try {
    const locale = new Intl.Locale(navigator.language);
    return ((locale.getWeekInfo?.() ?? locale.weekInfo)?.firstDay ?? 7) % 7;
  } catch { return 0; }
}
function calendarBounds() {
  const now = new Date();
  const months = calendar.runs.map(run => Number(run.date.slice(0, 4)) * 12 + Number(run.date.slice(4, 6)) - 1);
  return { start: Math.min(CALENDAR_START, ...months), end: Math.max(now.getFullYear() * 12 + now.getMonth(), ...months) };
}

async function results(focus) {
  content.innerHTML = `<div class="card results-card">
    <div class="results-head"><div><h2>Collection calendar</h2><p class="muted">Highlighted days have collection runs. Hover a day to see its runs, or select it to browse the files.</p></div>
      <div class="segmented" role="group" aria-label="Results view"><button type="button" data-results-view="calendar" aria-pressed="true">Calendar</button><button type="button" data-results-view="folders" aria-pressed="false">Folders</button></div></div>
    <div id="resultsBody"><p class="muted">Loading…</p></div>
    <div id="viewer" class="result-viewer"></div>
  </div>`;
  document.querySelectorAll('[data-results-view]').forEach(button => button.addEventListener('click', () => showResultsView(button.dataset.resultsView)));
  await showResultsView('calendar', focus);
}

async function showResultsView(view, focus) {
  document.querySelectorAll('[data-results-view]').forEach(button => button.setAttribute('aria-pressed', String(button.dataset.resultsView === view)));
  const body = $('#resultsBody');
  body.innerHTML = '<p class="muted">Loading…</p>';
  try {
    if (view === 'folders') {
      const nodes = normalizeResultTree((await api('/api/results')).tree);
      body.innerHTML = `<div id="tree" class="result-tree">${nodes.length ? renderTree(nodes) : '<p class="muted">No result files yet.</p>'}</div>`;
      return;
    }
    calendar.runs = await loadRuns(true);
    renderRecentRuns(calendar.runs);
    calendar.byDay = new Map();
    calendar.runs.forEach(run => { if (!calendar.byDay.has(run.date)) calendar.byDay.set(run.date, []); calendar.byDay.get(run.date).push(run); });
    calendar.byDay.forEach(list => list.sort((a, b) => a.time.localeCompare(b.time)));
    const latest = calendar.runs[0];
    calendar.selected = focus?.day ?? latest?.date ?? null;
    const anchor = calendar.selected ? keyDate(calendar.selected) : new Date();
    const categories = [...new Set(calendar.runs.map(run => run.category))].sort();
    body.innerHTML = `<div class="cal" id="cal">
      <div class="cal-toolbar">
        <div class="cal-nav">
          <button type="button" class="icon-button" data-cal-step="-1" aria-label="Previous month">‹</button>
          <select id="calMonth" aria-label="Month"></select><select id="calYear" aria-label="Year"></select>
          <button type="button" class="icon-button" data-cal-step="1" aria-label="Next month">›</button>
          <button type="button" class="chip-button" data-cal-today>Today</button>
        </div>
        <div class="cal-legend">${categories.map(category => `<span><i class="cat-dot" data-cat="${esc(category)}"></i>${esc(categoryName(category))}</span>`).join('')}<span><i class="cat-dot empty"></i>No collections</span></div>
      </div>
      <p class="cal-summary muted" id="calSummary"></p>
      <div class="cal-weekdays" id="calWeekdays" aria-hidden="true"></div>
      <div class="cal-grid" id="calGrid" role="group" aria-label="Collection calendar"></div>
      <div class="cal-popover" id="calPopover" hidden></div>
    </div>
    <div id="dayDetail" class="day-detail"></div>`;
    wireCalendar();
    setCalendarMonth(anchor.getFullYear(), anchor.getMonth());
    renderDayDetail(focus?.path);
  } catch (error) { body.innerHTML = errorCard(error); }
}

function wireCalendar() {
  const grid = $('#calGrid');
  const popover = $('#calPopover');
  document.querySelectorAll('[data-cal-step]').forEach(button => button.addEventListener('click', () => setCalendarMonth(calendar.year, calendar.month + Number(button.dataset.calStep))));
  $('[data-cal-today]').addEventListener('click', () => { const now = new Date(); setCalendarMonth(now.getFullYear(), now.getMonth()); });
  $('#calMonth').addEventListener('change', event => setCalendarMonth(calendar.year, Number(event.target.value)));
  $('#calYear').addEventListener('change', event => setCalendarMonth(Number(event.target.value), calendar.month));
  grid.addEventListener('mouseover', event => { const cell = event.target.closest('.cal-day'); if (cell) showDayPopover(cell); });
  grid.addEventListener('mouseout', event => { if (!event.relatedTarget?.closest?.('.cal-day, .cal-popover')) scheduleHidePopover(); });
  grid.addEventListener('focusin', event => { const cell = event.target.closest('.cal-day'); if (cell) showDayPopover(cell); });
  grid.addEventListener('focusout', event => { if (!event.relatedTarget?.closest?.('.cal-popover')) scheduleHidePopover(); });
  grid.addEventListener('click', event => { const cell = event.target.closest('.cal-day'); if (cell) selectDay(cell.dataset.day); });
  grid.addEventListener('keydown', event => {
    const cell = event.target.closest('.cal-day');
    if (!cell) return;
    if (event.key === 'Escape') { hidePopover(); return; }
    if (event.key === 'PageUp' || event.key === 'PageDown') { event.preventDefault(); setCalendarMonth(calendar.year, calendar.month + (event.key === 'PageUp' ? -1 : 1)); $('.cal-day')?.focus(); return; }
    const step = { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -7, ArrowDown: 7 }[event.key];
    if (!step) return;
    event.preventDefault();
    const date = keyDate(cell.dataset.day);
    date.setDate(date.getDate() + step);
    if ((date.getFullYear() !== calendar.year || date.getMonth() !== calendar.month) && !setCalendarMonth(date.getFullYear(), date.getMonth())) return;
    $(`.cal-day[data-day="${dayKey(date.getFullYear(), date.getMonth(), date.getDate())}"]`)?.focus();
  });
  popover.addEventListener('mouseenter', () => clearTimeout(calendar.hideTimer));
  popover.addEventListener('mouseleave', scheduleHidePopover);
  popover.addEventListener('focusout', event => { if (!event.relatedTarget?.closest?.('.cal-popover, .cal-day')) scheduleHidePopover(); });
  popover.addEventListener('click', event => { const run = event.target.closest('[data-run-path]'); if (run) selectDay(run.dataset.runDay, run.dataset.runPath); });
}

function setCalendarMonth(year, month) {
  const { start, end } = calendarBounds();
  const target = year * 12 + month;
  if (target < start || target > end) return false;
  calendar.year = Math.floor(target / 12);
  calendar.month = target % 12;
  const yearSelect = $('#calYear');
  const monthSelect = $('#calMonth');
  yearSelect.innerHTML = Array.from({ length: Math.floor(end / 12) - Math.floor(start / 12) + 1 }, (_, index) => Math.floor(start / 12) + index)
    .map(value => `<option value="${value}" ${value === calendar.year ? 'selected' : ''}>${value}</option>`).join('');
  monthSelect.innerHTML = Array.from({ length: 12 }, (_, index) => index)
    .filter(index => calendar.year * 12 + index >= start && calendar.year * 12 + index <= end)
    .map(index => `<option value="${index}" ${index === calendar.month ? 'selected' : ''}>${esc(new Date(2026, index, 1).toLocaleString([], { month: 'long' }))}</option>`).join('');
  $('[data-cal-step="-1"]').disabled = target <= start;
  $('[data-cal-step="1"]').disabled = target >= end;
  renderCalendarGrid();
  return true;
}

function renderCalendarGrid() {
  hidePopover();
  const { year, month } = calendar;
  const weekStart = firstWeekday();
  $('#calWeekdays').innerHTML = Array.from({ length: 7 }, (_, index) => `<span>${esc(new Date(2026, 1, 1 + (weekStart + index) % 7).toLocaleDateString([], { weekday: 'short' }))}</span>`).join('');
  const offset = (new Date(year, month, 1).getDay() - weekStart + 7) % 7;
  const days = new Date(year, month + 1, 0).getDate();
  const today = new Date();
  const todayKey = dayKey(today.getFullYear(), today.getMonth(), today.getDate());
  let monthRuns = 0, activeDays = 0;
  const cells = Array.from({ length: offset }, () => '<span class="cal-blank"></span>');
  for (let day = 1; day <= days; day++) {
    const key = dayKey(year, month, day);
    const runs = calendar.byDay.get(key) || [];
    monthRuns += runs.length;
    if (runs.length) activeDays++;
    const level = runs.length >= 4 ? 3 : runs.length >= 2 ? 2 : 1;
    const categories = [...new Set(runs.map(run => run.category))];
    const classes = ['cal-day', runs.length ? `has-runs level-${level}` : 'no-runs', key === todayKey ? 'is-today' : '', key > todayKey ? 'is-future' : '', key === calendar.selected ? 'is-selected' : ''].filter(Boolean).join(' ');
    const label = `${longDate(key)}: ${runs.length ? plural(runs.length, 'collection run') : 'no collections'}`;
    cells.push(`<button type="button" class="${classes}" data-day="${key}" aria-label="${esc(label)}" aria-pressed="${key === calendar.selected}"><span class="cal-num">${day}</span>${runs.length ? `<span class="cal-meta"><span class="cal-dots">${categories.map(category => `<i class="cat-dot" data-cat="${esc(category)}"></i>`).join('')}</span><span class="cal-count">${plural(runs.length, 'run')}</span></span>` : ''}</button>`);
  }
  $('#calGrid').innerHTML = cells.join('');
  const monthLabel = new Date(year, month, 1).toLocaleDateString([], { month: 'long', year: 'numeric' });
  $('#calSummary').textContent = monthRuns ? `${monthLabel} · ${plural(monthRuns, 'run')} on ${plural(activeDays, 'day')}` : `${monthLabel} · no collections`;
}

function showDayPopover(cell) {
  const key = cell.dataset.day;
  const runs = calendar.byDay.get(key);
  const popover = $('#calPopover');
  if (!runs?.length || !popover) { hidePopover(); return; }
  clearTimeout(calendar.hideTimer);
  if (popover.dataset.day !== key) {
    const hours = new Map();
    runs.forEach(run => { const hour = Number(run.time.slice(0, 2)); if (!hours.has(hour)) hours.set(hour, run.category); });
    popover.dataset.day = key;
    popover.innerHTML = `<div class="pop-head"><strong>${esc(longDate(key))}</strong><span class="badge">${plural(runs.length, 'run')}</span></div>
      <div class="hour-strip" aria-hidden="true">${Array.from({ length: 24 }, (_, hour) => `<i ${hours.has(hour) ? `class="on" data-cat="${esc(hours.get(hour))}"` : ''} title="${String(hour).padStart(2, '0')}:00"></i>`).join('')}</div>
      <div class="hour-scale" aria-hidden="true"><span>00</span><span>06</span><span>12</span><span>18</span><span>24</span></div>
      <ol class="pop-runs">${runs.map(run => `<li><button type="button" data-run-day="${key}" data-run-path="${esc(run.path)}"><time>${runTime(run)}</time><i class="cat-dot" data-cat="${esc(run.category)}"></i><span>${esc(categoryName(run.category))}</span><small>${run.files.length ? plural(run.files.length, 'file') : 'empty'}</small></button></li>`).join('')}</ol>`;
  }
  popover.hidden = false;
  const wrap = $('#cal').getBoundingClientRect();
  const rect = cell.getBoundingClientRect();
  const size = popover.getBoundingClientRect();
  const left = Math.max(0, Math.min(rect.left - wrap.left + rect.width / 2 - size.width / 2, wrap.width - size.width));
  const below = rect.bottom + size.height + 12 <= window.innerHeight || rect.top - size.height - 8 < 0;
  popover.style.left = `${left}px`;
  popover.style.top = `${below ? rect.bottom - wrap.top + 8 : rect.top - wrap.top - size.height - 8}px`;
}
function scheduleHidePopover() { clearTimeout(calendar.hideTimer); calendar.hideTimer = setTimeout(hidePopover, 180); }
function hidePopover() {
  clearTimeout(calendar.hideTimer);
  const popover = $('#calPopover');
  if (popover) { popover.hidden = true; delete popover.dataset.day; }
}

function selectDay(key, runPath) {
  calendar.selected = key;
  document.querySelectorAll('.cal-day').forEach(cell => {
    cell.classList.toggle('is-selected', cell.dataset.day === key);
    cell.setAttribute('aria-pressed', String(cell.dataset.day === key));
  });
  hidePopover();
  renderDayDetail(runPath);
}

function renderDayDetail(focusPath) {
  const detail = $('#dayDetail');
  if (!detail) return;
  const key = calendar.selected;
  if (!key) { detail.innerHTML = '<p class="muted">No collection runs yet. Start one from Collections.</p>'; return; }
  const runs = calendar.byDay.get(key) || [];
  detail.innerHTML = `<div class="day-head"><h3>${esc(longDate(key))}</h3><span class="badge">${runs.length ? plural(runs.length, 'run') : 'No collections'}</span></div>
    ${runs.length ? `<div class="run-list">${runs.map(run => {
      const total = run.files.reduce((sum, file) => sum + (file.size || 0), 0);
      return `<article class="run-card" data-run="${esc(run.path)}">
        <div class="run-head"><time>${runTime(run)}</time><span class="cat-chip"><i class="cat-dot" data-cat="${esc(run.category)}"></i>${esc(categoryName(run.category))}</span><small class="muted">${run.files.length ? `${plural(run.files.length, 'file')} · ${fileSize(total)}` : 'No output files'}</small></div>
        ${run.files.length ? `<div class="run-files">${run.files.map(fileChip).join('')}</div>` : ''}
      </article>`;
    }).join('')}</div>` : '<p class="muted">Nothing was collected on this day.</p>'}`;
  const focused = [...detail.querySelectorAll('.run-card')].find(card => card.dataset.run === focusPath);
  if (focused) {
    focused.classList.add('is-focused');
    focused.scrollIntoView({ behavior: reducedMotion() ? 'auto' : 'smooth', block: 'nearest' });
  }
}
async function openFile(path) {
  try {
    const url = fileUrl(path);
    const extension = String(path).split('.').pop().toLowerCase();
    let viewer = $('#viewer');
    if (!viewer) { await show('results'); viewer = $('#viewer'); }
    if (extension === 'pdf') {
      viewer.innerHTML = `<h2>${esc(path)}</h2><iframe title="PDF preview: ${esc(path)}" class="pdf" src="${esc(url)}"></iframe><p><a href="${esc(url)}" target="_blank" rel="noopener">Open PDF in a new tab</a></p>`;
    } else {
      const response = await fetch(url);
      if (!response.ok) { let error = {}; try { error = await response.json(); } catch {} throw new Error(error.error || `File request failed (${response.status})`); }
      const text = await response.text();
      let parsed;
      let format = extension === 'md' ? 'markdown' : extension === 'json' ? 'json' : 'text';
      if (format === 'json') { try { parsed = JSON.parse(text); } catch { format = 'text'; } }
      const toggle = format === 'text' ? '' : '<div class="segmented" role="group" aria-label="Display mode"><button type="button" data-mode="rendered" aria-pressed="true">Rendered</button><button type="button" data-mode="raw" aria-pressed="false">Raw</button></div>';
      viewer.innerHTML = `<div class="viewer-head"><h2>${esc(path)}</h2><div class="viewer-actions">${toggle}<button type="button" class="chip-button" data-copy>Copy</button><a class="chip-button" href="${esc(url)}" target="_blank" rel="noopener">Open raw</a></div></div><div class="viewer-body"></div>`;
      const body = $('.viewer-body', viewer);
      const render = mode => {
        viewer.querySelectorAll('[data-mode]').forEach(button => button.setAttribute('aria-pressed', String(button.dataset.mode === mode)));
        if (mode === 'raw' || format === 'text') { body.innerHTML = '<pre class="preview"></pre>'; $('pre', body).textContent = text; }
        else if (format === 'markdown') body.innerHTML = TICRender.renderMarkdown(text);
        else jsonInto(body, parsed);
      };
      viewer.querySelectorAll('[data-mode]').forEach(button => button.addEventListener('click', () => render(button.dataset.mode)));
      $('[data-copy]', viewer).addEventListener('click', async () => {
        try { await navigator.clipboard.writeText(text); toast('Copied to clipboard'); } catch { toast('Copy is not available in this browser'); }
      });
      render('rendered');
    }
    viewer.scrollIntoView({ behavior: reducedMotion() ? 'auto' : 'smooth', block: 'start' });
  } catch (error) { toast(error.message); }
}

async function ip() {
  content.innerHTML = `<div class="grid"><article class="card"><h2>Check one IP</h2><p class="muted">Provider requests are sent only when configured API keys are available.</p><form id="lookup" class="form"><div class="field"><label for="address">Public IP address</label><input id="address" required inputmode="decimal" placeholder="203.0.113.1"></div><button class="button">Check IP</button></form><div id="ipResult" aria-live="polite"></div></article><article class="card two"><h2>Inbox scan</h2><p class="muted">Select files from data/ip_reputation/inbox.</p><div id="inbox">Loading…</div><button class="button" id="scan">Scan selected files</button><div id="scanResult" aria-live="polite"></div></article></div>`;
  $('#lookup').addEventListener('submit', async event => {
    event.preventDefault(); const result = $('#ipResult'); result.innerHTML = '<p class="muted">Checking IP…</p>';
    try { jsonInto(result, await api('/api/ip/lookup', { address: $('#address').value.trim() })); }
    catch (error) { result.innerHTML = errorCard(error); }
  });
  try {
    const data = await api('/api/ip/inbox');
    $('#inbox').innerHTML = data.files?.length ? data.files.map((file, index) => `<div class="row"><label for="inbox-${index}"><input type="checkbox" class="inbox-file" id="inbox-${index}" value="${esc(file)}"> ${esc(file)}</label></div>`).join('') : '<p class="muted">Inbox is empty.</p>';
  } catch (error) { $('#inbox').innerHTML = errorCard(error); }
  $('#scan').addEventListener('click', async event => {
    const files = [...document.querySelectorAll('.inbox-file:checked')].map(input => input.value);
    if (!files.length) { toast('Select at least one file'); return; }
    event.currentTarget.disabled = true;
    try { jsonInto($('#scanResult'), await api('/api/ip/scan', { files })); }
    catch (error) { $('#scanResult').innerHTML = errorCard(error); }
    finally { event.currentTarget.disabled = false; }
  });
}

async function configuration() {
  content.innerHTML = '<div class="grid"><article class="card"><h2>Source profile</h2><div id="profileInfo">Loading…</div></article><article class="card two"><h2>Loaded configuration</h2><form id="configForm"><div id="configFields">Loading…</div><button class="button" id="saveConfig">Save settings</button></form><details class="config-raw"><summary>View configuration JSON</summary><pre class="preview" id="config"></pre></details></article></div>';
  try {
    const data = await api('/api/config');
    if (data.config?.results?.base_dir) setResultsBaseDir(data.config.results.base_dir);
    $('#profileInfo').innerHTML = `<div class="profile-active"><span class="avatar" aria-hidden="true">${esc(initials(data.active))}</span><div><small class="muted">Active profile</small><strong>${esc(data.active)}</strong></div></div><form class="form" id="profileForm"><div class="field"><label for="profileSelect">Switch profile</label><select id="profileSelect">${(data.profiles || []).map(profile => `<option value="${esc(profile)}" ${profile === data.active ? 'selected' : ''}>${esc(profile)}</option>`).join('')}</select></div><button class="button">Apply profile</button></form><h3>Profile settings</h3><pre class="preview">${esc(JSON.stringify(data.source_profile, null, 2))}</pre>`;
    $('#profileForm').addEventListener('submit', async event => {
      event.preventDefault(); const button = event.submitter; button.disabled = true;
      try { const response = await api('/api/profile', { name: $('#profileSelect').value }); toast(response.message || 'Profile updated'); await configuration(); }
      catch (error) { toast(error.message); button.disabled = false; }
    });
    $('#config').textContent = JSON.stringify(data.config, null, 2);
    const leaves = configLeaves(data.config || {});
    const groups = new Map();
    leaves.forEach(field => { const section = String(field.path[0] || 'other'); if (!groups.has(section)) groups.set(section, []); groups.get(section).push(field); });
    const expandedSections = new Set(['app', 'results', 'pipelines', 'reports', 'llm', 'siem']);
    $('#configFields').innerHTML = groups.size ? [...groups].map(([section, fields]) => `<details class="config-section" ${expandedSections.has(section) ? 'open' : ''}><summary>${esc(section.replaceAll('_', ' '))}<small class="muted">${fields.length} settings</small></summary>${fields.map(renderConfigField).join('')}</details>`).join('') : '<p class="muted">No editable settings are available.</p>';
    if (leaves.some(field => field.array)) $('#configFields').insertAdjacentHTML('beforeend', '<small id="config-array-help" class="muted">Edit list settings as JSON arrays, for example [2, 7, 30].</small>');
    document.querySelectorAll('[data-config-path]').forEach(input => {
      const updateDirty = () => {
        const current = input.type === 'checkbox' ? String(input.checked) : input.value;
        input.dataset.dirty = String(current !== input.dataset.originalValue);
      };
      input.addEventListener('input', updateDirty);
      input.addEventListener('change', updateDirty);
    });
    $('#configForm').addEventListener('submit', async event => {
      event.preventDefault();
      const button = $('#saveConfig'); button.disabled = true;
      try {
        const patch = {};
        document.querySelectorAll('[data-config-path][data-dirty="true"]').forEach(input => {
          const path = JSON.parse(input.dataset.configPath);
          let value = input.type === 'checkbox' ? input.checked : input.type === 'number' ? Number(input.value) : input.value;
          if (input.dataset.configType === 'array') value = JSON.parse(input.value);
          let cursor = patch;
          path.slice(0, -1).forEach(part => { cursor[part] ??= {}; cursor = cursor[part]; });
          cursor[path.at(-1)] = value;
        });
        if (!Object.keys(patch).length) { toast('No setting changes to save'); button.disabled = false; return; }
        const response = await api('/api/config', { config: patch });
        toast(response.message || 'Settings saved');
        await configuration();
      } catch (error) { toast(error.message); button.disabled = false; }
    });
    setProfile(data.active);
  } catch (error) { $('#profileInfo').innerHTML = errorCard(error); }
}

function configLeaves(config) {
  const excluded = new Set(['runtime', 'sources_runtime', 'source_profile']);
  const leaves = [];
  const visit = (value, path) => {
    if (path.some(part => excluded.has(String(part).toLowerCase()) || /api.?key|token|password|secret|credential|username/i.test(String(part)))) return;
    if (path.length === 2 && path[0] === 'profiles' && path[1] === 'default') return;
    if (Array.isArray(value)) { if (!JSON.stringify(value).includes('[redacted]')) leaves.push({ path, value, index: leaves.length, array: true }); return; }
    if (value && typeof value === 'object') { Object.entries(value).forEach(([key, child]) => visit(child, [...path, key])); return; }
    if (value === null || ['string', 'number', 'boolean'].includes(typeof value)) leaves.push({ path, value, index: leaves.length });
  };
  visit(config, []);
  return leaves;
}

function renderConfigField(field) {
  const label = esc(field.path.join(' · '));
  const path = esc(JSON.stringify(field.path));
  const original = field.array ? JSON.stringify(field.value) : String(field.value);
  let control;
  if (field.array) {
    control = `<input id="cfg-${field.index}" type="text" data-config-type="array" data-config-path="${path}" data-original-value="${esc(original)}" value="${esc(original)}" aria-describedby="config-array-help">`;
  } else if (typeof field.value === 'boolean') {
    control = `<input id="cfg-${field.index}" type="checkbox" data-config-path="${path}" data-original-value="${field.value}" ${field.value ? 'checked' : ''}>`;
  } else {
    control = `<input id="cfg-${field.index}" type="${typeof field.value === 'number' ? 'number' : 'text'}" data-config-path="${path}" data-original-value="${esc(original)}" value="${esc(original)}" ${typeof field.value === 'number' ? 'step="any"' : ''}>`;
  }
  return `<div class="config-field"><label for="cfg-${field.index}">${label}</label>${control}</div>`;
}

function system() {
  content.innerHTML = `<div class="grid">
    <article class="card"><h2>Connection check</h2><p class="muted">Run TIC’s existing local runtime check.</p><button class="button" id="check">Run check</button><div id="checkResult" aria-live="polite"></div></article>
    <article class="card two"><div class="card-head"><h2>Source health</h2><button class="button secondary" type="button" id="checkSources">${icon('activity')}Check sources now</button></div>
      <p class="muted" id="sourceSummary">Feed status recorded by each pipeline’s latest run.</p>
      <div id="sourceHealth" class="table-wrap" aria-live="polite"><p class="muted">Loading…</p></div></article>
  </div>`;
  $('#check').addEventListener('click', async event => {
    const button = event.currentTarget; button.disabled = true; $('#checkResult').innerHTML = '<p class="muted">Running system check…</p>';
    try {
      const response = await api('/api/system/check', {});
      if (typeof response.result === 'string') $('#checkResult').innerHTML = `<pre class="preview">${esc(response.result)}</pre>`;
      else jsonInto($('#checkResult'), response.result);
    }
    catch (error) { $('#checkResult').innerHTML = errorCard(error); }
    finally { button.disabled = false; }
  });
  $('#checkSources').addEventListener('click', async event => {
    const button = event.currentTarget;
    button.disabled = true;
    $('#sourceSummary').textContent = 'Checking every configured feed and API…';
    try {
      const sources = (await api('/api/sources/check', {})).sources || [];
      const failed = sources.filter(source => !source.ok).length;
      $('#sourceSummary').textContent = `Live check just now · ${sources.length - failed} of ${sources.length} sources reachable`;
      renderSourceTable(sources);
    } catch (error) { $('#sourceHealth').innerHTML = errorCard(error); }
    finally { if (button.isConnected) button.disabled = false; }
  });
  loadLatestSourceHealth();
}

async function loadLatestSourceHealth() {
  try {
    const pipelines = (await api('/api/sources/health')).pipelines || [];
    const rows = [];
    pipelines.forEach(pipeline => (pipeline.feeds || []).forEach(feed => rows.push({ ...feed, pipelines: [pipeline.category] })));
    const missing = pipelines.filter(pipeline => !pipeline.feeds).map(pipeline => categoryName(pipeline.category));
    if (!$('#sourceHealth')) return;
    if (!rows.length) {
      $('#sourceHealth').innerHTML = '<p class="muted">No run has recorded feed status yet. Run a collection, or check the sources now.</p>';
      return;
    }
    rows.sort((a, b) => Number(a.ok) - Number(b.ok));
    const failed = rows.filter(row => !row.ok).length;
    $('#sourceSummary').textContent = `Latest runs · ${rows.length - failed} of ${rows.length} feeds read${missing.length ? ` · no status yet for ${missing.join(', ')}` : ''}`;
    renderSourceTable(rows);
  } catch (error) { if ($('#sourceHealth')) $('#sourceHealth').innerHTML = errorCard(error); }
}

function renderSourceTable(rows) {
  const target = $('#sourceHealth');
  if (!target) return;
  const label = url => { try { const parsed = new URL(url); return `${parsed.hostname.replace(/^www\./, '')}${parsed.pathname.length > 1 ? parsed.pathname : ''}`; } catch { return url; } };
  target.innerHTML = `<table class="table"><thead><tr><th>Source</th><th>Used by</th><th>Status</th><th class="num">Items</th></tr></thead><tbody>${rows.map(row => `<tr>
      <td><span class="source-url" title="${esc(row.url)}">${esc(label(row.url))}</span></td>
      <td><span class="chips">${(row.pipelines || []).map(pipeline => `<span class="cat-name"><i class="cat-dot" data-cat="${esc(pipeline)}"></i>${esc(categoryName(pipeline))}</span>`).join('')}</span></td>
      <td>${row.ok ? '<span class="badge status-completed">OK</span>' : `<span class="badge status-failed">Failed</span><small class="source-error">${esc(row.error || 'unavailable')}</small>`}</td>
      <td class="num">${row.entries == null ? '—' : esc(row.entries)}</td></tr>`).join('')}</tbody></table>`;
}

show(location.hash.slice(1) || 'dashboard');
if (currentView !== 'dashboard') {
  // The dashboard loads these itself; other start pages still need the profile and sidebar.
  refreshSidebar();
  pollJobIndicators();
  api('/api/dashboard').then(data => { setResultsBaseDir(data.results_base_dir); setProfile(data.profile); }).catch(() => {});
}
