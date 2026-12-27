# Design: click a musician, and a Vocal conductor

> Written at the time, so some details have changed since. Current decisions: `CONCEPT.md`.

Status: the clicks were approved by the user on 2026-12-27. The user asked for "a conductor that favors the human voice"
the same day; its details are Claude's proposal.

## 1. Clicking a musician

Each click, Enter, or Space moves a musician to the next state: enabled, disabled, lead, then enabled again. This replaces the
conductor noticing the player.

| State | Look | Label under the name |
|---|---|---|
| Enabled | as before | their usual mood |
| Disabled | dimmed, at rest | "sitting out" |
| Lead | gold spotlight and ring | "leading" |

- The look changes at once; the music and the conductor's words follow about a third of a second later, so clicking quickly
  past "disabled" is silent. The music keeps its place.
- **Disabled:** they never play, and a note they are holding fades out. If they had the tune, another player takes it, moved into
  that player's range. If everyone is disabled, the piece runs on in silence.
- **Lead:** any number at once (changed by the user after v0.2.8). They don't play the same thing: the first keeps their usual line, and
  each of the others takes a different written line, or harmony if none is left. They play louder, at any intensity and with any conductor.
  If their written part leaves them silent for over two seconds in a section, they play the tune in their own range. The timpani
  play the bass line's rhythm instead. Where that also rests, they fill in from their own part or the low strings.
- States last when the piece or conductor changes, but not after a reload. Singers and the celesta work the same way.

## 2. The Vocal conductor

Changed by the user after v0.2.8: singers only sing long, held, single notes, with every conductor, and the soprano is removed.

In every piece the baritone holds long notes, about two to six seconds each, around the tune. He rests every other phrase, except
at the peaks. The notes come from the tune, choosing long ones that fit the harmony. The instruments carry the tune itself, over a smaller, softer, joined-up orchestra. The other
conductors keep him to featured moments in four slow pieces.

## Approaches

- **Clicks:** change who plays where the page already decides it, so the tune, cues, hands, and rests all follow (chosen by the
  user). Muting sounds is simpler, but nobody would take over the tune, and muted players would still mime.
- **Vocal:** move the tune into the singers' range as the page builds each section (chosen; the clicks need the same code). Writing
  parts by hand for seven more pieces would be more refined, and could replace this later.

## Checks

Traditional with nobody clicked must produce the same notes, times, and volumes as v0.2.7. Every player as lead, and disabled, in every piece.
Then the user listens.
