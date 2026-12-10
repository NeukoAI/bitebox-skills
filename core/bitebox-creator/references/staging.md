# World and staging: where everyone is, when, and what they know

Read this after the concept passes. Output: `world.md` (format in `worksheets.md`).

A viewer forgives a rough shot. They do not forgive a character who appears where they could not be, knows what they could not know, or holds a thing they never picked up. Those errors come from writing scene by scene with no model of the world. Build the model once, then write every scene from it.

## Contents

- The map
- The clock
- The position table
- The knowledge table
- The prop and state ledger
- World rules and bystanders
- Screen geography
- Joins and merges
- Done when

## The map

List every location as a node. Between nodes, write the distance or travel time and how one gets there. Mark sightlines: from where can a person see or hear what.

```
[carousel hall] --25 m, 20 s walk--> [sliding doors + police desk] --10 m--> [taxi rank]
sightline: taxi rank bench <-> carousel hall, through the glass doors
```

Keep it small. Four locations or fewer in a piece or an episode. Every location you add needs a plate, a light state and a reason. A series draws its locations from the writer's bible's places list.

## The clock

Give each beat a story time. Decide:

- the time of day, the light and the weather at each beat
- how long each stretch of the story takes in the world
- where time jumps, and what the viewer sees that tells them (a character lying down to rest, the sky changing, a transition)

A jump with no visible sign reads as a mistake.

Anything that moves through the world gets its own row on the clock: a fire, a flood, a cloud, a train, a pursuer. Write when it reaches each location. A threat that is absent when the character arrives and present a moment later, with no approach, breaks the scene.

## The position table

One row per beat, one column per character. Each cell is a location, or "off" with where they are.

Rules:

- A character can be in a scene only if the table puts them there.
- Between two cells, the travel time on the map must fit the time on the clock.
- A character who was sent elsewhere cannot also be following. Nobody trails their own errand.
- Check the table on every path. Branches put the same character in different places.

Before writing a shot, ask: could the camera see this person from here, now? If the answer needs an explanation, show the explanation or change the shot.

## The knowledge table

For each fact that matters to the plot, write who learns it, at which beat, and how (saw it, heard it, was told). A character acts only on what the table says they know. This catches the character who reacts to news nobody gave them, and the villain who knows the hero's plan for no reason.

The viewer has a row too. The viewer must hold what they need before any choice that depends on it.

## The prop and state ledger

For each prop that matters: who holds it at each beat, and the on-screen moment it was picked up, handed over, dropped or lost.

- A prop is found where such a thing would be. A crowbar in a workshop, not on a beach.
- A swap of weapon, bag or tool happens on screen.
- Name each prop once per scene. Two of the same object in one shot merge or multiply.

For each character, track state that persists: costume, dirt, wetness, wounds, what is in each hand. A change holds until the story changes it back. Keep one ledger per path where paths differ.

Drop any costume item or prop that will not hold between clips. If it is inconsistent or looks silly in the takes, the story is better without it.

For a series, this ledger becomes the per-episode continuity log (the `bitebox-daily-series` skill). Each episode starts by copying the previous episode's closing state, and ends by writing its own. Wounds, outfits, held items and powers carry across days.

## World rules and bystanders

- Write each special rule of the world once, in one sentence, and keep it on every path. Example: "The dead ignore anyone who smells like the dead."
- Decide what bystanders are doing at each location and time, given what they can see. In a disaster they run, carry children and look back. Calm crowds in a crisis are a known model default: state the behavior in the prompt.
- Background people react to loud, visible events. If a shot fired in a street changes nobody's behavior, the world is fake.

## Screen geography

- For each location, fix where the exits and the threat are, and write the room once as a map: door at one end, counter at the far end, window on the long wall.
- Keep screen direction: a character travelling toward the goal moves the same way across the frame in every clip, until the story turns them around on screen.
- Hills, stairs and drops go on the frame's vertical axis. Look up the slope or down it. Side views flip.
- State geography in the plan and build it into the reference still or a castless plate (the `castless-plate` skill). Micro-staging in a video prompt ("enters from the left, facing right") often produces nonsense. Let the still or plate carry the composition.
- When a position must be in the prompt, make it measurable against a landmark: "within 1 metre of the water tank", "back against the cell door", "standing directly under the stencilled number". Never near, beside, around or nearby.
- Write body facing and gaze as two facts when the relationship matters: "his body faces the stairwell door; his eyes are on Rin".
- In a multi-shot take, restate who is on the left and who is on the right in every shot, including added shots. Models reset staging at a cut unless told.

## Joins and merges

Every wire in the branch map is a cut between two clips. For each one, compare the outgoing state with the incoming state: place, time and light, who is present, costume and wounds, props in hand, screen direction.

- **After a choice**, each branch opens from the pose the decision clip ended on, with the chosen action already starting.
- **A merge clip must be true for every path that reaches it.** If one path left the character soaked, limping or carrying the gold, the merge clip shows that, or hides it for everyone, or the paths do not merge.
- **Chained clips** open on a cut to a new angle. Exact frame-to-frame matching across two generations is rare, and a new angle hides the difference.

## Done when

`world.md` holds the map with sightlines, the clock with every moving threat, the position table, the knowledge table, the prop and state ledger, and the world rules. Every beat has a location, a time and a list of who is present with the reason. Every join in the branch map has been compared and the mismatches fixed.
