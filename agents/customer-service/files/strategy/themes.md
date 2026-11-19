# Themes

## Severity rules confirmed

(Dan writes a date under this heading when he is happy with the rules below. csat-inbox-sweep reads it. No routine ever writes it.)

## Global severity rules

Ordered. First match wins. Each carries an id that goes on every ticket line.

- data-or-privacy: critical. Data lost, exposed, or a privacy concern in their own words, including a key or password pasted into a public comment.
- misleading-claim: high. They say a demo claims something it does not do, in words like "fake", "not real", "random", "just a simulation", "misleading".
- money-wrong: critical. Money has left their account wrongly. Nothing is sold today, so this should not fire; it stays so a donation or a future sale is covered.
- paid-and-blocked: critical. They paid and cannot use what they paid for. Same note as money-wrong.
- second-contact: high. They have written about the same thing before and it is not fixed.
- broken-demo: normal. A demo does not load, freezes, or a button does nothing.
- wants-to-hire: normal. They ask for a custom build, a quote, or to use the work commercially.
- question: normal. A question about how a demo works or how to use it.
- request: low. A feature request, or a compliment with a question attached.
- no-product-content: low. Nothing about the demos in it.

## Staleness

A ticket with no reply after 3 days is marked stale. [shipped default, routines/csat-desk-intake/SKILL.md Step A7]

## Themes

These are built from the demos themselves, because no real complaint about them was found anywhere on 2026-10-23. csat-taxonomy-refresh replaces them with themes from real tickets.

## demo-wont-load: The demo shows a blank page or does not start
status: active
created: 2026-10-23
definition: a pen or a page does not render, stays blank, or throws an error
matches:
  blank page
  not loading
  does not work
  nothing happens
  stuck on loading
severity rule: broken-demo
default severity: normal
recurrence: 3 in 30 days [first guess, csat-taxonomy-refresh corrects it from tickets/tickets.jsonl]
examples: (filled by csat-taxonomy-refresh from real ticket ids)

## is-it-real-ai: Asking whether the AI or the figures are real
status: active
created: 2026-10-23
definition: the person asks or says the AI, the confidence figure, or the agent output is random, simulated, or fake
matches:
  is this real
  fake
  random
  simulation
  not real AI
  how does the AI work
severity rule: misleading-claim fires where they say it is misleading; question fires where they only ask
default severity: normal
recurrence: 2 in 30 days [first guess, csat-taxonomy-refresh corrects it from tickets/tickets.jsonl]
examples: (filled by csat-taxonomy-refresh from real ticket ids)

## reading-makes-no-sense: The oracle reading looks wrong or empty
status: active
created: 2026-10-23
definition: the hexagram, a changing line, or the interpretation is missing, repeated, or does not match the cast
matches:
  wrong hexagram
  no interpretation
  interpretation not available
  same reading
  changing lines missing
severity rule: broken-demo
default severity: normal
recurrence: 2 in 30 days [first guess, csat-taxonomy-refresh corrects it from tickets/tickets.jsonl]
examples: (filled by csat-taxonomy-refresh from real ticket ids)

## how-do-i-use-it: How to use a demo
status: active
created: 2026-10-23
definition: the person does not know what a demo is for or how to drive it
matches:
  how do I
  what does this do
  what is this
  how to use
severity rule: question
default severity: normal
recurrence: 3 in 30 days [first guess, csat-taxonomy-refresh corrects it from tickets/tickets.jsonl]
examples: (filled by csat-taxonomy-refresh from real ticket ids)

## can-i-use-the-code: Reuse, licence, or source questions
status: active
created: 2026-10-23
definition: the person asks to reuse, fork, embed, or license a demo, or asks where the source is
matches:
  can I use
  license
  source code
  fork
  embed
severity rule: question
default severity: normal
recurrence: 2 in 30 days [first guess, csat-taxonomy-refresh corrects it from tickets/tickets.jsonl]
examples: (filled by csat-taxonomy-refresh from real ticket ids)

## build-me-one: Asking Dan to build something
status: active
created: 2026-10-23
definition: a request for a custom build, a quote, or paid work
matches:
  can you build
  hire
  quote
  how much
  custom version
severity rule: wants-to-hire
default severity: normal
recurrence: 1 in 30 days [first guess, csat-taxonomy-refresh corrects it from tickets/tickets.jsonl]
examples: (filled by csat-taxonomy-refresh from real ticket ids)

## broken-on-phone: Layout or controls broken on a phone
status: active
created: 2026-10-23
definition: the demo renders badly or cannot be used on a mobile screen
matches:
  on my phone
  mobile
  cannot scroll
  cut off
severity rule: broken-demo
default severity: low
recurrence: 2 in 30 days [first guess, csat-taxonomy-refresh corrects it from tickets/tickets.jsonl]
examples: (filled by csat-taxonomy-refresh from real ticket ids)

## Corrections
