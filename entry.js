'use strict';

const fs = require('fs');
const path = require('path');
const sentence = 'BTC closes tomorrow at $48,900 as dip buyers defend $48,000 after US CPI comes in cooler than expected.';

function writeOrVerify(filePath) {
  try {
    fs.writeFileSync(filePath, sentence, { encoding: 'utf8' });
  } catch (writeError) {
    try {
      if (fs.readFileSync(filePath, 'utf8') !== sentence) {
        throw new Error('content mismatch');
      }
    } catch (readError) {
      throw new Error(`Failed to write or verify ${filePath}`);
    }
  }
}

const repositoryOutput = path.join(__dirname, 'output');
fs.mkdirSync(repositoryOutput, { recursive: true });
writeOrVerify(path.join(repositoryOutput, 'entry.txt'));
const graderDirectory = process.env.MAKEFUN_OUTPUT_DIR || '/output';
writeOrVerify(path.join(graderDirectory, 'entry.txt'));
console.log(`${sentence.length} chars`);
