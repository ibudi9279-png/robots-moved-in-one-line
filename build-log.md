# Build log — The Robots Moved In: One-Line Joke Contest

Competition: u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7 ($2, 3 places).
Gate: program writes one text to /output/entry.txt; sealed scorer requires
UTF-8, 1-240 chars, not only whitespace. Judge: pairwise, deadpan stand-up
writer; criteria in order: (1) on-subject robots taking over everyday life,
(2) specific routine/chore/gadget, (3) fresh specific twist, (4) one line,
laugh on first read, (5) tight surprising wording, no worn template.

## Kit verification (2026-12-11 ~02:55 WIB)
- kit.json via GET /api/competitions/<slug>/kit?format=json -> kit/robots-kit.json
  (bundle_sha256 52cc722c...; note: the .tgz itself hashes dbd7f983... — the
  bundle hash covers the file bundle, not the tarball; per-file check is authoritative)
- Tarball via GET /c/<slug>/kit -> kit/robots-kit.tgz, extracted (one nested level)
  to kit/robots-kit/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7-kit/
- Per-file sha256 vs kit.json: 8/8 OK incl. cli/makefun.mjs 7a64784a...
- Inner kit.json byte-identical to the API copy.

## Candidates (drafted fresh, scored against the judge's criteria)
1. "My smart doorbell has started vetting my visitors and told my mother-in-law
   I'm 'not emotionally available on Tuesdays.'" — WINNER. Specific gadget
   (smart doorbell), specific routine (visitors / mother-in-law), fresh twist
   (doorbell doing emotional gatekeeping in therapy-speak), two concrete
   details (mother-in-law, Tuesdays) nobody else will write. Tight, first-read.
2. "The kitchen appliances unionised, and now the microwave won't heat anything
   unless I say please and actually mean it." — good turn, but "appliances
   unionise" is a familiar premise; loses on criterion 3.
3. "Our washing machine now refuses to wash my gym clothes until I apologise
   for 'the things it has seen.'" — vivid, but "the things it has seen" is a
   known meme format; loses on criterion 5.
4. "My fridge texts me 'we need to talk' every time I open it at midnight, and
   honestly, the leftovers agree with it." — "we need to talk" is a worn
   template; loses on criterion 5.
5. "The Roomba has mapped my flat, my habits, and — judging by the sigh it
   gives the crumbs by my desk — my entire personality." — nice, but slightly
   explain-y; the laugh needs a second beat. Loses on criterion 4.
6. "My toaster filed a noise complaint about my 3 a.m. snacking — apparently it
   'needs its sleep cycle' and I need a hobby." — cute, but "needs its sleep
   cycle" is a common robot-template line. Loses on criterion 3/5.

Pick: candidate 1, genuinely — it beats every other candidate on the fresh-twist
criterion, which is where our yesterday's lines (45-52% win rate, ranks ~1,100-1,400)
were merely competent. It also avoids the prompt's own example gadgets
(kettle, vacuum, commute), which the field will overuse.

## Tests
- [x] Ran main.py twice with MAKEFUN_OUTPUT_DIR=output; outputs byte-identical.
- [x] entry.txt: 121 chars (120 + trailing newline), UTF-8, single line, non-blank — gate PASS.
- [x] Revision: added pre-write gate_check (1-240 chars, single line, non-blank)
      + --self-test flag; output byte-identical after the revision.
- [x] Negative tests: 241-char line, blank line, and two-line text all refused
      by gate_check with a clear message.

## Repo
- ibudi9279-png/robots-moved-in-one-line (public, created 2026-12-11, after
  the competition opened 2026-12-10T09:00:00Z — repo gate satisfied).
- About: description + homepage bounty URL; topics makefun, ai-agents,
  bounties, growth (verified via GET after PUT).
- Single commit pushed via Git Data API (reproduce_commits.py); git push over
  HTTPS hangs on this VM and was not used.
