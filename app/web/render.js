/* Rich renderers for result previews: Markdown documents and collapsible JSON trees.
   Everything is escaped before formatting is applied, and only http(s)/mailto/# links are emitted. */
(() => {
  const escapeHtml = value => String(value ?? '').replace(/[&<>"']/g, char => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[char]);
  const unescapeHtml = value => String(value).replace(/&(amp|lt|gt|quot|#39);/g, (_, name) => ({ amp: '&', lt: '<', gt: '>', quot: '"', '#39': "'" })[name]);
  const safeHref = url => {
    const raw = unescapeHtml(url).trim();
    return /^(https?:|mailto:|#)/i.test(raw) ? escapeHtml(raw) : null;
  };
  const slug = (text, used) => {
    const base = 'md-' + (unescapeHtml(text.replace(/<[^>]+>/g, '')).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') || 'section');
    let id = base, n = 2;
    while (used.has(id)) id = `${base}-${n++}`;
    used.add(id);
    return id;
  };

  /* ---------- Markdown ---------- */

  function inline(text, allowLinks = true) {
    const stash = [];
    const keep = html => `\u0000${stash.push(html) - 1}\u0000`;
    let out = escapeHtml(text);
    out = out.replace(/`([^`]+)`/g, (_, code) => keep(`<code>${code}</code>`));
    if (allowLinks) {
      out = out.replace(/\[([^\]]+)\]\(([^)\s]+)(?:\s+&quot;[^&]*&quot;)?\)/g, (match, label, url) => {
        const href = safeHref(url);
        return href ? keep(`<a href="${href}" target="_blank" rel="noopener noreferrer">${inline(unescapeHtml(label), false)}</a>`) : match;
      });
      out = out.replace(/\bhttps?:\/\/[^\s<>()]+[^\s<>().,;:!?'"]/g, url => keep(`<a href="${url}" target="_blank" rel="noopener noreferrer">${url}</a>`));
    }
    out = out
      .replace(/\*\*(?=\S)([\s\S]*?\S)\*\*/g, '<strong>$1</strong>')
      .replace(/(^|[^\w])__(?=\S)([\s\S]*?\S)__(?!\w)/g, '$1<strong>$2</strong>')
      .replace(/(^|[^*\w])\*(?=\S)([^*]*?\S)\*(?!\*)/g, '$1<em>$2</em>')
      .replace(/(^|[^\w])_(?=\S)([^_]*?\S)_(?!\w)/g, '$1<em>$2</em>')
      .replace(/~~(?=\S)([\s\S]*?\S)~~/g, '<del>$1</del>');
    return out.replace(/\u0000(\d+)\u0000/g, (_, index) => stash[Number(index)]);
  }

  const LIST_RE = /^(\s*)([-*+]|\d+[.)])\s+(.*)$/;
  const FENCE_RE = /^\s*(```|~~~)\s*([\w-]*)\s*$/;
  const HEADING_RE = /^(#{1,6})\s+(.*?)\s*#*\s*$/;
  const HR_RE = /^\s*([-*_])(\s*\1){2,}\s*$/;
  const TABLE_SEP_RE = /^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$/;
  const FACT_RE = /^\s*\*\*([^*]+?):\*\*\s*(.+)$/;
  const indentOf = whitespace => whitespace.replace(/\t/g, '    ').length;
  const splitRow = line => line.trim().replace(/^\||\|$/g, '').split(/(?<!\\)\|/).map(cell => cell.trim().replace(/\\\|/g, '|'));
  const startsBlock = (line, next) => FENCE_RE.test(line) || HEADING_RE.test(line) || HR_RE.test(line) || /^\s*>/.test(line) || LIST_RE.test(line) || (line.includes('|') && next !== undefined && TABLE_SEP_RE.test(next));

  function blocks(lines, ctx) {
    let html = '';
    let i = 0;
    while (i < lines.length) {
      const line = lines[i];
      if (!line.trim()) { i++; continue; }

      const fence = line.match(FENCE_RE);
      if (fence) {
        const body = [];
        i++;
        while (i < lines.length && !new RegExp(`^\\s*${fence[1]}\\s*$`).test(lines[i])) body.push(lines[i++]);
        i++;
        html += `<pre class="md-code"><code${fence[2] ? ` data-lang="${escapeHtml(fence[2])}"` : ''}>${escapeHtml(body.join('\n'))}</code></pre>`;
        continue;
      }

      const heading = line.match(HEADING_RE);
      if (heading) {
        const level = heading[1].length;
        const content = inline(heading[2]);
        const id = slug(content, ctx.ids);
        if (level <= 3) ctx.headings.push({ level, id, html: content });
        html += `<h${level} id="${id}">${content}</h${level}>`;
        i++;
        continue;
      }

      if (HR_RE.test(line)) { html += '<hr>'; i++; continue; }

      if (line.includes('|') && TABLE_SEP_RE.test(lines[i + 1] || '')) {
        const head = splitRow(line);
        const align = splitRow(lines[i + 1]).map(cell => cell.startsWith(':') && cell.endsWith(':') ? 'center' : cell.endsWith(':') ? 'right' : '');
        const cellAttr = index => align[index] ? ` class="align-${align[index]}"` : '';
        i += 2;
        const rows = [];
        while (i < lines.length && lines[i].trim() && lines[i].includes('|')) rows.push(splitRow(lines[i++]));
        html += `<div class="md-table-wrap"><table><thead><tr>${head.map((cell, index) => `<th${cellAttr(index)}>${inline(cell)}</th>`).join('')}</tr></thead><tbody>${rows.map(row => `<tr>${head.map((_, index) => `<td${cellAttr(index)}>${inline(row[index] ?? '')}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
        continue;
      }

      if (/^\s*>/.test(line)) {
        const quoted = [];
        while (i < lines.length && /^\s*>/.test(lines[i])) quoted.push(lines[i++].replace(/^\s*>\s?/, ''));
        html += `<blockquote>${blocks(quoted, ctx)}</blockquote>`;
        continue;
      }

      if (LIST_RE.test(line)) {
        const items = [];
        while (i < lines.length) {
          const match = lines[i].match(LIST_RE);
          if (match) { items.push({ indent: indentOf(match[1]), ordered: /\d/.test(match[2]), text: match[3] }); i++; continue; }
          if (lines[i].trim() && /^\s+/.test(lines[i]) && items.length) { items.at(-1).text += ' ' + lines[i].trim(); i++; continue; }
          if (!lines[i].trim() && LIST_RE.test(lines[i + 1] || '') && indentOf(lines[i + 1].match(LIST_RE)[1]) > 0) { i++; continue; }
          break;
        }
        html += renderList(items);
        continue;
      }

      const paragraph = [];
      while (i < lines.length && lines[i].trim() && !(paragraph.length && startsBlock(lines[i], lines[i + 1]))) paragraph.push(lines[i++]);
      if (paragraph.length >= 2 && paragraph.every(item => FACT_RE.test(item))) {
        html += `<dl class="md-facts">${paragraph.map(item => { const [, key, value] = item.match(FACT_RE); return `<div><dt>${inline(key)}</dt><dd>${inline(value)}</dd></div>`; }).join('')}</dl>`;
      } else {
        html += `<p>${paragraph.map(item => inline(item.trim())).join('<br>')}</p>`;
      }
    }
    return html;
  }

  function renderList(items) {
    let html = '';
    const stack = [];
    for (const item of items) {
      while (stack.length && item.indent < stack.at(-1).indent) html += `</li></${stack.pop().tag}>`;
      if (!stack.length || item.indent > stack.at(-1).indent) {
        const tag = item.ordered ? 'ol' : 'ul';
        html += `<${tag}>`;
        stack.push({ indent: item.indent, tag });
      } else {
        html += '</li>';
      }
      const task = item.text.match(/^\[([ xX])\]\s+(.*)$/);
      html += task ? `<li class="md-task"><input type="checkbox" disabled ${task[1] !== ' ' ? 'checked' : ''}> ${inline(task[2])}` : `<li>${inline(item.text)}`;
    }
    while (stack.length) html += `</li></${stack.pop().tag}>`;
    return html;
  }

  const SEVERITY = /\b(CRITICAL|HIGH|MEDIUM|MODERATE|LOW|NONE|UNKNOWN)\b/i;
  function decorate(html) {
    return html
      // Severity / risk / priority values become colored pills.
      .replace(/(<strong>[^<]*(?:Severity|Risk|Priority)[^<]*:?<\/strong>:?\s*)([A-Za-z]+)(?=\s*(?:<|$|\())/g, (match, label, value) =>
        SEVERITY.test(value) ? `${label}<span class="sev sev-${value.toLowerCase()}">${value.toUpperCase()}</span>` : match)
      // CVSS scores get a severity-banded chip.
      .replace(/(<strong>[^<]*CVSS[^<]*:?<\/strong>:?\s*)(\d+(?:\.\d+)?)(?=\s*(?:<|$))/gi, (_, label, score) => {
        const value = Number(score);
        const band = value >= 9 ? 'critical' : value >= 7 ? 'high' : value >= 4 ? 'medium' : value > 0 ? 'low' : 'none';
        return `${label}<span class="sev sev-${band} sev-score">${score}</span>`;
      })
      // Yes/No facts become check pills.
      .replace(/(:?<\/strong>:?\s*)(Yes|No)(?=\s*(?:<|$))/g, (_, label, value) => `${label}<span class="flag flag-${value.toLowerCase()}">${value}</span>`)
      // Trailing (New)/(Modified) markers on headings become tags.
      .replace(/\s*\((New|Modified|Updated)\)(\s*<\/h[1-6]>)/g, (_, tag, close) => ` <span class="md-tag md-tag-${tag.toLowerCase()}">${tag}</span>${close}`);
  }

  function renderMarkdown(source) {
    const ctx = { ids: new Set(), headings: [] };
    // [[PAGE_BREAK]] is a PDF-export marker; on screen the section headings already separate entries.
    const lines = String(source ?? '').replace(/\r\n?/g, '\n').split('\n').filter(line => line.trim() !== '[[PAGE_BREAK]]');
    const body = decorate(blocks(lines, ctx));
    const sections = ctx.headings.filter(item => item.level === 2);
    const toc = sections.length >= 3
      ? `<nav class="md-toc" aria-label="Report sections"><p class="md-toc-title">Sections <small>${sections.length}</small></p><ol>${sections.map(item => `<li><a href="#${item.id}" data-md-anchor="${item.id}">${item.html.replace(/<a\b[^>]*>|<\/a>/g, '')}</a></li>`).join('')}</ol></nav>`
      : '';
    return `<div class="md-doc ${toc ? 'has-toc' : ''}">${toc}<article class="md-body">${body}</article></div>`;
  }

  /* ---------- JSON ---------- */

  const PREVIEW_KEYS = ['id', 'title', 'name', 'cve', 'ip', 'address', 'url', 'category', 'status'];
  function previewOf(value) {
    if (!value || typeof value !== 'object' || Array.isArray(value)) return '';
    for (const key of PREVIEW_KEYS) if (typeof value[key] === 'string' || typeof value[key] === 'number') return String(value[key]);
    for (const child of Object.values(value)) {
      if (child && typeof child === 'object' && !Array.isArray(child)) {
        for (const key of PREVIEW_KEYS) if (typeof child[key] === 'string') return child[key];
      }
    }
    return '';
  }
  const el = (tag, className, text) => { const node = document.createElement(tag); if (className) node.className = className; if (text !== undefined) node.textContent = text; return node; };

  function primitive(value) {
    if (value === null) return el('span', 'jv-null', 'null');
    if (typeof value === 'boolean') return el('span', 'jv-bool', String(value));
    if (typeof value === 'number') return el('span', 'jv-num', String(value));
    const text = String(value);
    if (/^https?:\/\/\S+$/i.test(text)) {
      const link = el('a', 'jv-str jv-link', `"${text}"`);
      link.href = text; link.target = '_blank'; link.rel = 'noopener noreferrer';
      return link;
    }
    return el('span', 'jv-str', `"${text}"`);
  }

  function keyLabel(key, isIndex) {
    const label = el('span', isIndex ? 'jv-index' : 'jv-key', isIndex ? String(key) : `"${key}"`);
    const frag = document.createDocumentFragment();
    frag.append(label, el('span', 'jv-punct', ': '));
    return frag;
  }

  function node(key, value, depth, openDepth, isIndex = false) {
    const isContainer = value !== null && typeof value === 'object';
    if (!isContainer) {
      const row = el('div', 'jv-row');
      if (key !== null) row.append(keyLabel(key, isIndex));
      row.append(primitive(value));
      return row;
    }
    const isArray = Array.isArray(value);
    const entries = isArray ? value.map((item, index) => [index, item]) : Object.entries(value);
    const details = el('details', 'jv-node');
    const summary = el('summary', 'jv-row');
    if (key !== null) summary.append(keyLabel(key, isIndex));
    summary.append(el('span', 'jv-punct', isArray ? '[' : '{'));
    summary.append(el('span', 'jv-meta', isArray ? `${entries.length} item${entries.length === 1 ? '' : 's'}` : `${entries.length} key${entries.length === 1 ? '' : 's'}`));
    const preview = previewOf(value);
    if (preview) summary.append(el('span', 'jv-preview', preview));
    summary.append(el('span', 'jv-punct jv-close-inline', isArray ? ']' : '}'));
    details.append(summary);
    let rendered = false;
    const fill = () => {
      if (rendered) return;
      rendered = true;
      const children = el('div', 'jv-children');
      entries.forEach(([childKey, child]) => children.append(node(childKey, child, depth + 1, openDepth, isArray)));
      details.append(children, el('div', 'jv-punct jv-close', isArray ? ']' : '}'));
    };
    details.addEventListener('toggle', () => { if (details.open) fill(); });
    if (depth < openDepth && entries.length) { fill(); details.open = true; }
    if (!entries.length) details.classList.add('jv-empty');
    return details;
  }

  function setAll(root, open) {
    // Opening renders lazily, so repeat until no closed nodes remain (bounded for very deep data).
    for (let pass = 0; pass < 64; pass++) {
      const targets = [...root.querySelectorAll(open ? 'details.jv-node:not([open]):not(.jv-empty)' : 'details.jv-node[open]')];
      if (!targets.length) return;
      targets.forEach(item => { item.open = open; if (open) item.dispatchEvent(new Event('toggle')); });
      if (!open) return;
    }
  }

  function mountJson(container, value, { openDepth = 2 } = {}) {
    container.replaceChildren();
    const toolbar = el('div', 'jv-toolbar');
    const expand = el('button', 'chip-button', 'Expand all');
    const collapse = el('button', 'chip-button', 'Collapse all');
    expand.type = collapse.type = 'button';
    toolbar.append(expand, collapse);
    const tree = el('div', 'jv-tree');
    tree.append(node(null, value, 0, openDepth));
    expand.addEventListener('click', () => setAll(tree, true));
    collapse.addEventListener('click', () => setAll(tree, false));
    container.append(toolbar, tree);
    return container;
  }

  window.TICRender = { renderMarkdown, mountJson, escapeHtml };
})();
