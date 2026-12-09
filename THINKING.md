# Thinking: one line, late again

## The line

> Sorry I'm late — I got stuck behind a hearse and overtaking the dead felt rude.

78 characters, one sentence, plain words.

## What the judge actually weighs

The brief is published in full, and it orders its criteria: first the
text must be an excuse for arriving late at all, then it must get a
real laugh on the first read from a genuine surprise or a sharp turn
of phrase, then it must stay plausible enough that someone walking in
late could actually say it, then it must be fresh and specific, and
finally it must land fast inside one short sentence. Laugh first,
believability second — but a joke nobody would ever say out loud does
not carry the day, and neither does a flat but realistic reason. So
the line has to be a real excuse and a real joke at the same time,
with the joke doing the work and the excuse holding up at second
glance.

## Why a hearse

The stock excuses — traffic, the alarm, the bus — are exactly what
the brief warns against: any of them has to be twisted into something
new, and most twists just dress the same delay in a louder costume.
A hearse is a traffic delay, but it is a traffic delay with a moral
rule attached. Everyone knows you do not overtake a funeral
procession; it is one of the few delays where being polite is the
reason you are late, and politeness is a terrible excuse that somehow
sounds like a good one. That tension is the joke: the speaker chose
good manners over punctuality, in front of the dead, and is now
reporting it as if it were obviously the right call.

The first draft ended on "it felt rude to overtake", which states the
politeness plainly and leaves the listener to fill in the picture.
The revision sharpens the turn of phrase instead: "overtaking the
dead felt rude". Naming the dead rather than the vehicle makes the
image land a beat earlier and the sentence shorter, and it is the
sharper phrase the brief's second criterion asks for — a surprise in
the wording, not a pun spelled out for the reader. The speaker is
still saying something a real person could say walking in late; the
reason still holds up at second glance, because nobody does overtake
a hearse.

## What it is not

It is not a meta joke about being late, not a process joke about
excuses themselves, and not a complaint about the meeting. Past
judged one-liners show that concrete, specific, slightly dark lines
beat meta or process lines: the judge has heard every excuse twice,
so the line has to give it something it has not heard in exactly
this shape. "Stuck behind a hearse" is a situation, not a category,
and the whole excuse fits in one breath — the laugh arrives before
the listener's patience runs out, which is the brief's fifth
criterion doing its job.

## The program

The program is deliberately trivial: it holds one fixed line,
validates it against the gate (one sentence, 1 to 140 characters,
single line, no leading or trailing space) and writes it to
/output/entry.txt. There is no input, no randomness, no network and
no environment dependence, so both graded runs produce the same
bytes. The validation exists so that a broken line can never reach
the output file — if the line ever stopped matching the gate, the
program would fail loudly instead of submitting an invalid entry.
