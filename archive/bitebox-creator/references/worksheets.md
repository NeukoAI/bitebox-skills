# Worksheets: the working files

Formats for the seven files. Keep them short. A series adds its own files (writer's bible, ledger, continuity log, character and voice sheets): formats in the `bitebox-daily-series` skill. For an episode, put the seven files in that episode's folder and prefix every clip id with the episode (`E07-S3A`). They are read by reviewers, by people, and by a later session that has none of your context. `worked-example.md` shows each one filled in.

## concept.md

```
# <working title>

Reading taken: <how you read the brief, if it was open to more than one reading>
Profile: <name>

Premise: <the premise sentence>
Hook: <first image> / <the question it raises>
Form: <length per path, medium, tone in plain words>

Cast:
- <name or role>: <what you see in one second>. Wants <x>.

Decision engine:
1. <dilemma>
2. <dilemma>
3. <dilemma>

Endings:
- E1 <name>: <one line>. Reached by <choices>.
- E2 ...

Skeptic pass: <each "why" that needed an answer, with the answer>
First-idea filter: <what was replaced, and with what>
Research used: <facts and where they came from>
Tests 1-8: <pass, or the gap>
```

## world.md

```
# World

Map:
<nodes, distances, travel times, sightlines>

Clock:
<story time per beat; light and weather; time jumps and how each is shown>
<one row per moving threat: when it reaches each location>

Position table:
| Beat | <character A> | <character B> | ... |

Knowledge table:
| Fact | Who learns it | When | How |

Props:
| Prop | Holder by beat | Picked up / handed over on screen at |

State:
| Character | Costume | Changes (beat: change) |

World rules:
- <one sentence each>

Bystanders:
- <location, time>: <what they are doing and why>

Screen geography:
- <location>: <the room as a map; threat side; exit side; travel direction>
```

## branch-map.md

```
# Branch map

Shape: <full tree / gauntlet / branch and bottleneck / sorting / hub / loop, or a mix>

| Id | Beat | Length | Interaction | Options: label -> next | Window | Idle route | Next |
|----|------|--------|-------------|------------------------|--------|-----------|------|
| S1 | ...  | 8 s    | none        |                        |        |           | S2   |
| S2 | ...  | 7 s    | Target Overlay on <object> | tap -> S3A | 1.0-6.0 s | S3B | S3B |
| S3A| ...  | 10 s   | Choice Overlay | "Leave it. Walk." -> S5 ; "Ask for my bag" -> S7 | last 4 s | "Leave it. Walk." | |

Paths:
- P1: S1 > S2 (tap) > S3A > ... > E1   (<seconds>)
- P2: ...

Merges:
- <clip>: reached from <a> and <b>. Same state: <yes, or what is hidden>. Paid off before: <where>. Saves: <n> clips.

Interaction tests: <id>: 1-8 pass, or the gap.

For an episode, add:
Rejoin: <the clip where every path meets>. Same state: <who is where, holding and knowing what>.
Canonical end state: <the final image and the state the next episode starts from>.
Vote: <the fork's id>. Kind: steering / canon. Options -> payoff clip each. Idle default -> <option>. What each outcome changes tomorrow.
Callbacks: <earlier choices or plants this episode pays, by ledger id>.

Totals: <n> clips, <n> seconds to generate, <n> paths, <n> endings, about <n> credits.
```

## script.md

```
# Script
Episode <n>: <working title>. Cliffhanger type: <type>. Canon carried in: <ledger ids>.

| Id | Beat | Place, time | Who is present | Action (one main action, one reaction) | Line (speaker: "words") | Delivery (pace, timbre) | Caption / on-screen text | Camera idea | Sound and music cue | Length | Ends on |
```

The episode header and the Beat, Delivery and Caption columns are for series episodes; leave them out of a one-off piece if they add nothing. Beat is the episode beat (hook, setup, turn, escalation, payoff, cliffhanger). "Ends on" is the state of the last frame: who is where, doing what. The next clip starts from it.

## look.md

```
# Look

Medium:
Lens and camera:
Light, per location:
Palette: <color: its job>
Texture:
Camera rule:
Cut rhythm:
Sound: <ambient bed per location; music policy; for a series, the soundtrack cues each scene uses>
```

## shots.md

```
# Shots

References to make:
| Ref | What | Made with | Used by |

Shots:
| Id | Job (from models.md) | Inputs (references in port order, first frame, audio) | Tile | Reason | Fallback | Length, settings | Quote | Accept when |
```

"Accept when" lists what Gate B checks for this shot: the action completed, the line said once, the end state, the target object's position.

## prompt-log.md

```
# Prompt log

## <shot id>, attempt <n>
Tile and settings:
References, in port order:
Prompt:
<the full prompt>
Quote:
Audit: <pass / the single worst defect, with the frame time>
Next change: <the one thing changed for the next attempt, and why>
```
