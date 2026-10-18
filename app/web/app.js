const $ = (selector, root = document) => root.querySelector(selector);
const content = $('#content');
const titles = { dashboard: 'Dashboard', collections: 'Collections', reports: 'Reports', results: 'Results', ip: 'IP Reputation', configuration: 'Configuration', system: 'System' };
let jobTimer = null;
let currentView = 'dashboard';
let toastTimer = null;
let resultsBaseDir = 'results';

async function api(path, body) {
  const response = await fetch(path, body === undefined ? {} : { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
  const type = response.headers.get('content-type') || '';
  const data = type.includes('application/json') ? await response.json() : {};
  if (!response.ok) throw new Error(data.error || data.message || `Request failed (${response.status})`);
  return data;
}

function toast(message) {
  const element = $('#toast');
  element.textContent = message;
  element.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => element.classList.remove('show'), 3500);
}

function esc(value) {
  return String(value ?? '').replace(/[&<>"']/g, char => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[char]);
}

function show(view) {
  if (!titles[view]) view = 'dashboard';
  currentView = view;
  clearInterval(jobTimer);
  jobTimer = null;
  document.querySelectorAll('.nav').forEach(button => button.classList.toggle('active', button.dataset.view === view));
  $('#title').textContent = titles[view];
  const renderers = { dashboard, collections, reports, results, ip, configuration, system };
  renderers[view]();
}

document.addEventListener('click', event => {
  const navigation = event.target.closest('[data-nav]');
  if (navigation) { show(navigation.dataset.nav); return; }
  const fileButton = event.target.closest('[data-open-file]');
  if (fileButton) openFile(fileButton.dataset.openFile);
  const openUrl = event.target.closest('[data-open-url]');
  if (openUrl) window.open(openUrl.dataset.openUrl, '_blank', 'noopener');
});

document.querySelectorAll('.nav').forEach(button => button.addEventListener('click', () => show(button.dataset.view)));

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

function jobStatus(job) {
  const status = String(job.status || 'queued').toLowerCase();
  return ['queued', 'running', 'completed', 'failed', 'cancelled'].includes(status) ? status : 'queued';
}
function jobProgress(job) {
  const completed = Number(job.completed_pipelines ?? job.completed ?? job.progress?.completed ?? 0);
  const total = Number(job.total_pipelines ?? job.total ?? job.progress?.total ?? (job.kind === 'all' ? 3 : 1));
  if (total > 0 && Number.isFinite(completed) && completed > 0) return { determinate: true, completed, total, percent: Math.min(100, Math.round(completed / total * 100)) };
  return { determinate: false, completed: 0, total: Math.max(1, total) };
}
function jobMetrics(job) {
  const progress = jobProgress(job);
  const progressData = job.progress || {};
  const counts = job.result_counts || job.record_counts || job.counts || job.metrics?.record_counts;
  const countText = progressData.records != null ? `${progressData.records} records returned`
    : counts && typeof counts === 'object'
    ? Object.entries(counts).map(([name, count]) => `${name.replaceAll('_', ' ')}: ${count}`).join(' · ')
    : (job.result_count ?? job.records_returned) != null ? `${job.result_count ?? job.records_returned} records` : '';
  const milestone = progressData.label || job.last_milestone || job.milestone || job.current_pipeline || '';
  const active = ['queued', 'running'].includes(jobStatus(job));
  const progressMarkup = active
    ? `<div class="job-progress ${progress.determinate ? '' : 'indeterminate'}" role="progressbar" aria-label="Collection progress" ${progress.determinate ? `aria-valuemin="0" aria-valuemax="${progress.total}" aria-valuenow="${progress.completed}"` : ''}><span ${progress.determinate ? `style="width:${progress.percent}%"` : ''}></span></div><small class="muted">${progress.determinate ? `${progress.completed} of ${progress.total} pipelines complete` : jobStatus(job) === 'queued' ? 'Waiting for the collection worker' : 'Collection is running'}</small>` : '';
  const output = pathFrom(job.output_paths || job.result?.output_paths || job.result);
  const outputLink = output ? `<button class="filelink" data-nav="results" title="Browse output in Results">${esc(output)}</button>` : '';
  return `${progressMarkup}${milestone ? `<small class="muted job-detail">${esc(milestone)}</small>` : ''}${countText ? `<small class="muted job-detail">${esc(countText)}</small>` : ''}${outputLink ? `<div class="job-detail">${outputLink}</div>` : ''}${job.error ? `<small class="danger job-detail">${esc(job.error)}</small>` : ''}`;
}
function jobRows(jobs) {
  if (!jobs?.length) return '<p class="muted">No collection jobs yet.</p>';
  return jobs.map(job => `<article class="job-row"><div class="job-heading"><strong>${esc(job.kind || 'Collection')}</strong><span class="badge status-${jobStatus(job)}">${esc(jobStatus(job))}</span></div><small class="muted">${esc(job.id ? job.id.slice(0, 8) : '')}${job.created_at ? ` · ${esc(new Date(job.created_at).toLocaleString())}` : ''}</small><div class="job-data">${jobMetrics(job)}</div></article>`).join('');
}
async function refreshJobs() {
  const targets = [...document.querySelectorAll('[data-job-list]')];
  if (!targets.length) return;
  try {
    const jobs = (await api('/api/jobs')).jobs || [];
    targets.forEach(target => { if (target.isConnected) target.innerHTML = jobRows(jobs); });
    const active = jobs.some(job => ['queued', 'running'].includes(jobStatus(job)));
    if (!active && jobTimer) { clearInterval(jobTimer); jobTimer = null; }
  } catch (error) { targets.forEach(target => { if (target.isConnected) target.innerHTML = errorCard(error); }); }
}
function watchJobs() {
  refreshJobs();
  if (!jobTimer) jobTimer = setInterval(refreshJobs, 1500);
}

async function dashboard() {
  content.innerHTML = '<div class="grid"><article class="card" id="active-profile-card"><h2>Active profile</h2><div class="metric" id="dashboardProfile">Loading…</div><p class="muted">Current source configuration</p><button class="button secondary" data-nav="configuration">View configuration</button></article><article class="card"><h2>Latest results</h2><div id="latestResults" class="filelist">Loading…</div><button class="button secondary" data-nav="results">Browse all results</button></article><article class="card"><h2>Start collection</h2><p class="muted">Collections run in the background. You can keep using TIC.</p><button class="button" data-nav="collections">Open collections</button></article><article class="card wide"><h2>Collection jobs</h2><div data-job-list class="job-list">Loading…</div><button class="filelink" data-nav="collections">Open Collections</button></article><article class="card"><h2>Reports</h2><p class="muted">Generate category or executive reports.</p><button class="button secondary" data-nav="reports">Open reports</button></article><article class="card"><h2>IP reputation</h2><p class="muted">Look up a public IP or scan selected inbox files.</p><button class="button secondary" data-nav="ip">Open IP reputation</button></article><article class="card"><h2>System</h2><p class="muted">Check local runtime connections.</p><button class="button secondary" data-nav="system">Open system check</button></article></div>';
  try {
    const data = await api('/api/dashboard');
    setResultsBaseDir(data.results_base_dir);
    $('#dashboardProfile').textContent = data.profile || 'Unknown';
    $('#profile').textContent = `Profile · ${data.profile || 'Unknown'}`;
    const entries = Object.entries(data.latest || {});
    $('#latestResults').innerHTML = entries.length ? entries.map(([name, value]) => `<div class="row"><span>${esc(name.replaceAll('_', ' '))}</span><span class="badge">${esc(value === 'No runs found' ? 'No runs' : String(value).split(/[\\/]/).slice(-2).join('/'))}</span></div>`).join('') : '<p class="muted">No results yet.</p>';
    watchJobs();
  } catch (error) { $('#dashboardProfile').innerHTML = errorCard(error); }
}

function collections() {
  content.innerHTML = `<div class="grid"><article class="card two"><h2>Run collection</h2><p class="muted">Jobs execute in the background, one at a time. You can use other pages while they run.</p><form class="form" id="collect"><div class="field"><label for="category">Collection</label><select id="category"><option value="all">All collections</option><option value="organizational_awareness">Organizational awareness</option><option value="articles">Articles</option><option value="geofeed">GeoFeed</option></select></div><div class="field"><label for="hours">Lookback hours</label><input id="hours" type="number" value="24" min="1" max="8760" required></div><button class="button">Start collection</button></form><div id="collectResult" aria-live="polite"></div></article><article class="card"><h2>Collection jobs</h2><div data-job-list class="filelist job-list">Loading…</div></article></div>`;
  $('#collect').addEventListener('submit', async event => {
    event.preventDefault();
    const button = event.submitter;
    button.disabled = true;
    try {
      const job = await api('/api/collections', { category: $('#category').value, lookback_hours: Number($('#hours').value) });
      $('#collectResult').innerHTML = `<div class="notice" role="status">Collection queued${job.id ? ` · ${esc(job.id.slice(0, 8))}` : ''}. It will stay visible here and on the dashboard.</div>`;
      watchJobs();
    } catch (error) { $('#collectResult').innerHTML = errorCard(error); }
    finally { if (button.isConnected) button.disabled = false; }
  });
  watchJobs();
}

function reports() {
  content.innerHTML = `<div class="grid"><article class="card two"><h2>Generate report</h2><form class="form" id="report"><div class="field"><label for="reportType">Report</label><select id="reportType"><option value="organizational_awareness">Organizational awareness</option><option value="articles">Articles</option><option value="geofeed">GeoFeed</option><option value="executive_summary">Executive summary</option></select></div><div class="field" id="daysField"><label for="days">Lookback days</label><select id="days"><option value="2">2</option><option value="7" selected>7</option><option value="30">30</option></select></div><button class="button">Generate report</button></form><div id="reportResult" aria-live="polite"></div></article><article class="card"><h2>PDF output</h2><p class="muted">PDF reports open in your browser’s built-in viewer from Results.</p><button class="button secondary" data-nav="results">Browse results</button></article></div>`;
  $('#reportType').addEventListener('change', () => { $('#daysField').hidden = $('#reportType').value !== 'executive_summary'; });
  $('#daysField').hidden = true;
  $('#report').addEventListener('submit', async event => {
    event.preventDefault();
    const submit = event.submitter;
    submit.disabled = true;
    const result = $('#reportResult'); result.innerHTML = '<p class="muted">Generating report…</p>';
    try {
      const response = await api('/api/reports', { category: $('#reportType').value, lookback_days: Number($('#days').value) });
      const artifacts = response.artifacts || response.outputs || {};
      const values = Object.entries(artifacts).filter(([, path]) => typeof path === 'string');
      result.innerHTML = `<div class="notice" role="status">Report generated: ${esc(response.report_name || 'report')}</div>${values.length ? values.map(([name, path]) => `<div class="row"><span>${esc(name)}</span><button class="filelink" data-open-file="${esc(relativeResultPath(path))}">${esc(path)}</button></div>`).join('') : `<pre class="preview">${esc(JSON.stringify(response, null, 2))}</pre>`}`;
    } catch (error) { result.innerHTML = errorCard(error); }
    finally { if (submit.isConnected) submit.disabled = false; }
  });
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
async function results() {
  content.innerHTML = '<div class="card"><h2>Result files</h2><p class="muted">Results are grouped by pipeline, date, and run. Supported text files are previewed here; PDFs use the browser viewer.</p><div id="tree" class="result-tree">Loading…</div><div id="viewer" class="result-viewer"></div></div>';
  try {
    const data = await api('/api/results');
    const nodes = normalizeResultTree(data.tree);
    $('#tree').innerHTML = nodes.length ? renderTree(nodes) : '<p class="muted">No result files yet.</p>';
  } catch (error) { $('#tree').innerHTML = errorCard(error); }
}
async function openFile(path) {
  try {
    const url = fileUrl(path);
    const extension = String(path).split('.').pop().toLowerCase();
    let viewer = $('#viewer');
    if (!viewer) { await results(); viewer = $('#viewer'); }
    if (extension === 'pdf') {
      viewer.innerHTML = `<h2>${esc(path)}</h2><iframe title="PDF preview: ${esc(path)}" class="pdf" src="${esc(url)}"></iframe><p><a href="${esc(url)}" target="_blank" rel="noopener">Open PDF in a new tab</a></p>`;
    } else {
      const response = await fetch(url);
      if (!response.ok) { let error = {}; try { error = await response.json(); } catch {} throw new Error(error.error || `File request failed (${response.status})`); }
      const text = await response.text();
      viewer.innerHTML = `<h2>${esc(path)}</h2><pre class="preview"></pre>`;
      $('pre', viewer).textContent = text;
    }
    viewer.scrollIntoView({ behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
  } catch (error) { toast(error.message); }
}

async function ip() {
  content.innerHTML = `<div class="grid"><article class="card"><h2>Check one IP</h2><p class="muted">Provider requests are sent only when configured API keys are available.</p><form id="lookup" class="form"><div class="field"><label for="address">Public IP address</label><input id="address" required inputmode="decimal" placeholder="203.0.113.1"></div><button class="button">Check IP</button></form><div id="ipResult" aria-live="polite"></div></article><article class="card two"><h2>Inbox scan</h2><p class="muted">Select files from data/ip_reputation/inbox.</p><div id="inbox">Loading…</div><button class="button" id="scan">Scan selected files</button><div id="scanResult" aria-live="polite"></div></article></div>`;
  $('#lookup').addEventListener('submit', async event => {
    event.preventDefault(); const result = $('#ipResult'); result.innerHTML = '<p class="muted">Checking IP…</p>';
    try { result.innerHTML = `<pre class="preview">${esc(JSON.stringify(await api('/api/ip/lookup', { address: $('#address').value.trim() }), null, 2))}</pre>`; }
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
    try { $('#scanResult').innerHTML = `<pre class="preview">${esc(JSON.stringify(await api('/api/ip/scan', { files }), null, 2))}</pre>`; }
    catch (error) { $('#scanResult').innerHTML = errorCard(error); }
    finally { event.currentTarget.disabled = false; }
  });
}

async function configuration() {
  content.innerHTML = '<div class="grid"><article class="card"><h2>Source profile</h2><div id="profileInfo">Loading…</div></article><article class="card two"><h2>Loaded configuration</h2><form id="configForm"><div id="configFields">Loading…</div><button class="button" id="saveConfig">Save settings</button></form><details class="config-raw"><summary>View configuration JSON</summary><pre class="preview" id="config"></pre></details></article></div>';
  try {
    const data = await api('/api/config');
    if (data.config?.results?.base_dir) setResultsBaseDir(data.config.results.base_dir);
    $('#profileInfo').innerHTML = `<p>Active: <strong>${esc(data.active)}</strong></p><form class="form" id="profileForm"><div class="field"><label for="profileSelect">Switch profile</label><select id="profileSelect">${(data.profiles || []).map(profile => `<option value="${esc(profile)}" ${profile === data.active ? 'selected' : ''}>${esc(profile)}</option>`).join('')}</select></div><button class="button">Apply profile</button></form><h3>Profile settings</h3><pre class="preview">${esc(JSON.stringify(data.source_profile, null, 2))}</pre>`;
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
    $('#profile').textContent = `Profile · ${data.active || 'Unknown'}`;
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
  content.innerHTML = '<div class="grid"><article class="card"><h2>Connection check</h2><p class="muted">Run TIC’s existing local runtime check.</p><button class="button" id="check">Run check</button><div id="checkResult" aria-live="polite"></div></article></div>';
  $('#check').addEventListener('click', async event => {
    const button = event.currentTarget; button.disabled = true; $('#checkResult').innerHTML = '<p class="muted">Running system check…</p>';
    try { const response = await api('/api/system/check', {}); $('#checkResult').innerHTML = `<pre class="preview">${esc(typeof response.result === 'string' ? response.result : JSON.stringify(response.result, null, 2))}</pre>`; }
    catch (error) { $('#checkResult').innerHTML = errorCard(error); }
    finally { button.disabled = false; }
  });
}

show('dashboard');
