# Series worksheets

Templates for a series. Read `series.md` first for the loop these fill. Single-piece worksheets (branch map, script, look) are in the `bitebox-creator` skill.

Working files for a series:

```
bible/
  writer-bible.md        # sections 0 to 8 below: the source of truth
  bible-extended.md      # fields the Bitebox bible refuses (schema requests), until they land
  characters/<castId>.md
  voices/<castId>.md
  places/loc-<slug>.md
  props/prop-<slug>.md   # also veh-, and technique sheets
ledger.md                # sections 9 to 12 below: state, choices, hooks, change log
ep-NN/                   # one folder per episode: branch map, script, look, continuity.md
```

Sources: studies of series bibles and anime reference sheets done for Break Free (2026-12-10). The template shape is a proposal from those reports. No studio publishes one.

Tag every fact with a **canon tier** (`series.md`): hard canon, bottleneck canon (true from episode N on), branch state (true only under a flag), open.

## Writer's bible

### 0. Front page (always read, one or two pages)

| Field | Notes |
|---|---|
| Title, logline, premise | Projects to Bitebox `title`, `logline`, `premise` |
| Far goal | One shoutable line, and how progress shows on screen (the `shonen-serial` skill) |
| Mission statement | 3 to 6 sentences: what the show is and how it feels |
| Audience | `house` and `narrowing` |
| Tone | One line projects to `toneAndLook.tone`; long version here |
| Look and camera rules | Medium, palette (hex), texture, look book frame URIs (Midjourney, `bitebox-creator`'s `references/direction.md`), framing, motion, never-shots. One line projects to `toneAndLook.look` |
| Sound | Soundtrack style sentence and cue list (ElevenLabs, `cards/audio.md`); voice rules |
| Hard rules | Numbered, each locked or relaxable with the showrunner's sign-off |
| Hard no's | Content line (Break Free: mature themes, gore implied or stylized, no sexual content) and the story's own content warning; projects to `hardNos` |
| Canon ladder | This bible > aired episodes > the showrunner's rulings in the change log > side content > generated extras |
| Reconvergence policy | Every path ends on the episode's canonical end state; projects to `interaction.reconvergence` |
| Interaction grammar | One fork per episode, the cliffhanger vote, 2 to 3 options (node cap 3). Hybrid cadence: most votes steer, one canon vote per arc. Choice label voice |
| Disclosure and originality | How AI use is disclosed; how designs are checked against the touchstones |

### 1. Characters (one row each; full sheet in `characters/`)

| Field | Notes |
|---|---|
| ID | Lowercase; matches the cast entry |
| Name, role, tier | Core, recurring, one-off, breakout slot (story.md) |
| Cast pins | `castEntry@castVersion` per form (base, battle, awakened, injured) |
| Appearance text | Copy-paste prompt line, versioned per form |
| Bio and contradiction | Short prose |
| Loud want / quiet need / fixed core / flaw that wins | Fixed core is what no vote may change |
| Secret or hidden card | And the episode each stage is revealed |
| Voice | Pointer to `voices/<castId>.md` |
| Relationships | Per other character: stage (stranger, ally, trusted, hostile) and what moves it |
| Arc | One line per arc |
| Mortality | Can they die? If yes, which function another character inherits |
| Established on screen | Append-only: fact, episode, tier |

### 2. Power system

| Field | Notes |
|---|---|
| Ability, user | |
| What it does | One declarative sentence |
| Cost and limit | Visible cost, and the meter or prop that tracks it |
| Counters | What beats it |
| Visual signature | Prompt text plus technique sheet, so every use looks the same; bank clip if one exists |
| Reveal stages | Planned episodes |
| First shown | Episode and path |

Also: tier cap (how many power levels exist, ever).

### 3. World rules

| Rule | Constraints it creates | Canon tier | Locked or relaxable |
|---|---|---|---|

Include the institution, the ladder, the rank prop, the factions and naming rules.

### 4. Places (one row each; full board in `places/`)

| Field | Notes |
|---|---|
| ID, name, one line | Name and line project to `places[]` |
| Emotional job | One per place (the `shonen-serial` skill) |
| Layout | Where exits, landmarks and people sit |
| Light | Default and approved variants |
| Refs | Locked refs. Review against these, never against last episode |
| Appears in | Episodes |

### 5. Props, weapons, vehicles, techniques (full sheet in `props/`)

| ID, name, owner | Look text and refs | States with episode | Rules |
|---|---|---|---|

### 6. Season projection and episode map

| Field | Notes |
|---|---|
| Episode | Matches manifest order and `seasonArc` |
| One line | Projects to `seasonArc.episodes[].line` |
| Arc and arc type | `shonen-serial` rotation |
| Anchor | Power reveal, twist, retention point, arc end |
| Entry state | Pointer to the previous episode's closing state |
| The vote | Prompt, options, value (High, Mid, Low), steering or canon (one canon vote per arc) |
| Payoff per option | Inside this episode, before the merge |
| Canonical end state | What every path ends on |
| Cliffhanger | The new problem it opens |
| Cast, forms, places, props | For the asset check |
| Status | Projected, firm, produced, aired, abandoned |

### 7. Arcs and pilot

Arc name, episodes, closing beat, midpoint, finale. Pilot block is episodes 1 to 3 (projects to `pilotArc`).

### 8. Lore vault (gated)

Hidden truths and their planned reveal episodes. Never fed to an episode's script prompt unless that episode reveals it.

## ledger.md

The living half. Update it after every publish (`series.md`, daily routine).

### 9. State and canon table

| Name | Type | Default | Values and meaning | Tier | Set in | Read in | On screen? | Visual consequence | Current canon value |
|---|---|---|---|---|---|---|---|---|---|

Names are `Namespace.flag`, such as `Rel.hero_rival` or `Power.hero_stage`. Types: bool, number, ordered stage, set. Store relationships as ordered stages, never piles of booleans. Bitebox keeps no state across episodes, so this table is the only memory.

### 10. Choice ledger

| Episode | Vote id | Prompt and options | Flags written | Paid off where | Tally (analytics_paths, date read) | Canon outcome and why | Override? | Consumed in |
|---|---|---|---|---|---|---|---|---|

### 11. Open hooks

| Hook | Opened in | Priority | Planned payoff | Status (open, paid, dropped) |
|---|---|---|---|---|

Every planted callback and twist plant goes here (story.md).

### 12. Change log

| Episode, date | Became canon | Assets approved | Retcons ("superseded by ep N, reason") | Abandoned | Bitebox bible version | Notes |
|---|---|---|---|---|---|---|

Never edit canon silently. Retcons are logged.

## Per-episode continuity (`ep-NN/continuity.md`)

```markdown
# Episode <n> continuity   (copy episode <n-1> closing state, then update)
Release date: <>   Bible version: <>   Cast versions pinned: <castId v#, ...>
Asset check: characters+forms <>, places+light <>, props <>  -> all approved? [ ]
Closing state per character:
| castId | form/outfit | injuries (side, place) | holding | location | knows | doesn't know yet | relationship change | arc beat |
Props: | id | owner now | condition | last seen shot |
Open threads: <>     Cliffhanger: <>     Pays off: <earlier cliffhanger, ep #>
Recap line for tomorrow's cold open: <>
New canon frames approved today: <URI, by>
Rejected and why: <>
```

## Character sheet (`characters/<castId>.md`)

```markdown
# Character: <displayName>  castId: <id>-<form>  version: <n>  tier: core
Form: <base | battle | awakened | damaged>   First episode: <n>
Silhouette identifiers (repeat word for word in prompts): <hair shape and where it ends>, <signature item>, <signature color>
Identity sentence (fixed, every prompt): <>
Proportions: <n> heads tall; build; eye shape; hair part side
Palette (hex, base / shadow): skin #____/#____  hair #____/#____  eyes #____  garment 1 #____/#____  garment 2 #____/#____
Light variants approved: day [ ] dusk [ ] night [ ] interior [ ]
Asymmetries: <scar on LEFT cheek>, <earring RIGHT ear>
Never: <items that drift: small jewelry, logos, text>
Views stored (max 8): full-front, full-three-quarter, full-back, full-side, bust-front, bust-three-quarter, expr-signature, detail
Wiring default: close-up -> bust-three-quarter; wide -> full-three-quarter; from behind -> full-back
Expression set (design sheet only): neutral, determined, angry, shocked, grin, crying, power-up
Master sheet: <URI>  Source portrait: <URI>  Image tile + settings: <tile, resolution>
Want / need / fixed core / flaw / how they fight / how they talk
Status: draft | approved (by, date)
```

The composite design sheet is a design doc only. Never wire it into a video tile; wire one stored view per character per shot (direction.md).

## Voice sheet (`voices/<castId>.md`)

```markdown
# Voice: <displayName>  castId: <id>
Language and variant: <>   Age range: <>   Sound: <>
Timbre and texture: <>   Pitch range: <plain words>   Pace and rhythm: <>   Accent: <>
Default emotion: <>   Range: calm -> <> -> peak
Peak delivery (battle cry, shout): <>
Per-form delivery: battle <>; injured <>; flashback <>
Speech: register <>; sentence length <>; tics <>; catchphrase <>; gesture that goes with it <>
Words never said: <>
Sample lines (3 to 5): "<>" "<>" "<>"
Prompt voice line (fixed, pasted verbatim into every video prompt where they speak): "A <age>-year-old <accent>. <timbre and pace>; <how it shifts under pressure>."
TTS: provider <>, voiceId <>, model <>, settings <>
Voice anchor: <URI>, 10 to 15 s; master WAV at <path>
Approved takes: <ep, shot, URI>
```

Video models keep no voice identity. One locked TTS voice per character, then lip sync (cards/audio.md).

## Location board (`places/loc-<slug>.md`)

```markdown
# Location: <name>  id: loc-<slug>  version: <n>
Emotional job: <>
Landmark (visible in any shot): <>   Light sources: <>
Layout map (top-down): <URI>
Master establishing plate (9:16, empty): <URI>
Key angles from the master: reverse <URI>, close <URI>, alt <URI>
Light variants (change only light and sky): day <URI> dusk <URI> night <URI>
States: intact <URI>   after ep <n> <URI>
Air: <clear | rain | smoke>   Ambient bed: <>   No signs or screens with words.
First episode / last seen: <> / <>
```

## Prop, weapon, vehicle or technique sheet (`props/<id>.md`)

```markdown
# Prop: <name>  id: prop-<slug> | veh-<slug> | tech-<slug>  kind: weapon | vehicle | item | technique  version: <n>
Owner: <castId>   Held or worn: <right hand; sheathed on left hip>
Views (plain background): front, side, back, three-quarter; vehicles add top and interior
Scale still beside owner: <URI>   Detail crops: <URI>
Palette (hex): <>   Text or numerals (exact, or "none"): <>
States: sheathed / drawn / glowing (<hex>) / damaged / upgraded (ep <n>)
Technique only: peak-effect still, color, shape, which form uses it, cost shown how, bank clip <URI>
Prompt line: "Image <N> is <owner>'s <name>, always in <owner>'s <hand>."
Condition now: <>   First episode / last seen: <> / <>
```

Store places and props in the cast library with `loc-`, `prop-`, `veh-` prefixes to get versions and pinning. Keep them out of the Bitebox bible's `cast` list.

## Bitebox bible projection

Not used on Break Free: dropped on 2026-12-10 (one fork per episode cannot meet its 3-choice minimum). Kept as reference in case that changes. If it returns: generate from sections 0, 1, 4, 6 and 7, never hand-edit.

| Bitebox field | From | Limit |
|---|---|---|
| `format`, `status`, `version`, `title` | front page | version goes up every save |
| `logline`, `premise`, `rightsNote` | front page; rights note from `rights_note_check` | |
| `audience` `{house, narrowing}` | front page | nothing else |
| `toneAndLook` `{tone, look}` | the one-liners | no palette, music or aspect |
| `cast[]` `{name, role, castEntry, castVersion}` | characters, base form | people only, no `loc-`/`prop-` |
| `places[]` `{name, description}` | places | name and one line only |
| `interaction` | grammar | choicePointsPerEpisode 3 to 4 (conflicts with one fork, the reason it was dropped); optionsPerChoice 2 to 4, but the node caps at 3 |
| `seasonArc` `{episodes[{episode, line}], pilotArc}` | episode map, pilot | at least 3 episodes, in order; write the whole arc up front |
| `models`, `premiumModels` | models.md | happy-wan, kling-4 and other non-H3 tiles need a premium entry with a reason |
| `budget` `{retakeShare ≤ 0.5, episodeCapCredits ≥ 1}` | budget, once set | |
| `hardNos` | front page | at least one |

Everything else (personality, voice, relationships, state, cliffhangers, choices) stays in the writer's bible. `bible-extended.md` holds the schema change requests from the reference sheets report until Bitebox adds those fields.
