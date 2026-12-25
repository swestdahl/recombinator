# The Assembly Line • 14 December 2026

Research candidates for controlled play. No changes to production or the frozen lists.

|Deck|v0.1 USD|v0.2 USD|Δ USD|Largest five lines, v0.2|Changes|
|---|---:|---:|---:|---:|---:|
|A Sharuum|159.24|151.67|−7.57|64.28|3|
|B Breya|194.55|154.38|−40.17|59.00|5|
|C Teshar|401.64|154.89|−246.75|81.93|4|
|D Glissa|171.11|150.29|−20.82|69.51|10|
|Total|926.54|611.23|−315.31| |22|

The spread is $4.60. C alone contributed $246.75 of savings. Its five largest original lines cost $280.97. All four now meet $135–165. The combined $600 objective is exceeded by $11.23. These are selected candidates, with no proof of optimal play balance.

## Evidence and reproduction

Recombinator gp-001-engine-assembly parent 24a16b917bdc7aebeef00db68a10c5aea2838c87. Baseline b8cfad2f1808c86791308390fb4ac08331174362 and reconciliation a572aa5e572657f6d1a0f213841794cbefacc044. Compare the two payoff JSONs in the parent directory. AAA Combos.pdf hash matches both. The integrated trace previously modeled an abstract rock and one opponent. Its assumptions do not automatically apply here. Fingerprint 0084be9e37620c35efa3b30b0f27a4eab28c2c5e FP-SYS-005 documented three-cycle resource tests. We reuse its distinction between renewable resources and a demonstrated kill, and the streamed identity comparison from build/crosscheck_mtgjson.py. No production evaluator invoked. Review of the other research branches was partial. Main vs GP branch comparison surfaced documents and data, no branch-specific Python or JS suite. No repository-wide regression claim.

From this directory copy the existing inputs before running the offline checks, using Python 3.12.16.

    cp ../deck-cohort*.json ../price-001-benchmark-manifest.json ../payoff-*.json .
    python replay.py
    python sensitivity.py

Tested in a clean copy with those inputs. All eight valuations, 24 scenario traces and 16 sampling cells reproduced. The replay rewrites the two output JSONs after loading their expected values. For a full refresh use a disposable directory, add the original audit JSON and PDF named in sources.json, and run the following commands. The original private inputs remain outside Git.

    python -m pip install ijson==3.6.0
    python acquire.py
    python extract.py
    python price.py
    python run.py
    python engines.py
    python bench.py
    python -m unittest checks

The four MTGJSON archives and Scryfall Oracle bulk were retrieved with curl -fsSL. acquire.py verified cached bytes. Rolling endpoints will change and fail hash verification. extract.py streamed the archives, price.py built offers, run.py passed assertions, engines.py passed 24 scenarios, bench.py ran 320,000 samples, checks passed 7 tests. Do not run with -O. The PDF and archived GP-001D-oracle-audit.json are required for their respective checks. No historical AllPrices download was justified for a single date.

## PRICE-001

sources.json pins source bytes and URLs. MTGJSON 5.3.0+20261214, acquired December 14 Pacific. offers.json stores [name, observation date, USD cents, set, collector number, MTGJSON UUID, Scryfall printing ID, TCGplayer product ID, Oracle ID]. Every row inherits paper / English / nonfoil / tcgplayer / retail / normal / USD. See https://mtgjson.com/data-models/price/price-list/ . This is the retail series. No separate market, low, median, listing or stock inference. Positive observations only. Exclude oversized, online-only, funny, gold and silver borders. English metadata is printing-level, with no guarantee of seller language or condition. No shipping, tax or quantity discount. AllPrintings and AllIdentifiers identifiers must agree per eligible UUID. Oracle IDs match Scryfall. No missing selected product IDs. No independent verification of vendor inventory.

price.quote(name,date,uuid) returns the minimum eligible observation or a specified UUID on that exact date. Absent or stale observations yield None. price.cost sums a deck at the frozen date or returns None. valuation.json lines prepend extended cents and quantity to the offer. v1/v2 correspond to v0.1/v0.2. Per-swap and overall deltas are cents. crosscheck.json compares Scryfall printing ID, USD string and matched retail cents. 196 comparable identities, 139 exact, 57 different, nine unpaired. Sol Ring $1.51 vs $1.53 illustrates timing or definition uncertainty. No averaging. Only December 14 supported. General ingestion of multi-date history remains open.

## Authenticity and constraints

400 slots, 189 distinct names and IDs, four exact multiset matches to the archive, all quantities match the manifest. No changes across seven archived fields including Oracle text. No old IDs to compare. cards.json covers 205 names across revisions and includes AtomicCards types and Scryfall rules fields. All eight decks passed 100, singleton, legendary creature, color identity and per-card Commander legality checks plus archived named bans. No claim that the archive alone exhausts special bans. Official [announcement](https://magic.wizards.com/en/news/announcements/commander-brackets-beta-update-december-14-2026) and [bans](https://magic.wizards.com/en/banned-restricted-list) retrieved. Game Changers agreed between Scryfall and the archived list for every deck. Originally C had Enlightened Tutor and Mox Amber, D had Bolas's Citadel. All four exports now double as zero-Game-Changer controls.

Bracket 4 High-Power expects roughly five setup turns, up to six Game Changers including at most three fast mana, combos and extra turns permitted, no mass land denial. Our two/one caps and no extra-turn package are stricter. Avoid using Scrap Mastery for land denial, especially in this mirror. Deck intent and timing still need table review. A.txt through D.txt put the commander first. Assign it in Moxfield after import.

## Decisions

* A replaces redundant mill with Chalice, trades expensive removal for Vessel and shifts mana toward an early colored rock. A cycled Prototype feeds Apprentice without Sharuum. Pathmaker can put Prototype directly onto the battlefield or fetch a larger piece to hand. A crewed Pathmaker returned by persist is a new uncrewed Vehicle with a minus counter. Re-crew and clear it before assuming another return.
* B trades Fair and Intent for more red access and the Foundry pair, cuts mill for direct damage and replaces two slow pieces with fixing. Engineer can put Sword in the graveyard, Welder exchanges artifacts, Daretti recycles larger pieces. Foundry pays one and sacrifices nontoken Sword to make a 1/1, regain Sword attached and gain one life. It needs funding. Ironworks can consume the token for two colorless, net one. Breya is white but a second persist needs counter removal and a fresh grant.
* C removes Su-Chi, Amber, Petal and Tutor. Kinsmith finds Retriever, Crypt, Chalice and Bauble preserve zero-cost historic casts. Lost acceleration and instant-speed access are real costs. Salvager of Ruin needs a permanent lost this turn. Auriok Salvagers charges 1W per return. Perilous Myr can convert recurrent deaths. Grinding Station can mill but empty libraries need a draw or another loss condition. The shared Retriever line below works without Teshar.
* D keeps Glissa for interaction. Seer and Cutthroat exchange excess bodies for selection and drain, Bats rewards both halves of token turnover. Deathmantle enables D2. Three small artifacts carry or move counters while remaining sacrifice material. Signet, Ornithopter and a Forest replace conditional acceleration. Citadel's top-card access and ten-permanent sacrifice compete with maintaining the board. It is unnecessary for D2. Capsule costs B to cast and 1B to activate each pass, needs a nonblack victim and must remain in the graveyard through Glissa's trigger.

See WITNESSES.md for sequences, sampling, limits and next work.
