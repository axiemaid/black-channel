const express = require('express');
const path = require('path');
const fs = require('fs');
const multer = require('multer');

const app = express();
const PORT = 3064;
const ROOT = __dirname;
const OUTPUT = path.join(ROOT, 'output');
const INBOX = path.join(ROOT, 'inbox');
fs.mkdirSync(OUTPUT, { recursive: true });
fs.mkdirSync(INBOX, { recursive: true });

app.use(express.static(path.join(ROOT, 'static')));
app.use('/img', express.static(OUTPUT));
const upload = multer({ dest: INBOX });

app.post('/api/extract', upload.single('image'), (req, res) => {
  if (!req.file) return res.json({ error: 'No file' });
  const name = req.file.filename;
  const inPath = req.file.path;
  const outPath = path.join(OUTPUT, name + '-black.png');

  const { exec } = require('child_process');
  exec(`python3 black.py "${inPath}" -o "${outPath}"`, { cwd: ROOT, timeout: 30000 }, (err, stdout, stderr) => {
    if (err) return res.json({ error: err.message, output: stdout });
    res.json({
      output: stdout,
      blackUrl: `/img/${name}-black.png`,
    });
  });
});

app.listen(PORT, () => console.log(`Black Channel: http://localhost:${PORT}`));
