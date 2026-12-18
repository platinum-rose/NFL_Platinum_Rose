// node scripts/cfb-bets/test-cfb-book-prices.mjs — fixture tests for the BKR/BEO text parser (layouts are assumed; re-check on first live capture).
import assert from 'node:assert/strict';
import { parseBookText, num } from './cfb-book-prices.mjs';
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
console.log('cfb-book-prices parser: all fixture tests pass');
