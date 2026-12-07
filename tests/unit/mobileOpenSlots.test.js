import { readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';

const source = readFileSync(new URL('../../scripts/generate-live-tracker-mobile.mjs', import.meta.url), 'utf8');
const gradeSource = source.slice(source.indexOf('async function gradeLeg('), source.indexOf('\nconst legTeams'));
const summarySource = source.slice(source.indexOf('function summarizeTicket('), source.indexOf('// ---------- page'));
const gradeLeg = new Function(`return (${gradeSource.trim()})`)();
const summarizeTicket = new Function(`return (${summarySource.trim()})`)();

describe('mobile open parlay spots', () => {
  it.each([{ market: 'open_slot' }, { status: 'OPEN' }])('keeps an unfilled spot open without an ESPN event', async (spot) => {
    expect(await gradeLeg(spot, [])).toMatchObject({ status: 'OPEN', locked: false });
  });

  it('keeps a ticket pending after all fixed legs win', async () => {
    const open = await gradeLeg({ market: 'open_slot', status: 'OPEN' }, []);
    const summary = summarizeTicket({}, [{ status: 'WON' }, open, open]);
    expect(summary).toMatchObject({ state: 'open', counts: { WON: 1, OPEN: 2, CHECK: 0 } });
  });

  it('keeps a lost fixed leg decisive even when slots are open', () => {
    const summary = summarizeTicket({}, [{ status: 'LOST' }, { status: 'OPEN' }]);
    expect(summary).toMatchObject({ state: 'burnt', counts: { LOST: 1, OPEN: 1 } });
  });
});
