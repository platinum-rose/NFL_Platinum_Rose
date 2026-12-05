import { describe, expect, it } from 'vitest';
import {
  calculateParlayOdds,
  extractCuratedPlayerProps,
  buildCuratedParlayCards,
  actionNetworkExpertProps,
  renderMarkdown,
  renderHtml,
} from '../../scripts/build-player-props-intel.js';

describe('player props intelligence and parlay builder', () => {
  it('accurately computes two-leg and three-leg parlay odds from American prices', () => {
    // Standard -110 & -110 two-leg parlay is +264
    const standardTwoLeg = calculateParlayOdds(['-110', '-110']);
    expect(standardTwoLeg.american).toBe('+264');
    expect(standardTwoLeg.decimal).toBeCloseTo(3.645, 2);

    // Three-leg parlay: -113, +121, +148
    const threeLeg = calculateParlayOdds(['-113', '+121', '+148']);
    // -113: 1.88496, +121: 2.21, +148: 2.48 -> 1.88496 * 2.21 * 2.48 = ~10.33 -> ~+933
    expect(threeLeg.decimal).toBeGreaterThan(9.0);
    expect(threeLeg.american).toMatch(/^\+\d{3,4}$/);
  });

  it('extracts curated player props from mock articles with accurate categorizations', () => {
    const mockArticles = [
      {
        id: 3118,
        author: 'Travis Pulver',
        source: 'BettingPros',
        title: 'NFL Player Props & Bets: Patriots vs. Seahawks',
        body: 'Jadarian Price Over 1.5 Receptions (+124)... Sam Darnold 10+ Rushing Yards (+178)... Hunter Henry Over 3.5 Receptions (+148)',
      },
      {
        id: 3119,
        author: 'Mike Spector',
        source: 'BettingPros',
        title: 'NFL Thursday Night Football TD Scorers Picks: 49ers vs. Rams',
        body: 'Puka Nacua First Touchdown Scorer (+800)... Mike Evans Anytime Touchdown (+175)... Terrance Ferguson Anytime Touchdown (+400)',
      },
      {
        id: 3087,
        author: 'Adam Burke',
        source: 'VSiN',
        title: 'NFL First Touchdown Scorer Predictions for Week 1',
        body: 'Cleveland Browns: Harold Fannin (+1700)... Buffalo Bills: James Cook (+550)... Indianapolis Colts: Jonathan Taylor (+400)',
      },
    ];

    const props = extractCuratedPlayerProps(mockArticles);
    expect(props.length).toBeGreaterThanOrEqual(8);

    const priceProp = props.find((p) => p.player === 'Jadarian Price' && p.category === 'receptions');
    expect(priceProp).toBeDefined();
    expect(priceProp.line).toBe('1.5');
    expect(priceProp.price).toBe('+124');
    expect(priceProp.game).toBe('NE @ SEA');
    expect(priceProp.tier).toBe(1);

    const nacuaProp = props.find((p) => p.player === 'Puka Nacua');
    expect(nacuaProp).toBeDefined();
    expect(nacuaProp.price).toBe('+800');
    expect(nacuaProp.category).toBe('first_td');
    expect(nacuaProp.game).toBe('SF @ LAR');

    const taylorProp = props.find((p) => p.player === 'Jonathan Taylor');
    expect(taylorProp).toBeDefined();
    expect(taylorProp.price).toBe('+400');
    expect(taylorProp.game).toBe('BAL @ IND');
  });

  it('builds pre-engineered parlay cards with valid positive correlation and positive odds', () => {
    const mockArticles = [
      {
        id: 3118,
        author: 'Travis Pulver',
        source: 'BettingPros',
        title: 'NFL Player Props & Bets: Patriots vs. Seahawks',
        body: '',
      },
      {
        id: 3063,
        author: 'Phil Wood',
        source: 'BettingPros',
        title: 'NFL Same Game Parlays: Patriots vs. Seahawks',
        body: '',
      },
      {
        id: 2954,
        author: 'Zachary Cohen',
        source: 'VSiN',
        title: 'Patriots vs. Seahawks Predictions',
        body: '',
      },
      {
        id: 3119,
        author: 'Mike Spector',
        source: 'BettingPros',
        title: 'NFL Thursday Night Football TD Scorers Picks: 49ers vs. Rams',
        body: '',
      },
    ];

    const props = extractCuratedPlayerProps(mockArticles);
    const parlayCards = buildCuratedParlayCards(props);

    expect(parlayCards.length).toBeGreaterThanOrEqual(4);
    for (const card of parlayCards) {
      expect(card.title).toBeTruthy();
      expect(card.legs.length).toBeGreaterThanOrEqual(2);
      expect(card.estimated_odds).toMatch(/^[+-]\d{3,4}$/);
      expect(card.correlation_rating).toBeTruthy();
      expect(card.synergy_rationale).toBeTruthy();
    }
  });

  it('correctly synthesizes Melbourne Kickoff props and Same Game Parlay cards (LAR vs SF)', () => {
    const props = extractCuratedPlayerProps([]);
    const melbourneProps = props.filter((p) => p.game === 'SF @ LAR');

    expect(melbourneProps.length).toBeGreaterThanOrEqual(9);

    // Assert key player props exist
    const corum = melbourneProps.find((p) => p.player === 'Blake Corum');
    expect(corum).toBeDefined();
    expect(corum.category).toBe('rushing_yards');
    expect(corum.line).toBe('44.5');
    expect(corum.analyst).toContain('Scott Bogman');

    const kyren = melbourneProps.find((p) => p.player === 'Kyren Williams');
    expect(kyren).toBeDefined();
    expect(kyren.category).toBe('rushing_yards');
    expect(kyren.line).toBe('56.5');
    expect(kyren.analyst).toContain('Tara Roberts');

    const stribling = melbourneProps.find((p) => p.player === 'Deshaun Stribling');
    expect(stribling).toBeDefined();
    expect(stribling.category).toBe('receiving_yards');
    expect(stribling.line).toBe('35.5');

    const deebo = melbourneProps.find((p) => p.player === 'Deebo Samuel');
    expect(deebo).toBeDefined();
    expect(deebo.category).toBe('receiving_yards');
    expect(deebo.line).toBe('29.5');

    const nacuaRec = melbourneProps.find((p) => p.player === 'Puka Nacua' && p.category === 'receptions');
    expect(nacuaRec).toBeDefined();
    expect(nacuaRec.line).toBe('7.5');
    expect(nacuaRec.price).toBe('+116');

    const kittle = melbourneProps.find((p) => p.player === 'George Kittle');
    expect(kittle).toBeDefined();
    expect(kittle.line).toBe('3.5');

    const adamsAtd = melbourneProps.find((p) => p.player === 'Davante Adams');
    expect(adamsAtd).toBeDefined();
    expect(adamsAtd.price).toBe('+140');

    // Assert SGP cards
    const parlayCards = buildCuratedParlayCards(props);
    const groundControlCard = parlayCards.find((c) => c.id === 'parlay__sf_lar__rams_ground_control');
    expect(groundControlCard).toBeDefined();
    expect(groundControlCard.legs.length).toBe(3);
    expect(groundControlCard.estimated_odds).toBe('+580');

    const targetFunnelCard = parlayCards.find((c) => c.id === 'parlay__sf_lar__melbourne_target_funnel');
    expect(targetFunnelCard).toBeDefined();
    expect(targetFunnelCard.legs.length).toBe(3);
    expect(targetFunnelCard.estimated_odds).toBe('+655');

    const shootoutCard = parlayCards.find((c) => c.id === 'parlay__sf_lar__melbourne_primetime_shootout');
    expect(shootoutCard).toBeDefined();
    expect(shootoutCard.legs.length).toBe(3);
  });

  it('renders complete Markdown and interactive HTML dashboards', () => {
    const mockData = {
      generated_at: new Date().toISOString(),
      summary: {
        articles_scanned: 10,
        total_props: 4,
        tier_1_props: 3,
        touchdown_props: 1,
        curated_parlays: 1,
        games_covered: 1,
      },
      parlayCards: [
        {
          id: 'test-card',
          title: 'Test SGP Card',
          game: 'NE @ SEA',
          game_slate: 'Wednesday Opener',
          type: 'same_game_parlay',
          book: 'DraftKings',
          leg_count: 2,
          legs: [
            { player: 'Drake Maye', selection: 'Over 226.5 Passing Yards', price: '-117' },
            { player: 'A.J. Brown', selection: 'Over 5.5 Receptions', price: '+121' },
          ],
          estimated_odds: '+317',
          payout_multiplier: '4.17x',
          payout_on_10: '$41.70',
          payout_on_25: '$104.25',
          correlation_rating: 'High Positive (+)',
          synergy_rationale: 'Pass-heavy script stack.',
        },
      ],
      props: [
        {
          id: 'p1',
          player: 'Drake Maye',
          team: 'NE',
          game: 'NE @ SEA',
          game_slate: 'Wednesday Opener',
          category: 'passing_yards',
          category_label: 'Passing Yards',
          stat_type: 'passing',
          line: '226.5',
          side: 'over',
          price: '-117',
          book: 'DraftKings',
          tier: 1,
          tier_label: 'Tier 1: Recommended',
          analyst: 'Zachary Cohen (VSiN)',
          rationale: 'High passing volume expected.',
          parlay_utility: { role: 'Passing Anchor' },
        },
      ],
    };

    const md = renderMarkdown(mockData);
    expect(md).toContain('# NFL Week 1 Player Prop & Parlay Intelligence Dossier');
    expect(md).toContain('Test SGP Card');
    expect(md).toContain('Drake Maye');

    const html = renderHtml(mockData);
    expect(html).toContain('NFL Week 1 Player Prop &amp; Parlay Intelligence');
    expect(html).toContain('Test SGP Card');
    expect(html).toContain('Drake Maye');
    expect(html).toContain('Active Parlay Slip');
    expect(html).toContain('toggleProp');
  });
  it('parses VSiN headline props with a (TEAM) tag and ;-joined second props (Burke W13 format)', () => {
    const rosterMap = new Map([
      ['Bucky Irving', { team: 'TB', position: 'RB' }],
      ['Jayden Daniels', { team: 'WSH', position: 'QB' }], // roster map uses ESPN's WSH
      ['Cam Ward', { team: 'TEN', position: 'QB' }],
      ['Dylan Sampson', { team: 'CLE', position: 'RB' }],
    ]);
    const teamGameMap = new Map([
      ['TB', { game: 'LAC @ TB', game_slate: 'Sunday Early Window' }],
      ['WAS', { game: 'WAS @ TEN', game_slate: 'Sunday Early Window' }],
      ['TEN', { game: 'WAS @ TEN', game_slate: 'Sunday Early Window' }],
      ['CLE', { game: 'CIN @ CLE', game_slate: 'Sunday Early Window' }],
    ]);
    const body = [
      'Here are my favorite Week 13 NFL Player Prop Bets:',
      'Bucky Irving (TB) Over 20.5 Rush Attempts (+102); Longest Rush Over 17.5 Yards (-122)',
      'Irving has only gone Over this attempts total three times.',
      'Jayden Daniels (WAS) Over 0.5 Interceptions (+171); Cam Ward (TEN) Over 0.5 Interceptions (+112)',
      'The weather forecast in Nashville looks brutal.',
      'Dylan Sampson (CLE) Over 38.5 Rushing + Receiving Yards (-111)',
      'Sampson had a season-high eight carries.',
    ].join('\n');
    const props = extractCuratedPlayerProps(
      [{ id: 15438, author: 'Adam Burke', source: 'VSiN', title: 'NFL Player Prop Bets for Week 13', body }],
      { rosterMap, teamGameMap, week: 13 },
    );
    const key = (p) => `${p.player}|${p.category}|${p.side}|${p.line}|${p.price}`;
    const got = props.map(key).sort();
    expect(got).toEqual([
      'Bucky Irving|longest_play|over|17.5|-122',
      'Bucky Irving|rush_attempts|over|20.5|+102',
      'Cam Ward|interceptions|over|0.5|+112',
      'Dylan Sampson|rush_rec_yards|over|38.5|-111',
      'Jayden Daniels|interceptions|over|0.5|+171',
    ]);
    expect(props.find((p) => p.player === 'Bucky Irving' && p.category === 'rush_attempts').rationale).toMatch(/Irving has only gone Over/);
  });
  it('turns Action Network expert-feed custom picks into props (initial + last name resolved per game)', () => {
    const rosterMap = new Map([
      ['Tony Pollard', { team: 'TEN', position: 'RB' }],
      ['Jayden Daniels', { team: 'WSH', position: 'QB' }],
      ['Rhamondre Stevenson', { team: 'NE', position: 'RB' }],
      ['Marvin Harrison Jr.', { team: 'HOU', position: 'WR' }],
      ['DJ Moore', { team: 'BUF', position: 'WR' }],
      ['Dalton Moore', { team: 'NE', position: 'WR' }],
    ]);
    const teamGameMap = new Map([
      ['WAS', { game: 'WAS @ TEN', game_slate: 'Sunday Early Window' }], ['TEN', { game: 'WAS @ TEN', game_slate: 'Sunday Early Window' }],
      ['BUF', { game: 'BUF @ NE', game_slate: 'Sunday Late Window' }], ['NE', { game: 'BUF @ NE', game_slate: 'Sunday Late Window' }],
      ['HOU', { game: 'HOU @ PIT', game_slate: 'Sunday Night' }], ['PIT', { game: 'HOU @ PIT', game_slate: 'Sunday Night' }],
    ]);
    const picks = [
      { pick_id: 1, game: 'WAS@TEN', expert: 'Nick Giffen', play: 'T.Pollard u16.5 Longest Rush', odds: -124, units: 1.24, type: 'custom', period: 'game', expert_record: { units_net: 12.06 } },
      { pick_id: 2, game: 'WAS@TEN', expert: 'Ryan Minion', play: 'J.Daniels Anytime TD Scorer Yes', odds: 250, units: 1, type: 'custom', period: 'game' },
      { pick_id: 3, game: 'BUF@NE', expert: 'Action Pod', play: 'R.Stevenson 40+ Receiving Yards Yes', odds: 525, units: 0.19, type: 'custom', period: 'game' },
      { pick_id: 4, game: 'HOU@PIT', expert: 'Derek Carty', play: 'M.Harrison u1.5 Recs', odds: 135, units: 1, type: 'custom', period: 'game' },
      { pick_id: 5, game: 'BUF@NE', expert: 'Grant Neiffer', play: 'D.Moore Anytime TD Scorer Yes', odds: 235, units: 0.5, type: 'custom', period: 'game' },
      { pick_id: 6, game: 'GB@NO', expert: 'Action Pod', play: 'Packers To Lead After Every Quarter', odds: 155, units: 0.65, type: 'custom', period: 'game' },
      { pick_id: 7, game: 'WAS@TEN', expert: 'X', play: 'WAS -3.5', odds: -110, units: 1, type: 'spread_away', period: 'game' },
    ];
    const { props, unresolved } = actionNetworkExpertProps(picks, { rosterMap, teamGameMap, week: 13 });
    const key = (p) => `${p.player}|${p.category}|${p.side}|${p.line}|${p.price}`;
    expect(props.map(key).sort()).toEqual([
      'Jayden Daniels|anytime_td|yes|null|+250',
      'Marvin Harrison Jr.|receptions|under|1.5|+135',
      'Rhamondre Stevenson|receiving_yards|over|40+|+525',
      'Tony Pollard|longest_play|under|16.5|-124',
    ]);
    expect(props.find((p) => p.player === 'Tony Pollard').analyst).toBe('Nick Giffen (Action Network expert feed)');
    expect(props.find((p) => p.player === 'Tony Pollard').game).toBe('WAS @ TEN');
    // D.Moore is ambiguous in BUF@NE (DJ Moore BUF, Dalton Moore NE); the team-level pick has no player
    expect(unresolved.map((u) => u.play).sort()).toEqual(['D.Moore Anytime TD Scorer Yes', 'Packers To Lead After Every Quarter']);
  });

  it('parses stat-first prop lines with a book inside the price (AN Giffen W13 format)', () => {
    const rosterMap = new Map([['Tony Pollard', { team: 'TEN', position: 'RB' }], ['Rhamondre Stevenson', { team: 'NE', position: 'RB' }]]);
    const teamGameMap = new Map([['TEN', { game: 'WAS @ TEN', game_slate: 'Sunday Early Window' }], ['NE', { game: 'BUF @ NE', game_slate: 'Sunday Late Window' }]]);
    const body = 'Pick: Tony Pollard Longest Rush Under 16.5 Yards (-120 at bet365)\nI have Stevenson at 12.5.\nPick: Rhamondre Stevenson Longest Rush Under 14.5 Yards (-108 at FanDuel)';
    const props = extractCuratedPlayerProps([{ id: 15545, author: 'Nick Giffen', source: 'Action Network', body }], { rosterMap, teamGameMap, week: 13 });
    expect(props.map((p) => `${p.player}|${p.category}|${p.side}|${p.line}|${p.price}`).sort()).toEqual([
      'Rhamondre Stevenson|longest_play|under|14.5|-108',
      'Tony Pollard|longest_play|under|16.5|-120',
    ]);
  });
});
