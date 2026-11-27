# Ukraine: law history in git

**English** · **[Або читайте українською](README.md)**

<picture>
<source media="(prefers-color-scheme: dark)" srcset="data/effort-dark.svg">
<img alt="Ukrainian law in this repository: what it holds, changes by the year they took effect, completeness against the official sources, and the correctness of what is held" src="data/effort-light.svg" width="880">
</picture>

The law of Ukraine as a git history: one file per article, one commit per version on the day it took effect, and the act that made each change as the commit's author (the publisher, for the oldest version available). `git blame` names the version behind every line; `git log` lists every change to an article; picking a date gives the text in force that day.

Part of [lexifina/global-law](https://github.com/lexifina/global-law), one git history for every country's law: this is Ukraine's national law, which global-law reads at `ukraine/national/acts/`.

**What is in it now:** the Constitution with all ten of its editions (1996 to 2020), and the codes with every edition the Verkhovna Rada's database holds, added code by code from the Civil Code on; the 6,824 laws in force follow, every edition each. The build is running; [`REPRODUCE.md`](REPRODUCE.md) says how it is made and [`STRUCTURE.md`](STRUCTURE.md) how it is laid out.

Each act is a folder (`kodeksy/kodeks-zakoniv-pro-pratsiu/` is the Кодекс законів про працю України, the Labour Code, 322-VIII of 10 December 1971; laws are in `zakony/<year>/`) with one file per article (`stattia-0001.md`; `stattia-0002-1.md` is Article 2-1) and one for its final or transitional provisions; the folder's `README.md` lists its editions.

The text is in Ukrainian, as zakon.rada.gov.ua publishes it. An English translation is not part of this record.

## Questions as git commands

| Question | Command |
| --- | --- |
| Every change to Article 1 of the Labour Code | `git log -p --word-diff -- kodeksy/kodeks-zakoniv-pro-pratsiu/stattia-0001.md` |
| Which act wrote each line of Article 1? | `git blame kodeksy/kodeks-zakoniv-pro-pratsiu/stattia-0001.md` |
| Every version of the Labour Code, with the day each took effect | `git log --format="%h %(trailers:key=In-force,valueonly,separator=) %an" -- kodeksy/kodeks-zakoniv-pro-pratsiu ':!kodeksy/kodeks-zakoniv-pro-pratsiu/README.md'` |
| Article 1 as in force on 1 November 2026 | `python tools/on.py 2026-11-01 kodeksy/kodeks-zakoniv-pro-pratsiu stattia-0001` |

**Outside git**, we also host this record publicly, for free:

- **[Ask Claude about Ukrainian law](https://global-law.lexifina.com/v1/try_claude?country=ukraine)**: opens Claude with a first question ready.
- **[Ask ChatGPT](https://global-law.lexifina.com/v1/try_chatgpt?country=ukraine)**: the same question in ChatGPT.
- **[Search Ukrainian law on our site](https://lexifina.com/law?country=ukraine&q=%D1%89%D0%BE%D1%80%D1%96%D1%87%D0%BD%D0%B0+%D0%B2%D1%96%D0%B4%D0%BF%D1%83%D1%81%D1%82%D0%BA%D0%B0)**: a search for "щорічна відпустка" (annual leave), with each provision's text and its versions, no account needed.
- **[Developer REST API](https://global-law.lexifina.com/v1/search_law?query=%D1%89%D0%BE%D1%80%D1%96%D1%87%D0%BD%D0%B0+%D0%B2%D1%96%D0%B4%D0%BF%D1%83%D1%81%D1%82%D0%BA%D0%B0&jurisdiction=ukraine)**: the same search as JSON, with no key. See the [documentation here](https://lexifina.com/api/global-law).

Both assistants read the record through the free Global law connector (MCP, `https://global-law.lexifina.com/mcp`); the first time, the chat gives you the link that adds it. Ask in Ukrainian or in English.

**Host it yourself easily.** All it takes is git and Python, and the tools run on your machine:

```sh
git clone --depth 1 https://github.com/lexifina/global-law && cd global-law
python3 tools/countries.py add ukraine/national/acts
python3 tools/law.py show 2026-11-01 ukraine/national/acts/kodeksy/kodeks-zakoniv-pro-pratsiu/stattia-0001.md
```

Opened in Claude Code, Cursor, VS Code or Codex, the clone also starts a local MCP server with the same tools ([MCP.md](https://github.com/lexifina/global-law/blob/main/MCP.md)).

## Dates

Each commit is dated at noon, Europe/Kyiv, on the day the version took effect, and carries it in its `In-force:` trailer:

- each version is an edition zakon.rada.gov.ua shows ("Редакція від ..."), dated as the site dates it: from the day the law or decision that made it took effect, which the commit message names (the Constitution's edition of 1 January 2020 has basis Law 27-IX of 3 September 2019);
- an act's first text is dated by the day it entered into force, as its card in the database gives it ("набрання чинності"); editions after today are left out until they take effect.

Each edition is credited to the law or decision named as its basis (підстава); the first text is credited to the act itself, and an edition with no basis named to the publisher, the Verkhovna Rada of Ukraine (Zakonodavstvo Ukrainy). The five acts of the first build (2026-10-30) also keep their first single version, credited to the publisher.

## How it is checked

- Every edition is the publisher's own plain text of that edition, fetched from the Verkhovna Rada's open data portal; each commit names it in `Text-source:` and the same edition on zakon.rada.gov.ua in `Source:`.
- History is append-only: no merge commits, commit dates never go backwards, no commit dated in the future, and every commit's trailers parse.
- The wording of the law is not changed: the site's editorial notes in braces and the list of amending laws are kept as the publisher gives them, and the headings of books, sections and chapters are in each act's `struktura.md` (see `LICENSE`).
- [vulnerabilities/](vulnerabilities/README.en.md): possible drafting mistakes in this law, found by global-law's detectors and checked by hand. Not run yet.

## What it does not show

- **Future editions.** Editions the database already holds for days after today are left out until they take effect.
- **Which law made each change.** Where one edition carries several laws, the commit names the first as author and all of them in `Amending-act:`.
- **Other law.** No Verkhovna Rada resolutions, presidential decrees, Cabinet acts or other by-laws, local acts, case law or treaties yet. The Commercial Code (Господарський кодекс) is here as history only: it ceased to be in force on 28 August 2025.
- **Headings and notes.** Articles 121-123 of the Constitution were repealed with Chapter VII in 2016 and are not in the text.

## Sources

| Source | Kind | Past versions | Notes |
| --- | --- | --- | --- |
| [Законодавство України](https://zakon.rada.gov.ua) (Verkhovna Rada of Ukraine) | Official legislation database | every edition the database holds | Read from the Verkhovna Rada's open data portal ([data.rada.gov.ua](https://data.rada.gov.ua)) within its API terms; the first build's five versions from Internet Archive captures of October 2026 |

## Licence

See [`LICENSE`](LICENSE). The text of a law is an official document; the Verkhovna Rada publishes its open data under CC BY 4.0, and `LICENSE` gives the attribution. Lexifina's own contributions (the arrangement of the history, the commit messages, the tables and the tools) are CC0 1.0.

No AI model wrote, translated or corrected legal text, and none runs when the history is built; the scripts were written by an AI model (see [`REPRODUCE.md`](REPRODUCE.md)).

## Visualisations

- [visualisations/](visualisations/README.en.md): charts drawn from this repository. Not drawn yet.

## More

From [lexifina/global-law](https://github.com/lexifina/global-law):

- [FEATURES.md](https://github.com/lexifina/global-law/blob/main/FEATURES.md): every feature, and what every corpus must support (`git blame`, `law.py`, the MCP tools)
- [FAQ.md](https://github.com/lexifina/global-law/blob/main/FAQ.md): questions and answers · [CONTRIBUTING.md](https://github.com/lexifina/global-law/blob/main/CONTRIBUTING.md): proposing changes · [MCP.md](https://github.com/lexifina/global-law/blob/main/MCP.md): the MCP server · [REPRODUCE.md](https://github.com/lexifina/global-law/blob/main/REPRODUCE.md): how it was built · [CHANGELOG.md](https://github.com/lexifina/global-law/blob/main/CHANGELOG.md)
- [FRESHNESS.md](https://github.com/lexifina/global-law/blob/main/FRESHNESS.md): how current each corpus is · [Monitoring](https://github.com/lexifina/global-law/tree/main/monitoring): whether updates are running · [WATCHING.md](https://github.com/lexifina/global-law/blob/main/WATCHING.md): how each official source is watched for changes
- [performance/](https://github.com/lexifina/global-law/tree/main/performance): how fast the tools are, measured
- [visualisations/](https://github.com/lexifina/global-law/tree/main/visualisations): charts and bridges across the world's law
- [Vulnerabilities](https://github.com/lexifina/global-law/tree/main/vulnerabilities): mistakes in legislation as published
