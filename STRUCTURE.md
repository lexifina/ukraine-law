# Structure (Ukraine)

Names are transliterated Ukrainian (the national system of 2010), the language people search Ukrainian law in.

- `konstytutsiia/`: `preambula.md`, `stattia-001.md` ... `stattia-161.md`, `perekhidni-polozhennia.md`
  (Конституція України, 28 June 1996).
- `kodeksy/<code>/stattia-NNNN.md`: one file per article, e.g. `kodeksy/tsyvilnyi-kodeks/stattia-0001.md`.
  Articles with an added number: `stattia-0111-1.md` (Стаття 111-1). One folder per code:
  tsyvilnyi-kodeks, kryminalnyi-kodeks, kryminalnyi-protsesualnyi-kodeks, tsyvilnyi-protsesualnyi-kodeks,
  kodeks-zakoniv-pro-pratsiu, kodeks-pro-administratyvni-pravoporushennia, simeinyi-kodeks, zemelnyi-kodeks,
  kodeks-administratyvnoho-sudochynstva, hospodarskyi-protsesualnyi-kodeks, podatkovyi-kodeks, mytnyi-kodeks,
  biudzhetnyi-kodeks, zhytlovyi-kodeks and the others. A repealed code carries its year:
  `kodeksy/hospodarskyi-kodeks-2003/` (lost force 28 August 2025), `kodeksy/mytnyi-kodeks-2002/`.
- `zakony/<year>/<number>-<title>/stattia-NNN.md`: laws in force, by the year adopted, e.g.
  `zakony/1997/280-97-vr-mistseve-samovriaduvannia-v-ukraini/` (Закон від 21.05.1997 № 280/97-ВР
  "Про місцеве самоврядування в Україні"). No year folder holds more than 1,000 laws.
- In every act folder: `preambula.md` (title, publication notes, preamble: everything before the first heading or
  article), a file for text under a heading outside any article (`prykintsevi-polozhennia.md`,
  `prykintsevi-ta-perekhidni-polozhennia.md`), `struktura.md` (the books, sections and chapters, each with its first
  article) and `README.md` (every edition with its in-force day and basis). An act with no articles is one file,
  `tekst.md`.
- Order of the build: the Constitution, the codes (core codes first), then the laws in force; the codes and the laws
  run side by side.

Each article file: `# Стаття N` on the first line, the article title on the second, then one paragraph per line, as
the Verkhovna Rada's plain text gives them, editorial notes in braces included.

Commits: one per edition (редакція) whose text differs from the one before, dated 12:00 Europe/Kyiv on the day the
edition applies from ("редакція від"). The first text of an act is dated by the "набрання чинності" (or "введення в
дію") event in the act's card; where that day is not before the next edition, the adopted text never applied as such
and the next edition is the first commit. Author: the act named as the edition's basis (підстава), e.g.
`Закон № 2222-IV від 08.12.2004 <2222-15@zakon.rada.gov.ua.invalid>` (the e-mail is its register number); the first
text is authored by the act itself; an edition with no basis named is credited to the publisher. Trailers: `Kind`
(first-version, edition, repeal), `In-force`, `In-force-basis`, `Source`, `Text-source`, `Act-path`, `Edition`,
`Amending-act`. Editions after today and undated future editions are left out until in force. A repealed act ends
with a commit deleting its files on the day it lost force. Acts are appended one after another, so commit dates are in
order within an act, not across the whole log; the five acts first built on 2026-10-30 with one version each were
renamed into this layout (one rename-only commit) and then given their full history.

corpus.json: `"corpus": "ua/national/acts"`.

Held for now: Verkhovna Rada resolutions (постанови), presidential decrees and Cabinet acts; the 1960 Criminal and
Criminal Procedure Codes and the 1963 Civil Procedure Code, which the database splits over several documents.
