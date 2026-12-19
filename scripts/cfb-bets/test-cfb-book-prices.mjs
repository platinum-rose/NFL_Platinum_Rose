// node scripts/cfb-bets/test-cfb-book-prices.mjs — fixture tests for the BKR/BEO text parser (layouts are assumed; re-check on first live capture).
import assert from 'node:assert/strict';
import { parseBookText, parseBkrBoard, num } from './cfb-book-prices.mjs';
const team = (name, display, short, keys) => ({ name, display, short, keys });
const games = [
  { espn_id: '1', home: team('Florida Atlantic', 'Florida Atlantic Owls', 'FAU', ['floridaatlantic', 'fau']), away: team('UConn', 'UConn Huskies', 'UConn', ['uconn', 'huskies']) },
  { espn_id: '2', home: team('Miami', 'Miami Hurricanes', 'Miami', ['miami', 'hurricanes']), away: team('Texas Tech', 'Texas Tech Red Raiders', 'Texas Tech', ['texastech', 'redraiders']) },
];
assert.equal(num('+1½'), 1.5); assert.equal(num('-8½'), -8.5); assert.equal(num('PK'), 0); assert.equal(num('o69½'), 69.5); assert.equal(num('-½'), -0.5);
// Layout A: one token per line, ½ glyphs, rotation numbers (Bookmaker-style).
const A = `NCAA FOOTBALL - BOWLS\n301 UConn\n-1½\n-110\no69½\n-110\n-120\n302 Florida Atlantic\n+1½\n-110\nu69½\n-110\n+100\n\n305 Texas Tech\n+8½\n-108\no61½\n-110\n+260\n306 Miami\n-8½\n-112\nu61½\n-110\n-330\n`;
const a = parseBookText(A, games);
assert.deepEqual([a['1'].away.spread, a['1'].away.spread_px, a['1'].away.ml], [-1.5, -110, -120]);
assert.deepEqual([a['1'].home.spread, a['1'].home.ml, a['1'].total, a['1'].over_px, a['1'].under_px], [1.5, 100, 69.5, -110, -110]);
assert.deepEqual([a['2'].away.spread, a['2'].away.spread_px, a['2'].home.spread, a['2'].home.ml, a['2'].total], [8.5, -108, -8.5, -330, 61.5]);
// Layout B: inline rows, decimals, "O 61.5" split tokens (BetOnline-style).
const B = `College Football\nTexas Tech Red Raiders +8.5 -110 O 61.5 -110 +265\nMiami Hurricanes -8.5 -110 U 61.5 -110 -335\n`;
const b = parseBookText(B, games);
assert.deepEqual([b['2'].away.spread, b['2'].away.ml, b['2'].home.spread, b['2'].home.ml, b['2'].total, b['2'].under_px], [8.5, 265, -8.5, -335, 61.5, -110]);
assert.equal(b['1'], undefined);
// Layout C: real Bookmaker board (2026-12-18 capture): names first, then ML/ML/Ov/Un/spread/spread; live rows carry scores.
const C = `Dec 18\nLIVE\n2nd Quarter\n+17 Props\nMiami\n21\nTexas Tech\n7\n+16\n-281\n+215\nOv 58\n-122\nUn 58\n-105\n-7\n+100\n+7\n-127\nDec 21\nUConn\nFlorida Atlantic\n+12\n-120\n+100\nOv 69.5\n-110\nUn 69.5\n-110\n-1.5\n-110\n+1.5\n-110\n`;
const c = parseBkrBoard(C, games);
assert.deepEqual([c['2'].home.spread, c['2'].home.spread_px, c['2'].away.spread, c['2'].away.ml, c['2'].total, c['2'].live], [-7, 100, 7, 215, 58, true]);
assert.deepEqual([c['1'].away.spread, c['1'].home.spread, c['1'].home.ml, c['1'].over_px, c['1'].total, c['1'].live], [-1.5, 1.5, 100, -110, 69.5, false]);
console.log('cfb-book-prices parser: all fixture tests pass');
