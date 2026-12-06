// Menormalkan teks soal/pembahasan sebelum dirender react-markdown + KaTeX.
// Ekspresi LaTeX yang lupa dibungkus $ ... $ (mis. opsi "f^{-1}(x) = \dfrac{x-3}{2}")
// dibungkus otomatis agar tampil sebagai rumus, bukan kode mentah.

const MATH_WORDS = new Set([
  "sin", "cos", "tan", "sec", "csc", "cot", "arcsin", "arccos", "arctan",
  "sinh", "cosh", "tanh", "log", "ln", "exp", "lim", "det", "tr", "rank",
  "dim", "ker", "span", "max", "min", "sup", "inf", "mod", "gcd", "lcm",
  "var", "cov", "sd", "se", "df", "ss", "ms", "f", "t", "z", "x", "y",
]);

const STOPWORDS = new Set([
  "adalah", "akan", "antara", "atau", "bahwa", "berapa", "berikut", "besar",
  "cari", "dalam", "dan", "dari", "dengan", "diketahui", "ditanya", "dua",
  "empat", "hitung", "ini", "itu", "jika", "juga", "karena", "kecil", "kurang",
  "lebih", "maka", "misalkan", "nilai", "oleh", "pada", "sebagai", "sebesar",
  "sehingga", "setiap", "suatu", "tentukan", "terhadap", "tidak", "tiga",
  "untuk", "yang",
]);

function hasStrongTrigger(token: string): boolean {
  if (/\\[a-zA-Z]/.test(token)) return true;
  if (/\^\{?[A-Za-z0-9+\-]/.test(token)) return true;
  if (/^[A-Za-z]_\{?[A-Za-z0-9]/.test(token)) return true;
  if (/\}_\{?[A-Za-z0-9]/.test(token)) return true;
  if (/[A-Za-z0-9]\^\{?[A-Za-z0-9+\-]/.test(token)) return true;
  return false;
}

function isMathToken(token: string): boolean {
  if (!token) return false;
  if (/\\[a-zA-Z]/.test(token)) return true;
  const bare = token.replace(/^[("'`]+|[)"'`,.;:!?]+$/g, "");
  if (!bare) return false;
  if (STOPWORDS.has(bare.toLowerCase())) return false;
  if (/^[A-Za-z]$/.test(bare)) return true;
  if (/^\d+(?:[.,]\d+)?%?$/.test(bare)) return true;
  if (/^[=+\-*/<>≤≥≠≈±×÷→←↔|()[\]{}.,:;!'^_]+$/.test(bare)) return true;
  if (MATH_WORDS.has(bare.toLowerCase())) return true;
  if (/^[A-Za-z0-9()[\]{}=+\-*/<>|.,:;!'^_]+$/.test(bare) && /[\d^_()[\]{}=<>]/.test(bare)) return true;
  return false;
}

function wrapPlainSegment(segment: string): string {
  return segment.split("\n").map((line) => {
    const parts = line.split(/(\s+)/);
    let out = "";
    let group: string[] = [];
    let groupStrong = false;

    const flush = () => {
      if (!group.length) return;
      const text = group.join("");
      if (groupStrong) {
        const leadSpace = text.match(/^\s+/)?.[0] ?? "";
        const trailSpace = text.match(/\s+$/)?.[0] ?? "";
        const trimmed = text.trim();
        const trailing = trimmed.match(/[.,;:!?]+$/)?.[0] ?? "";
        const core = trailing ? trimmed.slice(0, -trailing.length) : trimmed;
        out += core ? `${leadSpace}$${core}$${trailing}${trailSpace}` : text;
      } else {
        out += text;
      }
      group = [];
      groupStrong = false;
    };

    for (const part of parts) {
      if (/^\s+$/.test(part)) {
        if (group.length) group.push(part);
        else out += part;
        continue;
      }
      if (part === "|") {
        flush();
        out += part;
        continue;
      }
      if (isMathToken(part)) {
        group.push(part);
        if (hasStrongTrigger(part)) groupStrong = true;
      } else {
        flush();
        out += part;
      }
    }
    flush();
    return out;
  }).join("\n");
}

export function normalizeMathText(text: string): string {
  if (!text) return text;
  const converted = text
    .replace(/\\\[([\s\S]*?)\\\]/g, (_m, inner: string) => `$$${inner}$$`)
    .replace(/\\\(([\s\S]*?)\\\)/g, (_m, inner: string) => `$${inner}$`);

  const protectedPattern = /(\$\$[\s\S]*?\$\$|\$[^$\n]*\$|`[^`\n]*`|\\begin\{[a-zA-Z*]+\}[\s\S]*?\\end\{[a-zA-Z*]+\})/g;
  let result = "";
  let lastIndex = 0;
  for (const match of converted.matchAll(protectedPattern)) {
    const index = match.index ?? 0;
    result += wrapPlainSegment(converted.slice(lastIndex, index));
    const chunk = match[0];
    result += chunk.startsWith("\\begin") ? `$$${chunk}$$` : chunk;
    lastIndex = index + chunk.length;
  }
  result += wrapPlainSegment(converted.slice(lastIndex));
  return result;
}
