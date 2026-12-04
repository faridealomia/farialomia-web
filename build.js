const fs = require('fs');
const path = require('path');

function parseFrontmatter(text) {
  const match = text.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!match) return {};
  const lines = match[1].split(/\r?\n/);
  const result = {};
  let currentKey = null;

  lines.forEach(line => {
    if (!line.trim()) return;
    if (line.match(/^\s+/)) {
      if (currentKey) {
        result[currentKey] = (result[currentKey] || '') + ' ' + line.trim();
      }
    } else {
      const colonIdx = line.indexOf(':');
      if (colonIdx > -1) {
        currentKey = line.slice(0, colonIdx).trim();
        let val = line.slice(colonIdx + 1).trim();
        if ((val.startsWith('"') && val.endsWith('"')) || (val.startsWith("'") && val.endsWith("'"))) {
          val = val.slice(1, -1);
        }
        result[currentKey] = val;
      }
    }
  });
  return result;
}

function generateCollectionManifest(collectionPath, outputFile) {
  const dir = path.join(__dirname, collectionPath);
  if (!fs.existsSync(dir)) return;
  const files = fs.readdirSync(dir).filter(f => f.endsWith('.md'));
  const items = [];

  files.forEach(file => {
    const content = fs.readFileSync(path.join(dir, file), 'utf8');
    const data = parseFrontmatter(content);
    if (data.title) {
      items.push(data);
    }
  });

  const outDir = path.dirname(path.join(__dirname, outputFile));
  if (!fs.existsSync(outDir)) {
    fs.mkdirSync(outDir, { recursive: true });
  }

  fs.writeFileSync(path.join(__dirname, outputFile), JSON.stringify(items, null, 2));
  console.log(`Manifest generado en ${outputFile} con ${items.length} elemento(s).`);
}

generateCollectionManifest('content/recursos', 'content/recursos/index.json');
generateCollectionManifest('content/portafolio', 'content/portafolio/index.json');
generateCollectionManifest('content/testimonios', 'content/testimonios/index.json');
