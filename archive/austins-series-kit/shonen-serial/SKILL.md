---
name: shonen-serial
description: Shonen story engine for a daily interactive battle-anime series on Bitebox - far goal and arc clocks, arc types, episode shape, cast roles, powers with costs, and where audience votes sit. Use when planning, pitching or writing a battle-anime or shonen-style series, its pilot, an arc, a fight episode or a power reveal, or when writing its bible.
---

# Shonen engine for daily episodes

Use this when the series is battle anime, or borrows its structure. Pair it with `bitebox-daily-series` for the series loop, `serial-scripting` for how each episode's script is written, and `bitebox-creator` for the craft of each episode. It distills a study of shonen anime craft for microdramas done for Break Free (2026-12-10). Most beat sheets, the choice map and the cadence below are design synthesis from that report, labelled **Reported (synthesis)**. Treat them as hypotheses to test with vote data, the same way Jump treated a new series.

Use the touchstones (Afro Samurai, Cowboy Bebop, Jujutsu Kaisen, Chainsaw Man) for structure and tone. Never copy a character, design, power or line.

## Three clocks

Every episode runs three goals at once.

- **Series goal**: one far goal that never changes, shoutable in one line, stated in episode 1. Show progress on screen: a rank, a map, a countdown, a ladder of named opponents.
- **Arc goal**: 5 to 10 episodes, with a hard closing beat set before the arc starts.
- **Episode goal**: closed or moved in one episode. The arc goal stays open.

Escalate on more than power. Rotate the axis: emotion, relationships, information, moral cost. Cap the number of power tiers in the bible, because power creep is how long runners break.

## Arc types rotate

Never run the same shape twice in a row.

| Arc | Fixes | Core beats |
|---|---|---|
| Tournament | many fights in one readable frame | prize, bracket reveal, varied rounds, honorable side loss, rival match, interference, final |
| Training | earned power-ups | humiliating loss, mentor, measurable goal with a deadline, failures, emotional insight, demo, return to rival |
| Rival | growth as a relationship | rival stronger, forced alliance, backstory, values clash as a fight, respect without full closure |
| Rescue | stakes and a deadline | loss or abduction, vow, team splits, staggered climax, homecoming |
| Exam / trial | rules as puzzles | rules explained, exploits, eliminations, betrayal inside the rules. Closest arc to interactive choice |
| Breather | tone reset | daily life, small character beats. Must plant a seed or it reads as skippable filler |

## Episode shape

Fits a 90 to 120 s episode.

| Time | Job |
|---|---|
| 0 to 5 s | Replay yesterday's last line or image, then show the vote's consequence |
| 5 s to midpoint | Set up and develop one question |
| Midpoint | Soft shift: someone arrives, something is learned |
| Last 10 to 20 s | The twist, then the choice prompt |

End on the twist. The resolution beat moves to the start of the next episode, so every episode stops at maximum want. A good cliffhanger creates a new problem. Postponing an old one is weak.

**Fights are arguments.** Stakes, power gap shown instantly, probe and exchange (each side shows a rule), beatdown, flashback, insight, new technique, reversal, resolution. Give each episode one or two of these beats, never a whole fight. The probe, flashback and insight beats are where the hero is thinking, so they are the natural places to stop for a choice.

## Characters

- **Hero**: a loud want (one line, a daily scoreboard), a quiet need (recognition, belonging, protecting others) that only relationships can meet, and a **fixed core temperament**. Best flaw is also the winning strength. Underdog start: humiliation, refusal to quit, first small win, all inside the pilot block.
- **Rival**: same prize, opposite method. Opposite on one axis (talent vs effort, alone vs team), the same on the deepest wound. **Lockstep**: every hero win gets a matching rival beat within a few episodes. Ration the rival's respect as a reward. Introduce the hero before the rival.
- **Mentor**: hands down a power and a line, then weakens, leaves or dies. Plant the line early. The payoff is the student repeating it in their own way. A cheap scene (one person talking) can carry the biggest lesson.
- **Villain**: same wound, opposite answer. "The villain had a point" forces the hero to change something to win the argument. A 20 to 30 s memory flashback at defeat is a reusable device.
- **Ensemble**: each member gets a dream and a recruitment story. Intro in about 45 s: one visual hook, one line of want, one action showing the fixed trait under pressure. Vote data tells you which side character the audience adopts (keep the breakout slot in story.md open for them).

## Powers

- One deep power per main character, reused in variations. It should read as personality.
- Hard rules make fights into puzzles. A soft power can give awe but cannot credibly solve a plot problem.
- **Every power has a visible cost, tracked on a meter or prop.** A cost turns each use into a decision, which is the most natural vote the genre has.
- The power-up arrives at the peak of an emotional turn. Write the emotion first, the effect second.
- Generate each signature move once at high quality and reuse it as a ritual (bank clip). See "Anime model sheet" in the `bitebox-creator` skill's direction reference and the technique sheets in the `bitebox-daily-series` skill.

## World and places

- **Institution plus ladder**: school, corps, guild, crew, league. A few named top slots, an outside authority that grants them, a visible marker (card, title, uniform piece). The ladder makes opponents on schedule, and "a number changes" is a free cliffhanger. Put rank on a prop that reads in a still.
- **Modern city with a hidden layer** is the cheapest world to keep consistent. Secondary fantasy worlds are the most expensive unless travel collapses into one hub (ship, bar, guild hall).
- **4 to 6 fixed locations, each with one emotional job**: training ground (progress), rooftop (private talks, standoffs), arena (public judgment), HQ (missions), hearth (normal baseline), train (enclosed timer), night streets or forest (the hidden world leaks through, and dark hides artifacts). Damaging the hearth is one of the strongest escalations a serial has. Lock a reference set and a lighting setup per location.

## What reads in a short AI clip

Strong: silhouette pose against sky or fire, slow push-in on eyes with a color shift, a one or two frame impact flash, a domain reveal where the world recolors, aftermath still with a slow pan, onlooker reactions.

Risky: sustained choreography, two bodies in contact, fast hands on weapons, crowds, subtle facial acting. Cut away at contact to a flash, a reaction or the aftermath, and let sound carry it.

Muted viewing is common, so captions and visual beats carry key moments, with a short recurring motif on the signature move when sound is on.

## Where choices sit

Break Free runs one fork per episode, and the fork is the cliffhanger vote. Pick the vote from this map.

**Value**: High = identity, relationship or mercy. Mid = tactical with a cost. Low = cosmetic.

| Arc | Beat | Choice | Value |
|---|---|---|---|
| Training | Start | Mentor, alone, or a shady second teacher | High |
| Training | Technique | Safe technique or forbidden power with a cost | Mid, High if the cost shows |
| Training | Mid | Skip a session to help a friend | High (loyalty) |
| Tournament | Opening | Which technique opens | Mid (fake-out) |
| Tournament | Mid-match | Reveal the hidden power or keep it | High |
| Tournament | Final | Throw the match to protect someone, or win | High (moral, canon vote) |
| Rival | After the duel | Spare or finish the beaten rival | Highest (mercy) |
| Rival | Alliance | Trust the offer or test for betrayal | High (publish the split) |
| Rival | Pre-fight | Taunt or show respect | Low to Mid |
| Mentor | Crisis | Obey the retreat order or back up the rival | High (splits two bonds) |
| Rescue | Approach | Go in alone or gather the team | High |
| Rescue | Climax | Who to save first | High, canon vote |
| Any fight | Turning point | Use the costly power now or endure | High, delayed payoff |
| Villain | Defeat | Spare or finish; hear their story or not | High |
| Ensemble | Recruitment | Who joins or gets saved | Mid to High |

The best votes cost something either way. One option clearly better makes it a calculation and the vote goes hollow.

**Cadence (synthesis, test it):** about 70 to 80% of daily votes cheap (Low or Mid, nods and fake-outs), one High vote per arc at the climax, about one sorting-hat vote per season. Hold the first truly consequential vote until around episode 10, after cheaper votes have taught viewers their picks register.

**Guardrail:** a vote never flips the hero's fixed core. Votes steer skills, worldview and alliances. See review.md S13.

**Consequence carriers**, cheapest first: a changed line, a badge ("he will remember this"), a different reaction shot, a callback 3 to 10 episodes later. The delayed callback is what sells consequence. Track every planted callback in the ledger.

## What to decide in the brief

This is the bible interview's question list. Answer each in the writer's bible (the `bitebox-daily-series` skill).

1. The far goal in one shoutable line, and how progress shows on screen.
2. The hero: loud want, quiet need, fixed core, the flaw that is also the winning strength.
3. The rival: same prize, opposite method, shared wound, when respect is earned.
4. The mentor: what they hand down, the line to plant, how the exit is telegraphed.
5. The power system: one deep power per main, its rules, visible cost and meter.
6. The institution and ladder, and the rank prop.
7. The hearth and 4 to 6 locations, each with one job and a lighting setup.
8. The look: texture (Midjourney look book, no grade), compositing tricks, bank clips for signature moves.
9. Arc order and length in episodes, types rotated.
10. Episodes 1 to 3 as the pilot block: humiliation, refusal to quit, first win, first vote.
11. Branch budget: one fork per episode, options per vote (2 to 3, node cap 3), which beats get High votes.
12. How consequences show and whether splits are published.
13. What the show avoids on screen, and the cut-away recipe.
14. Vote-data review every 10 episodes, with fixes ready (new rival, format change, sharper villain).
15. How AI use is disclosed, how originality of designs is checked, and the content line (Break Free: mature, gore implied, no sexual content).
16. The soundtrack: which 8 to 12 cues, and the shared style sentence (built in ElevenLabs, `cards/audio.md`).
