#!/usr/bin/env node

/**
 * Backend startup script
 * 1. Compiles TypeScript
 * 2. Starts Express server
 */

const { spawn } = require('child_process');
const path = require('path');

const baseDir = __dirname;

console.log('🚀 Starting Vehicle API...\n');
console.log('📦 Compiling TypeScript...');

// Compile
const tsc = spawn('node', [
  path.join(baseDir, 'node_modules/typescript/bin/tsc')
], {
  cwd: baseDir,
  stdio: 'inherit'
});

tsc.on('close', (code) => {
  if (code !== 0) {
    console.error('❌ Compilation failed');
    process.exit(1);
  }
  
  console.log('\n✅ Compilation done\n');
  console.log('🔥 Starting server on http://127.0.0.1:5000\n');
  
  // Start server
  spawn('node', [
    path.join(baseDir, 'build/index.js')
  ], {
    cwd: baseDir,
    stdio: 'inherit'
  });
});

