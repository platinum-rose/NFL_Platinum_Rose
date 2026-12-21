import { describe, it, expect } from 'vitest';
import { decode, validate, compareRows, teamAbbr } from '../../scripts/props/dkp-public-lines.mjs';

const team = (name, venueRole) => ({ name, venueRole, type: 'Team' });
const sel = (marketId, outcomeType, odds, points) => ({ id: `${marketId}-${outcomeType}`, marketId, outcomeType, points, displayOdds: { american: odds, percentage: '50%' } });
const feed = () => ({
  events: [{ id: '1', name: 'LA Rams @ SEA Seahawks', seoIdentifier: 'x', status: 'NOT_STARTED', startEventDate: '2026-12-26T01:15:00.0000000Z',
    participants: [team('SEA Seahawks', 'Home'), team('LA Rams', 'Away')] }],
  markets: [['s', 'Spread'], ['t', 'Total Points'], ['m', 'Moneyline']].map(([id, name]) => ({ id, eventId: '1', marketType: { name } })),
  selections: [sel('s', 'Away', '\u2212108', 3.5), sel('s', 'Home', '+100', -3.5), sel('t', 'Over', '\u2212117', 39.5), sel('t', 'Under', '+104', 39.5),
    sel('m', 'Away', '+170'), sel('m', 'Home', '\u2212194')],
});

describe('dkp public lines', () => {
  it('decodes both sides with full team names and real minus signs', () => {
    const b = decode(feed(), 'now');
    expect(validate(b)).toEqual({ pass: true, defects: [], warnings: [] });
    expect(b.rows.find((r) => r.bet === 'spread' && r.side === 'Los Angeles Rams')).toMatchObject({ game: 'LAR@SEA', line: 3.5, odds: -108, live: false, startsAt: '2026-12-26T01:15:00Z' });
    expect(b.rows.find((r) => r.side === 'Under')).toMatchObject({ line: 39.5, odds: 104 });
  });
  it('tells the shared-city teams apart', () => {
    expect(['LA Rams', 'LA Chargers', 'NY Giants', 'NY Jets', 'WAS Commanders', 'SF 49ers', 'Nobody'].map(teamAbbr)).toEqual(['LAR', 'LAC', 'NYG', 'NYJ', 'WAS', 'SF', null]);
  });
  it('blocks empty, one-sided, unpriced and non-mirrored boards', () => {
    expect(validate(decode({}, 'now')).pass).toBe(false);
    const one = feed(); one.selections.shift(); expect(validate(decode(one, 'now')).pass).toBe(false);
    const noPrice = feed(); noPrice.selections[0].displayOdds = {}; expect(validate(decode(noPrice, 'now')).pass).toBe(false);
    const skew = feed(); skew.selections[0].points = 4.5; expect(validate(decode(skew, 'now')).pass).toBe(false);
  });
  it('only warns when a market is not posted yet', () => {
    const f = feed(); f.markets.pop(); const g = validate(decode(f, 'now'));
    expect(g.pass).toBe(true); expect(g.warnings).toEqual(['LAR@SEA moneyline not posted']);
  });
  it('leaves games in progress and suspended Bookmaker rows out of the comparison', () => {
    const rows = decode(feed(), 'now').rows;
    expect(compareRows(rows, rows.map((r) => ({ ...r, available: false })))[0]).toMatchObject({ 'DKP spread': '-3.5 (+100)', 'BKR spread': '-' });
    const live = feed(); live.events[0].status = 'STARTED'; expect(compareRows(decode(live, 'now').rows, [])).toEqual([]);
  });
});
