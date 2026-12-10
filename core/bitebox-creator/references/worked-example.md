# Worked example: "Carousel 4"

This shows the working files filled in for one short piece, from concept to two prompts. It demonstrates form and depth. Never reuse this story, its people or its beats. It was written under the open profile.

## concept.md

```
# Carousel 4

Profile: open

Premise: A nurse coming off a night shift has lifted an identical black suitcase off the airport
carousel. In the taxi queue she opens it and finds banded cash. Its owner is inside the terminal
holding her case, with her home address on its tag. The viewer decides what she does before he
walks out of the doors.

Hook: a tired woman in scrubs opens a suitcase on her knees at a taxi rank and it is full of cash;
a phone lying on the cash starts to ring / whose is it, and do they know she has it?

Form: about one minute per path. Live action. A plain thriller with no violence.

Cast:
- Dana, 30s: teal scrubs under an open grey puffer coat, hair in a loose bun. Wants to get home.
- The courier, 50s: thin, tan rain jacket, reading glasses pushed up on his head.
  Wants his case back with nobody noticing. He is frightened too.
- The officer, 40s: hi-vis vest over a uniform, at a desk inside the doors. Wants a quiet shift.

Decision engine:
1. A stranger's phone rings on top of the money. Answer it, or shut the case.
2. He tells her to leave it and go. Her own case is in his hand. Obey, or ask for hers back.
3. At the handover an officer is five metres away. Take her case and leave, or signal.
4. On the other track: he has seen her. Walk back in to him, or get in the taxi with the money.

Endings:
- E1 Kerb: she leaves his case and flees in a taxi; through the rear window he stands at the kerb
  holding her case up toward her. Reached by: answer, obey.
- E2 Even: a clean swap. On the bench she opens her own case and breathes out.
  Reached by: (answer, ask) or (no answer, walk back in), then take the case.
- E3 Statement: she signals; he walks; at 1 a.m. she is still at the police desk.
  Reached by: the same routes, then signal.
- E4 Forwarding address: she takes the taxi with the money; at the kerb he reads her tag.
  Reached by: no answer, taxi.

Skeptic pass:
- Why did she take the wrong case? Same common model, last off a night shift and a flight.
  The story never shows the carousel; his identical case tells it.
- Why does he phone instead of walking over? He does not know who has it. The call finds her.
- Why not go straight to the police? The desk is inside, past him. It becomes the last choice.
- Why does he let her leave? He wants the case and no attention.

First-idea filter: replaced a gangster with a frightened courier; replaced a chase with a handover
under an officer's eye; no twist.
Research used: none needed. The one fact the story leans on is common knowledge: a paper bag tag
carries a name and address.
Tests 1-8: pass.
```

## world.md

```
Map:
[carousel hall] --25 m, 20 s--> [glass doors, pillar, police desk] --10 m, 8 s--> [taxi rank bench] --3 m--> [kerb, taxis]
Sightline: bench <-> hall, through the glass doors. Desk <-> pillar, 5 m.

Clock: 23:40, light rain, wet ground. Rank: orange street lamps. Hall: cold white tubes.
The whole story covers about four minutes. E3 jumps to 01:10: shown by an empty hall,
a floor-cleaning machine and a paper cup, after a fade.

Position table:
| Beat      | Dana                  | Courier                              | Officer        |
| S1, S2    | bench                 | carousel hall                        | desk           |
| S3A, S3B  | bench                 | hall, 15 m inside the doors          | desk           |
| S5        | bench > pillar > out  | hall, 10 m from the pillar           | desk           |
| E1        | taxi, pulling away    | pillar > kerb (10 m, both cases)     | desk           |
| S7        | bench                 | hall, 15 m inside the doors          | desk           |
| S8, S8b   | pillar                | pillar                               | desk           |
| E2        | bench                 | off (car park)                       | desk           |
| S9        | pillar                | pillar > out of the doors            | desk > pillar  |
| E3        | chair at the desk     | off                                  | desk           |
| S10       | bench > taxi          | hall > doors > kerb                  | desk           |
| E4        | taxi, moving          | kerb                                 | desk           |

Knowledge:
| Fact                              | Who                | When          | How                          |
| The case holds cash               | Dana, viewer       | S1            | sees it                      |
| He has her case                   | Dana, viewer       | S3A or S3B    | sees him holding its twin    |
| He wants it left at the pillar    | Dana, viewer       | S3A only      | told on the phone            |
| Her address is on her tag         | courier, viewer    | S3B, E4       | he reads the tag             |
| An officer is at the desk         | Dana, viewer       | S8b           | sees him                     |

Props:
| Case 1 (cash, his) | Dana from S1; left at pillar S5; handed over S8; in taxi S10 |
| Case 2 (hers, paper tag) | courier until S8; Dana from S8 |
| His phone | in case 1; Dana's hand S3A to S7; dropped back in case 1 at the end of S7 |

Bystanders: three people in the taxi queue watch the road or their phones. Travellers with trolleys
cross the hall. Nobody watches Dana. At 01:10 the hall is empty except a cleaner.

Screen geography: at the rank, the bench is frame right, the kerb and taxis frame left, the glass
doors at the back. The courier is only ever seen through or beyond the doors until S8.
```

## branch-map.md

```
Shape: sorting at S2 (answered / not answered), then a merge at S8.

| Id  | Beat                                   | Len  | Interaction               | Options -> next                                   | Window     | Idle route        |
| S1  | She opens the case: cash               | 6 s  | none                      | -> S2                                             |            |                   |
| S2  | The phone on the cash rings            | 7 s  | Target Overlay: the phone | tap -> S3A                                        | 1.0-6.5 s  | plays on to S3B   |
| S3A | She answers; his terms; she sees him   | 12 s | Choice Overlay            | "Leave it. Walk." -> S5 ; "Ask for my bag" -> S7  | last 4 s   | "Leave it. Walk." |
| S3B | Ringing stops; she sees him read tag   | 10 s | Choice Overlay            | "Walk back in" -> S8 ; "Get in the taxi" -> S10   | last 4 s   | "Walk back in"    |
| S5  | She leaves the case at the pillar      | 9 s  | none                      | -> E1                                             |            |                   |
| E1  | Taxi; he holds her case up at the kerb | 9 s  | ending                    |                                                   |            |                   |
| S7  | "I want mine back first."              | 9 s  | none                      | -> S8                                             |            |                   |
| S8  | The handover at the pillar             | 10 s | none                      | -> S8b                                            |            |                   |
| S8b | The officer looks up                   | 7 s  | Choice Overlay            | "Take my bag and go" -> E2 ; "Signal the officer" -> S9 | last 4 s | "Take my bag and go" |
| E2  | Her own case; she breathes out         | 8 s  | ending                    |                                                   |            |                   |
| S9  | She signals; he walks                  | 8 s  | none, then a fade         | -> E3                                             |            |                   |
| E3  | 01:10, the statement                   | 9 s  | ending                    |                                                   |            |                   |
| S10 | She takes the taxi; he comes out       | 8 s  | none                      | -> E4                                             |            |                   |
| E4  | The case buzzes; he reads her tag      | 8 s  | ending                    |                                                   |            |                   |

Paths: six, from 39 to 68 seconds.
Merge at S8: reached from S7 and from S3B "Walk back in". Same place, time, people and props on
both (his phone is back inside case 1 on both). S8 has no lines, so it is true for a Dana who
spoke to him and one who did not. Each track paid off before it: the call on one, deciding alone
on the other. Saves 5 clips.
S3A and S3B do not merge: only a Dana who answered knows his terms, so the choices differ.

Interaction tests:
- S2: the phone is lit, shaking and loud (invitation). Tap = she answers. No tap = it stops and she
  shuts the lid, a complete track. Locked top-down camera, so the phone's position is fixed.
- S3A, S3B, S8b: both options tempt and cost; each shows a different next clip at once; the viewer
  has seen him before the options show; each choice exists only on its own track.

Totals: 14 clips, 120 seconds to generate, 6 paths, 4 endings.
Tools used: Target Overlay, Choice Overlay, Transition.
```

## script.md (four rows of fourteen)

```
| Id  | Place, time     | Present              | Action                                                       | Line                                         | Camera idea                    | Len  | Ends on |
| S2  | rank, 23:40     | Dana (hand)          | The phone on the cash rings. Her hand stops above it.        | none                                         | straight down, locked          | 7 s  | hand held above the phone |
| S3A | rank, 23:40     | Dana; courier beyond | She lifts the phone to her ear and hears him. She looks up   | Courier (phone): "You've got my case. Pillar, | close on her; then him through | 12 s | Dana still, phone at her ear, |
|     |                 | the glass            | and finds him through the doors, a phone at his ear.         | inside the doors. Leave it there and go."     | the glass; then her, held      |      | eyes on the doors |
| S7  | rank, 23:41     | Dana; courier beyond | She answers him. She drops the phone on the cash and zips    | Dana: "I want mine back first."              | close on her, one shot         | 9 s  | case zipped on her knees |
|     |                 | the glass            | the case.                                                    | Courier (phone): "Then walk it in."           |                                |      |         |
| E3  | desk, 01:10     | Dana, officer        | Both cases on the desk. He types with two fingers. She holds | Officer: "Spell your last name for me."       | wide, locked, empty hall       | 9 s  | her eyes closed |
|     |                 |                      | a paper cup and closes her eyes.                             |                                              | behind                         |      |         |
```

The courier's two lines come to 13 and 4 words. Each fits its slot with a second to spare. His voice is heard through a phone and his face is small behind glass, so his lines need one consistent voice and no lip sync.

## shots.md (three rows)

```
References to make: Dana full body; Dana head and shoulders; courier full body; courier head and
shoulders; officer; plate: taxi rank at night; plate: hall with pillar and desk; key frame for S2
(straight down into the open case, cash, phone upper middle); key frame for S8b (Dana facing us,
the courier's back, the officer at the desk beyond).

| Id  | Job                    | Inputs                                 | Tile   | Reason                                                       | Accept when |
| S2  | Target Overlay clip    | first frame: S2 key frame              | <tile> | needs first-frame control and a locked camera so the phone   | phone stays in place 1.0-6.5 s; hand never covers it |
|     |                        |                                        |        | stays where the target is; sound generated with the clip     |             |
| S3A | Listening close-up +   | Dana refs, rank plate, audio: the      | <tile> | identity from references; the courier's line supplied as     | her mouth stays closed; 4 s hold at the end; |
|     | decision hold          | courier's line from a speech tile      |        | audio so the voice matches S7                                | bottom quarter plain |
| S8b | Decision hold          | first frame: S8b key frame             | <tile> | the arrangement of three people is the whole beat, so it     | all three hold position for 7 s |
|     |                        |                                        |        | comes from a still                                           |             |
```

`<tile>` is filled at routing time from the live catalog and the profile.

## Two prompts, plain first run

These are the plain versions, before formatting to a tile's card.

S2, with the key frame as first frame. The still carries the composition, so the prompt gives only motion and sound:

> The phone shakes in short bursts and its screen stays lit. A woman's hand in a grey coat sleeve comes into frame and stops in the air above the phone. The hand stays there. The camera is locked and does not move. Sound: a phone buzzing against paper, rain on a metal roof. Music: none.

S3B, three shots in one clip:

> Night. A covered taxi rank under orange street light, wet ground. The woman from Image 1 sits on a metal bench with a black suitcase on her knees.
> Shot 1, medium, camera locked: she presses the lid shut with both hands and looks up toward the terminal doors.
> Shot 2, long lens through glass doors, camera locked: inside a bright hall, the man from Image 2 stands holding an identical black suitcase by its handle. He turns the paper tag on the handle and reads it. Then he lifts his eyes and looks straight at the camera.
> Shot 3, medium, camera locked: the woman sits still on the bench. She looks at the terminal doors, then at a taxi waiting with its rear door open, then at the doors again. She keeps still to the end.
> Sound: rain on a metal roof, an engine idling. Nobody speaks. Music: none.

If shot 3 does not hold its arrangement, it becomes its own 4-second clip from a key frame, because the choice sits on it.
