# How this repository was made (Ukraine)

## Sources

| Source | Address | Used for | Terms |
| --- | --- | --- | --- |
| Verkhovna Rada of Ukraine: open data portal, Законодавство України | <https://data.rada.gov.ua/laws/show/>`<number>/ed<YYYYMMDD>.txt` | the text of every edition | open data, free reuse with the source named; CC BY 4.0 |
| The same portal: bulk lists | <https://data.rada.gov.ua/ogd/zak/laws/data/csv/> (`doc`, `doc-update`, `ist`, `typ`, `stan`) | which acts exist, their status, every edition date, each edition's basis, entry into force and loss of force | as above |
| Законодавство України (the web database) | <https://zakon.rada.gov.ua/laws/show/>`<number>/ed<YYYYMMDD>` | the `Source:` link of every commit (the same edition as a web page) | as above |
| Internet Archive captures of zakon.rada.gov.ua (first build, 2026-10-30 only) | see the first five commits | one version each of five acts | official texts |

The portal's API terms (<https://data.rada.gov.ua/open/main/api/page3>) are kept: requests carry the User-Agent
`OpenData` (texts in TXT, cards and lists need no registration; the JSON full text needs a registered IP and a token
and is not used); one request at a time, 5-7 seconds apart at random (the terms allow up to 60 a minute); at most
190 MB and 95,000 requests a day (the limits are 200 MB and 100,000), counted per Kyiv day; the limits are never
asked for. On a 403 the run stops; on a 429, a 5xx or a timeout it backs off for 2, 10 and 30 minutes.

## Build

The runner is `scripts/ukraine-law/runner/` in the Lexifina working tree (not in this repository):
`ua_meta.py` reads the bulk lists, `ua_fetch.py` fetches and caches the texts within the terms above, `ua_parse.py`
splits a text into article files, `ua_build.py run` builds the commits and pushes them.

1. The act lists come from the bulk card file: the Constitution (254к/96-вр); every code (type "Кодекс України"
   from the Verkhovna Rada or the Verkhovna Rada of the Ukrainian SSR), the core codes first, then the other codes in
   force, then repealed codes; every law in force (type "Закон", status чинний, набирає чинності, частково набрав
   чинності, дію зупинено or відновлено, втратив чинність крім окремих положень), base laws before amending and
   ratifying laws, most-amended first.
2. For each act, the editions are the dates the bulk edition list gives it; each edition's basis is the act's history
   entry of that date. Editions after today (Kyiv) and undated future editions are left out.
3. Each edition's plain text is split into `stattia-N.md` files (see `STRUCTURE.md`). An edition whose text is the
   same as the one before makes no commit.
4. The first text is dated by the act's "набрання чинності" or "введення в дію" event; if that day is not before
   the next edition, the adopted text is skipped. A repealed act gets a final commit deleting its files on the day
   of its "втрата чинності" event.
5. The Code of Administrative Offences is one document from 07.05.2017 (8073-10) and two before it (80731-10, articles
   1-212, and 80732-10, articles 213-330); before that day each commit holds the two parts as they stood on its day.
6. Commits are written with `git fast-import` on top of the published `main`, pushed fast-forward about every 30
   minutes, and checked with `git ls-remote`. History is never rewritten.

Progress, held editions and the commits of each push are in the runner's `state.json` and `progress.log`.

## Not in it yet

Verkhovna Rada resolutions, presidential decrees, Cabinet of Ministers acts and other by-laws; the Soviet-era codes
the database splits over several documents (the 1960 Criminal and Criminal Procedure Codes, the 1963 Civil Procedure
Code); case law.

No AI model wrote, translated or corrected legal text, and none runs when the history is built; the scripts were
written by an AI model.
