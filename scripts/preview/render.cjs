const escapeHtml = (value) => String(value).replace(/[&<>"']/g, (character) => ({
  '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;',
})[character]);

const symbols = { mu: 'μ', sigma: 'σ', approx: '≈', cdots: '⋯', ldots: '…', ge: '≥', sum: '∑' };

function mathExpression(source) {
  let index = 0;
  const row = (markup) => '<mrow>' + markup + '</mrow>';
  function whitespace() {
    while (/\s/.test(source[index] ?? '')) index++;
  }
  function atom() {
    whitespace();
    const character = source[index++];
    if (character === '{') {
      const group = sequence(true);
      if (source[index++] !== '}') throw new Error('Invalid math group: ' + source);
      return row(group);
    }
    if (character === '\\') {
      const name = source.slice(index).match(/^[A-Za-z]+/)?.[0] || source[index++];
      if (name && /^[A-Za-z]+$/.test(name)) index += name.length;
      if (name === 'frac') return '<mfrac>' + atom() + atom() + '</mfrac>';
      if (name === 'sqrt') return '<msqrt>' + atom() + '</msqrt>';
      if (name === 'bar') return '<mover accent="true">' + atom() + '<mo>¯</mo></mover>';
      if (name === 'boxed') return '<menclose notation="box">' + atom() + '</menclose>';
      if (name === 'left' || name === 'right') return atom();
      if (name === 'text' || name === 'operatorname') {
        whitespace();
        const content = source.slice(index).match(/^\{([^{}]*)\}/);
        if (!content) throw new Error('Invalid math text: ' + source);
        index += content[0].length;
        return '<mtext>' + escapeHtml(content[1]) + '</mtext>';
      }
      if (name === 'quad') return '<mspace width="1em"/>';
      if (name === '%') return '<mo>%</mo>';
      if (name === 'Phi') return '<mi>Φ</mi>';
      if (symbols[name]) return (name === 'mu' || name === 'sigma')
        ? '<mi>' + symbols[name] + '</mi>' : '<mo>' + symbols[name] + '</mo>';
      throw new Error('Unsupported math command: ' + name + ' in ' + source);
    }
    if (character === undefined) throw new Error('Incomplete formula: ' + source);
    const tag = /[0-9]/.test(character) ? 'mn' : /[A-Za-z]/.test(character) ? 'mi' : 'mo';
    return '<' + tag + '>' + escapeHtml(character === '-' ? '−' : character) + '</' + tag + '>';
  }
  function sequence(group = false) {
    let result = '';
    whitespace();
    while (index < source.length && (!group || source[index] !== '}')) {
      const base = atom();
      whitespace();
      let sub;
      let sup;
      while (source[index] === '_' || source[index] === '^') {
        if (source[index++] === '_') sub = atom();
        else sup = atom();
        whitespace();
      }
      result += sub && sup ? '<msubsup>' + base + sub + sup + '</msubsup>'
        : sub ? '<msub>' + base + sub + '</msub>'
        : sup ? '<msup>' + base + sup + '</msup>' : base;
    }
    return result;
  }
  return sequence();
}

function math(source, display = false) {
  const aligned = source.trim().match(/^\\begin\{aligned\}([\s\S]+)\\end\{aligned\}$/);
  const content = aligned
    ? '<mtable columnalign="right left left">' + aligned[1].trim().split(/\\\\(?:\[\d+pt\])?/).filter((line) => line.trim()).map((line) => {
        const columns = line.trim().split(/&&|&/);
        return '<mtr>' + columns.map((column) => '<mtd>' + mathExpression(column) + '</mtd>').join('') + '</mtr>';
      }).join('') + '</mtable>'
    : mathExpression(source);
  const markup = '<math display="' + (display ? 'block' : 'inline') + '"><semantics><mrow>' + content
    + '</mrow><annotation encoding="application/x-tex">' + escapeHtml(source) + '</annotation></semantics></math>';
  return display ? '<div class="formula-scroll">' + markup + '</div>' : markup;
}

function inline(source) {
  const tokens = /\$([^$]+)\$|\*\*([^*]+)\*\*|\*([^*]+)\*/g;
  let result = '';
  let cursor = 0;
  for (const match of source.matchAll(tokens)) {
    result += escapeHtml(source.slice(cursor, match.index));
    result += match[1] ? math(match[1]) : match[2] ? '<strong>' + inline(match[2]) + '</strong>' : '<em>' + inline(match[3]) + '</em>';
    cursor = match.index + match[0].length;
  }
  return result + escapeHtml(source.slice(cursor));
}

function blocks(source) {
  return source.trim().split(/(\$\$[\s\S]*?\$\$)/).flatMap((part) => {
    if (!part.trim()) return [];
    if (part.startsWith('$$')) return math(part.slice(2, -2), true);
    return part.trim().split(/\n\s*\n/).map((block) => {
      if (block.startsWith('### ')) {
        const title = block.slice(4);
        const id = title.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
        return '<h3 id="' + id + '">' + inline(title) + '</h3>';
      }
      const lines = block.split('\n');
      if (lines[0].startsWith('|') && /^\|\s*:?-{3,}/.test(lines[1] ?? '')) {
        const renderRow = (line, header) => '<tr>' + line.slice(1, -1).split('|').map((cell, index) => {
          const tag = header || index === 0 ? 'th' : 'td';
          const scope = header ? ' scope="col"' : index === 0 ? ' scope="row"' : '';
          return '<' + tag + scope + '>' + inline(cell.trim()) + '</' + tag + '>';
        }).join('') + '</tr>';
        return '<div class="formula-scroll" tabindex="0"><table><thead>' + renderRow(lines[0], true)
          + '</thead><tbody>' + lines.slice(2).map((line) => renderRow(line, false)).join('') + '</tbody></table></div>';
      }
      const list = block.match(/^(-|\d+\.) /);
      if (list) {
        const type = list[1] === '-' ? 'ul' : 'ol';
        const items = block.split(/\n(?=(?:-|\d+\.) )/);
        return '<' + type + '>' + items.map((item) => '<li>' + inline(item.replace(/^(-|\d+\.) /, '')) + '</li>').join('') + '</' + type + '>';
      }
      return '<p>' + inline(block.replace(/\n/g, ' ')) + '</p>';
    });
  }).join('\n');
}

module.exports = { escapeHtml, inline, blocks };
