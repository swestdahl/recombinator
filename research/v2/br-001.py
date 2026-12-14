"""December 2026 stock screen. Run from research/v2 with Python 3.11+."""
from collections import Counter
from pathlib import Path
import csv, gzip, hashlib, json

rules = json.loads(Path("br-001-rules.json").read_text())
cats = rules["categories"]
gc = set(sum(cats.values(), []))
fast = set(cats["Permanent Fast Mana"])
assert len(gc) == 59 and len(fast) == 12
stock = gzip.decompress(Path("pc-001-fp-evid-stock-v3.json.gz").read_bytes())
assert hashlib.sha256(stock).hexdigest() == "e6b2df9e6381c254b734a27a7c3e1aeb7d9a48f43ae82e8639614723807996b1"
decks = json.loads(stock)["decks"]
p = json.loads(Path("pc-001-phase1-consolidated-v1.json").read_text())
canonical = {x["id"]: x["name"] for x in p["canonical_decks"]}
assert canonical == {x["id"]: x["name"] for x in decks} and len(canonical) == len(decks) == 178

# Manually reviewed PC evidence. These annotations are specific to the pinned stock.
# Deliberate lines with two self-contained named pieces, including a finite win.
pairs = {
 2: ("Helm of the Host", "Combat Celebrant", "Fresh exert each combat. Needs a legal attack and surviving engine."),
 5: ("Secret Arcade", "Ondu Spiritdancer", "Unlock Arcade first. New Spiritdancers can keep copying themselves. Payoff separate."),
 67: ("Biovisionary", "Rite of Replication", "Kicked Rite makes five copies. Keep four through the end-step check. Finite alternate win."),
}
# These need a seed, another resource, or a judgement about the outcome.
review = {
 3: ("Hapatra, Vizier of Poisons","Blowfly Infestation","Seed counter and two small bodies. Auntie Ool can force draws and cap iterations."),
 4: ("Primal Vigor","Tooth and Claw","Two expendable bodies sustain sacrifices. Needs a converter for damage."),
 9: ("Satya, Aetherflux Genius","Lightning Runner","Six banked energy and safe attacks. New tapped attacking copy did not attack."),
 10: ("Aetherwind Basker","Lightning Runner","Six creatures including both attackers. The other four need not attack."),
 13: ("Expansion","Narset's Reversal","Needs another spell on the stack and a separate payoff. Review whether the seed counts."),
 14: ("Dack Fayden, Helping Hand","Venser, Fervent Forger","Requires revealing and donating Venser. Extra payoff needed for direct kill."),
 15: ("Storm-Kiln Artist","Haze of Rage","Three prior spells and buyback mana bootstrap the Treasure chain."),
 60: ("Boros Reckoner","Redemption Arc","Seed damage can repeat. One exit hit by itself does not compound damage."),
 115: ("Blood Tribute","Sanguine Bond","Kicker needs an untapped Vampire. Can kill one opponent rather than the table."),
 117: ("Enduring Scalelord","Spitting Image","Needs a counter placement to start mutual growth. Combat is separate."),
 141: ("Enduring Scalelord","Flameshadow Conjuring","Counter seed and temporary copy. Requires timely conversion."),
}
# Selected gameplay judgements. No simulation of turn clocks.
clash = {
 1:"Ballista, Gatta and Luzzu and Hardened Scales require three specific pieces. Farewell sets the list floor.",
 6:"Kodama, Gruul Turf and Rampaging Baloths can recur. Warstorm Surge converts entries.",
 7:"Hullbreaker and Sol Ring need a third spell. Unkicked Everflowing Chalice makes the cycle mana-positive.",
 8:"Hullbreaker and Ring need a third spell. Cloud of Faeries plus renewable lands changes the mana balance.",
 11:"Brewmaster, Goose, Talent and Manufactor enable token recycling. Requires multiple specific pieces.",
 49:"Zimone land and face-up recurrence needs multiple specific pieces. Stock damage conversion available.",
 52:"Ulalek and Glaring Fleshraker need additional spells and stack setup to regenerate Spawn.",
 74:"Fallen Ideal, Screams from Within and Ajani's Chosen form a three-piece line.",
 78:"Sliver grants, life, haste and a recastable body compete for resources. See the Phase II audit.",
 113:"Charger costs seven and Ventmaw supplies six. A third enabler is needed to close the deficit.",
}
notes = {
 12:"Sevinne copy recursion also requires a seed spell. Reassess after legality repair.",
 16:"Gitrog and Dakmor cleanup milling depletes the library. No automatic unbounded cycle.",
 17:"Vrondiss needs a survival effect. The two named pieces alone do not close the loop.",
 18:"Gilraen and Village Bell-Ringer lack the renewable creature mana in the reviewed list.",
 19:"Adric needs renewable creature mana to copy the Doctor trigger repeatedly.",
 51:"Omo adds land types. A typed land is not automatically a land with another name.",
 63:"Timestream Navigator warrants a repeated-turn check if deliberately recycled.",
 84:"One Enduring Scalelord. The reviewed interaction lacks the second copy.",
 99:"Notorious Throng gives a conditional turn. Repeated use would require separate review.",
 105:"Recheck PC-D307. Dualcaster Mage has flash, but copying an ordinary instant does not itself close the loop.",
 108:"Tectonic Hellion pressures land leaders. Review repeated attacks separately.",
 111:"Fury Storm recursion needs a seed, commander history and payoff assessment.",
 112:"Magus of the Balance can force broad land sacrifices given a large land disparity. Discuss B5.",
 137:"Ruination destroys nonbasic lands, a published example of mass land denial.",
 163:"Vorinclex can keep every opposing land tapped for mana from untapping next turn. Conservative land-denial call.",
 135:"From the Ashes offers replacement basics. Check the table's exposure.",
 158:"Magus of the Balance can force broad land sacrifices given a large land disparity. Discuss B5.",
 164:"Ral Zarek alone does not demonstrate a plan for multiple extra turns.",
 167:"Shorikai draws and makes Pilots. Drumbellower needs a creature at untap. Crew expires at end of turn.",
}
ends = [2,5,8,11,14,17,20,23,27,31,34,37,41,45,46,49,52,56,60,64,67,71,74,83]
batches = {b["batch"]:Path(b["path"]).name for b in p["batches"]}
def screen(counts):
    names=set(counts)
    hits=sorted(names & gc)
    quick=sorted(names & fast)
    lands=sorted(names & set(rules["land_screen"]))
    issues=sorted(names & set(rules["named_bans"]))
    issues += [f"{n} x{q}" for n,q in counts.items() if q>1 and n.removeprefix("Snow-Covered ") not in "Forest Mountain Island Swamp Plains Wastes".split()]
    base=5 if lands or len(hits)>6 or len(quick)>3 else 4 if quick or len(hits)>3 else 3 if hits else 2
    return hits,quick,lands,issues,base


rows = []
for deck in sorted(decks,key=lambda x:x["id"]):
    i = int(deck["id"].split(".")[1])
    if i <= 83:
        source = batches[next(k for k,end in enumerate(ends,1) if i<=end)]
    else:
        source = next(batches[k] for k in range(26,48) if f'PC-001.{i:03}' in Path(batches[k]).read_text())
    if 75 <= i <= 82:
        source = next(Path(".").glob("pc-001-phase2-"+deck["name"].lower().replace(" ","-")+"-audit*.md")).name
    assert Path(source).is_file()
    counts = Counter()
    for e in deck["entries"]:
        counts[e["name"].replace("’","'").split(" //")[0]] += e["quantity"]
    assert counts.total()==100
    hits,quick,lands,issues,base = screen(counts)
    if i == 168:
        league = counts.copy()
        remove, add = "Mossfire Valley", "Nissa, Voice of Zendikar"
        assert league[remove] == 2 and not league[add]
        league[remove] -= 1
        league[add] += 1
        assert league.total() == 100 and league[remove] == league[add] == 1
        lgc, lfast, llands, problems, bracket = screen(league)
        assert not (lgc or lfast or llands or problems) and bracket == 2
        with open("br-001-league-overrides.csv","w",newline="",encoding="utf8") as stream:
            writer = csv.writer(stream,lineterminator="\n")
            writer.writerow(["id","deck","remove_one","add_one","total","list_screen","basis"])
            writer.writerow([deck["id"],deck["name"],remove,add,league.total(),f"B{bracket}",
                             "League restoration. Card identity inferred from missing Nissa story."])
    names=set(counts)
    call="Hold" if issues else "B"+str(max(base,4 if i in pairs else 3 if i in clash or i in review else 2))
    reason=notes.get(i,clash.get(i,""))
    flag="List only"
    if i in pairs or i in review:
        a,b,reason=(pairs if i in pairs else review)[i]
        assert {a,b}<=names,(i,a,b)
        reason=f"{a} + {b}. {reason}"
        flag="Intent assumed" if i in pairs else "Discuss B4"
    elif i in (112,158): flag="Discuss B5"
    elif lands: flag="Land denial"
    elif i in clash: flag="Engine judgement"
    elif reason: flag="Review note"
    if issues: flag="Legality"
    if not reason:
        reason = ("Repair the list and rerun." if issues else "Game Changer minimum only." if hits else "No screened escalation. Gameplay pace unmeasured.")
    rows.append(dict(id=deck["id"],deck=deck["name"],starting_table=call,review=flag,
                     list_screen="Hold" if issues else "B"+str(base),game_changers=" | ".join(hits),
                     permanent_fast_mana=" | ".join(quick),land_denial=" | ".join(lands),
                     legality_issue=" | ".join(issues),assessment=reason,pc_source=source,
                     stock_evidence=deck["stock_evidence_status"]))
with open("br-001-stock.csv","w",newline="",encoding="utf8") as stream:
    out=csv.DictWriter(stream,fieldnames=rows[0],lineterminator="\n")
    out.writeheader()
    out.writerows(rows)
for key in ("list_screen","starting_table","review"):
    print(key, Counter(r[key] for r in rows))
assert len(rows)==178 and sum(bool(r["game_changers"]) for r in rows)==18
assert not any(r["permanent_fast_mana"] for r in rows)
assert sum(r["review"]=="Discuss B4" for r in rows)==11
assert sum(r["review"]=="Legality" for r in rows)==3
print("If all discussed pairs are planned B4 lines:",
      Counter("B4" if r["review"]=="Discuss B4" else r["starting_table"] for r in rows))
