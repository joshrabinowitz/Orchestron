# Orrrchestra: context as of 2026-12-26

Phase: design, still brainstorming. There is no design doc yet and no app code.
Workflow rules are in `AGENTS.md`.

## The concept (from the user's chat with a friend)

There's an orchestra pit, 

An  art idea about an orchestra of AI musicians, led by a conductor. 
This is an art piece.

- Musicians: each instrument is played by its own entity, with its own style,
  training, and special skills. Entities might create their own look.

- There is an advanced Entity that is the Conductor, we plan 
  to add a human conductor concept later.

- Arc: rehearsals refine a piece, then it is performed.

- Music: we suggest it starts from public domain MIDI of well-known classics. The bots
  embellish, subtract, and improvise, based on the piece and on the bots' and
  composer's desires, skills, and styles.

- The players should be able to detect off notes in the midi files in 
  addition to sometimes playing them and deciding to keep or drop the changes. 
  The conductor may also get involved in any aspectof changing the music. 

- Look: an orchestra pit, possibly 3D. Each player has a music stand and appears
  at their seat as a projection. Other ideas raised: for the AI, TV screens 
  (Nam June Paik), flat surfaces with projections, player-shaped surfaces, 
  perhaps a mannequin with a projected moving face (Laurie Anderson). 
  It could also all be on one screen, or a series of small multiples like a massive
  zoom call (Tufte).

Other proposals:

- Play music live, note by note, so bots can respond to the conductor.

- Improvise with musical rules plus bot personality, not a generative AI model.

- Platform: Website.

- The friend was still thinking about what the player controls.

### Pieces (hand-picked by the user)

1. In the Hall of the Mountain King, Grieg (the theme)
2. Toccata and Fugue in D minor, Bach
3. Für Elise, Beethoven
4. Symphony No. 5, Beethoven
5. Moonlight Sonata, Beethoven
6. Gymnopédie No. 1, Satie
7. Eine kleine Nachtmusik, Mozart
8. Air on the G String, Bach
9. Flight of the Bumblebee, Rimsky-Korsakov
10. Symphony No. 7, Allegretto, Beethoven

Music notes:
- A MIDI file can have its own copyright even when the composition is public
  domain. Check each file or make our own.
- 2, 3, 5, and 6 are solo keyboard pieces and need orchestral arrangements.
- Star Wars and Talking Heads were mentioned but need licenses. Proposed: leave
  them out of the first version.

## Toolkits we thought related to only iphone. (proposals; the user has not chosen any)

GitHub licenses and activity were checked 2026-12-26. Nothing has been built or
tested.

Proposed core:
- Godot (MIT): game engine. 4.8 is current.
- sfizz (BSD-2): plays sampled instruments. Needs a connector to Godot.
- VSCO 2 Community Edition (CC0): orchestral samples. Archived.

Proposed helpers:
- LimboAI (MIT): bot behavior
- Phantom Camera (MIT): camera moves
- godot-midi (MIT): MIDI file reading
- music21 (BSD-3): score analysis on the Mac, not the phone
- Mutopia: scores. Check each piece's license.
- GUT: Godot tests. GitHub reports no license; check it.

Only if the design needs them:
- MediaPipe (Apache-2.0): conducting by camera
- Dialogue Manager (MIT): musicians that talk
- godot-vrm (check license): VRM avatars
- Verovio (LGPL-3.0): sheet music on the stands
- SwiftGodotKit (MIT): Godot inside a Swift app

Advised against:
- OctopusKit: unmaintained and 2D only. Its author moved to Godot.
- Magenta RealTime: real-time use is documented for Apple Silicon Macs, not
  iPhones.
- NobodyWho: its Godot version has no iOS export.
- Sonatina Symphonic Orchestra: origin of some samples is unknown.
- FluidSynth: LGPL is awkward for App Store apps.
- Bevy: code-first Rust, a poor fit for an art-led project.
- AudioKit is a good choice only if we go all-Swift instead of Godot.


Godot on iOS (from its docs):
- Exports an Xcode project, which needs macOS and Xcode.
- The iOS simulator supports only the Compatibility renderer.
- C# export to iOS is experimental.
- Its docs advise against GDScript for real-time audio generation, for
  performance reasons.

## Next steps

1. Answer open questions 1 and 2, then cover the topics in 3.
2. Compare approaches and have the user pick one.
3. Write the design doc in `docs/superpowers/specs/` and get it approved.
4. Write the plan with `superpowers:writing-plans`.
