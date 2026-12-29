# 7. Output to the user · Presenter, channel adapters

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

Moved out of the root rules file: the root keeps the rule names and a link
here. Checks, limits and tags are here; **what `[verified]`, `[inherited]`,
`[taken on faith]` mean and how they are promoted is in the root file's
header**. References like "section" and "appendix, item N" point there too,
as do the checklists and the non-compliance table.


`[taken on faith]` — the whole section.

The log ("observability") is for the engineer, a notification
("observability") is for a person outside the dialogue, **output** is for a
person right now, in response to their action. Three different capabilities,
each with its own single entry point ("one capability").

**Nothing prints on its own.**
A use case returns a **result**, not a string and certainly not a finished
screen. Printing is done by a presenter called at the boundary, never by
the use case. Direct
printing from a use case is forbidden by a linter ("observability" — the
same ban): a use case that printed on its own can neither be tested without
capturing output, nor reused in another channel, nor translated ("language").

**The channel is an adapter; the form is its concern.** One result, many
representations: a messenger message, an HTML page, an API JSON response, a
table in a terminal, an email. Adding a channel is a new adapter, not an `if` in
the use case ("one capability", OCP). The adapter knows everything about its
channel that nobody else should know: length limit and markup, terminal width,
dark theme, `Accept` and `User-Agent`, emoji and unicode support. The split: the
presenter belongs to the module and builds the representation the channel works
with: for a person, words, assembled and localised; for a program, typed fields
and error codes, not localised ("external contract"). The adapter belongs to the
channel and owns the form — length, markup, width — which the presenter asks it
for.

**The format is chosen for the device, not for the code's author.**

- **a table is not a universal answer:** a narrow screen gets a "field: value"
  list, a wide one gets columns; the width comes from the channel, not from a
  constant, and an unknown width means the narrow form;
- **long content is cut by meaning**, not by characters: a message by
  paragraphs, a long list by pages with an explicit "showing N of M";
- **markup is a channel's capability, not a habit:** markdown, HTML, ANSI
  colour or bare text is chosen by the adapter; the use case knows nothing
  of markup;
- **colour and emoji are decoration, not meaning.** Meaning expressed only
  by colour is lost in a black-and-white terminal, for a colour-blind person
  and in a screen reader; a status is written as a word, colour only
  reinforces it;
- **numbers, dates, money go through the locale** ("language"); numbers are
  aligned by digit;
- **an empty reply is a reply too:** "nothing found" and what to do next, not
  a blank screen and not silence.

**An error is rendered as carefully as a success.**
To a person — what happened and what to do; to the engineer — an incident
identifier (`correlation_id`, "observability") under which the details sit
in the log. A stack trace and internal names never go outside ("security").

**Checked by tests, not by eye.** The presenter is an ordinary testable type: a
result in, a representation out. Snapshot comparison for every channel, for an
API including the types of the fields; narrow width, long text and an empty list
are mandatory cases, because that is exactly where it breaks.

---
