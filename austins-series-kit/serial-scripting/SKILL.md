---
name: serial-scripting
description: House point of view for scripting a daily vertical anime microdrama on Bitebox - write order, dialogue register, lines for animated mouths, narrator and announcer rules, cut density, one planned pause, captions, and a do/don't audit. Use when writing, revising or reviewing an episode script, a voice sheet, narration, or a pilot for a daily interactive anime or shonen-style series.
---

# Scripting a daily anime microdrama

This is how we write episodes. It has opinions on purpose, so every episode sounds like the same show and every script can be checked against the same list. Pair it with `bitebox-daily-series` (the series loop), `shonen-serial` (story engine) and `bitebox-creator` (`references/dialogue.md` for line craft, prompting and lip sync).

It distills two studies done for Break Free: a microdrama and shonen craft study (2026-12-10) and an anime script tone and pacing study (2026-12-11). Evidence levels are marked where they matter: **Sourced** (creator interviews, craft writers, measured data), **Lore** (practitioner consensus, fan analysis), **House** (our call, to test with vote and retention data). Change a House rule when the numbers say so, and log why.

## The point of view

1. **Blunt about stakes, quiet about feelings.** Threats, deals, goals, vows and the cliffhanger line are said out loud. Feelings and backstory live on faces, holds and music. (Sourced: the Cowboy Bebop writers cut lines the hero would never say; critics blame the live-action remake's failure on spelling feelings out. Microdrama states motives outright.)
2. **The hero is quiet; the talkers carry the load.** The lead speaks at turns and vows. A mouthy partner, the villain or the mentor carries exposition, jokes and swagger. (Lore: the Afro Samurai pattern, a near-silent lead next to a talker.)
3. **The want is on screen, never shouted.** The scoreboard (rank tag, day card) and other characters say the loud goal every episode. The hero gets at most one short, flat vow an episode. (House: shonen scoreboard in an adult register.)
4. **Narration is written last and earns its place.** Draft the episode with no narrator. Then add one or two lines that carry hidden knowledge, irony or the day's hook. If the episode plays the same without a line, cut it. (Sourced: McKee via Final Draft's narration rules.)
5. **The narrator can leave things out. He never misleads.** (Sourced: Knox's fair-play rules for detective fiction.)
6. **Cut at TV anime speed.** Aim for 20 to 30 felt cuts an episode. Split any clip over 8 s and keep one line per shot. Spend exactly one planned pause. (Lore: about 300 cuts per TV episode, roughly one every 4 s. A vertical anime app with long holds got called "slide shows".)
7. **One core suspense per episode, and the vote is about it.** (Lore: Chinese AI comic drama script guides; Sourced elsewhere in `shonen-serial`.)
8. **Write for a muted phone.** Every beat reads from face plus caption. One text element on screen at a time.

## Write order

Write in this order. It's the order that keeps an episode honest.

1. **Last beat and cliffhanger.** A new problem, never a postponed one. Its type differs from the last two episodes.
2. **The vote.** Two options (three at most), both a method or loyalty choice that never flips the hero's core, both visible within 1 s, both landing on one shared final image. Pick the idle default that keeps the story moving.
3. **The one core suspense** the episode opens and the vote answers.
4. **Beats.** Open on yesterday's last image and line (2 to 4 s), then the consequence by about 5 s. Episode 1 opens inside the conflict, on a face. Something changes every 15 to 30 s.
5. **Lines**, character by character, against each voice sheet's never-say list.
6. **Narration**, last, using the rules below.
7. **Announcer line**, if the show has one.
8. **Caption plan and sound plan**: four caption looks, one music mode per scene, the one pause.
9. **Audit** against `references/checklist.md`, then an economy pass on the vote alone (is one option obviously right? is a cosmetic choice dressed as weighty?).

Use `references/episode-template.md` for the file.

## Register

- **Blunt lines** go to talkers and villains: threats, bargains, rules, insults. Intent may be stated outright ("Go get me his patch").
- **Never** name a feeling ("I feel betrayed"), explain backstory in dialogue, or narrate the plot to the audience.
- **Menace gets quieter as it gets more dangerous.** The most powerful characters speak slowest and least. Loud characters stay loud; don't flatten a chaotic character for "tone". (Sourced: Chainsaw Man's quiet villain praised; its subdued lead criticized by fans.)
- **Levity**: one or two beats an episode, from a talker, early or just before violence. Never on the final beat or the cliffhanger. Characters never wink at the camera.
- **Each main has a never-say list.** One person holds the veto. A line that sounds cool but breaks the list goes.
- **Promises made in narration are series rules.** Log them in the canon ledger the day they're written. (Break Free: "First and last lie I ever told" means the hero never tells another spoken lie.)

## Lines for animated mouths

From dub writing practice (Sourced: ADR scripts mark open mouth, closed mouth and mouth not shown; dub directors favor natural English over literal sync).

- **On camera: 2 to 8 words**, contractions, one speaker on camera per shot.
- **Long or key lines go off-mouth**: a voice from off screen, the PA, a back to camera, the listener's face. This is also the cheapest fix for lip sync.
- **Write a shorter alternate** for any line whose clip might fail sync. Swap the line before you regenerate a clip five times.
- Caption lines run 6 to 9 words so they never wrap.
- Line craft, time slots and how to prompt a spoken line stay in `bitebox-creator` (`references/dialogue.md`).

## The narrator

For a retrospective narrator (an older hero telling the story):

- **Slot:** after the first turn (about 15 to 40 s in) or just before the vote card. Never in the first 3 s, over the vote hold, or inside a fight. (Lore: comic drama guides.)
- **Jobs allowed:** hidden knowledge, irony against the picture, the day's hook. Never describes the picture or covers a weak transition.
- **Delivery is cooler than the image.** When the action escalates, he doesn't.
- **Fair play:** he never states anything false and never voices surprise he didn't feel. The young hero on screen is never acted as confused about something he knows. Plant the clues for a reveal in picture and sound before it lands, and have the narrator own the omission once afterwards.
- **He survives, and viewers know it.** So the stakes of every cliffhanger are cost and other people.
- **Log every narrator claim** in the knowledge ledger. Fans read narration as a contract.

## The announcer

An in-world voice (PA, commentator, MC) gets **one line an episode at most**: a rule, a time, a score, or warm menace that plays against the picture. Never plot explanation, never fight hype. Give it a speaker icon and its own caption look so muted viewers know who's talking. (Lore: tournament MCs work as relief and scoreboard; the risk is becoming an exposition channel.)

## Pacing

- **Felt cuts: 20 to 30 an episode.** Ten single-shot clips in 100 s is about 10 s a shot, twice as slow as TV anime. Split clips into shots in the prompt or the edit.
- **Never two long holds on the same face back to back.** Vary shot length.
- **One planned pause** per episode: 0.5 to 1.5 s with the music dropped, right before the cliffhanger beat. (Sourced: Miyazaki on *ma*, the deliberate pause.)
- **Two music modes.** Swing the beat loosely under talk and scheming. Lock only the two or three biggest hits to the beat, with 2 to 4 flash frames added in the edit. (Sourced: Watanabe's loose scoring in Samurai Champloo; tight beat-sync is fan-edit grammar.) If the cue exists first, write clip lengths to bar lengths.
- **Hide clip seams with match cuts**: the last frame of one clip rhymes with the first of the next, especially for flashbacks and time jumps. Never jump time with a narrator line. (Sourced: Satoshi Kon's match cuts.)
- **Crowd reactions**: one 1 to 2 s shot to show scale, never to explain rules.
- **Compressed episode furniture**: the title is a 1 to 2 s sound-logo sting; the vote card is the next-episode preview; no eyecatch or recap card.

## Vertical and sound-off

- Faces in the upper middle of the 9:16 frame. Platform buttons and captions cover the bottom 20 to 30%: nothing important there, and nothing at all under a vote hold.
- Stack two-shots over a shoulder. Avoid side-by-side face-offs and held wides. Use tall axes: tiers, stairwells, top-down.
- **Four caption looks** where the show has them: dialogue, off-screen authority voice, narrator, announcer. One text element at a time; never stack a day card, an announcer caption and a dialogue caption in one shot.
- Disclose AI use plainly (a small corner tag and the post description). Audiences punish hiding it more than using it. (Sourced: 2025 to 2026 backlash cases.)

## Checking a script

Run `references/checklist.md` row by row. Then cover the names and read the lines: if you can't tell who's talking, rewrite. `references/worked-example.md` shows a Break Free pilot excerpt with the audit calls that shaped it.
