function trial(choice, exiles) {
    if (!["Retriever", "Ornithopter"].includes(choice)) throw Error("illegal return");
    let mana = 1,
        z = {
            Retriever: "B0",
            Diver: "G0",
            Ornithopter: "B0",
            Faerie: "H0"
        },
        stack = [],
        trace = [];

    function rec(action) {
        trace.push({
            action,
            mana,
            z: {
                ...z
            },
            stack: [...stack]
        })
    }

    function move(n, d) {
        z[n] = d + (+z[n].slice(1) + 1)
    }
    rec("active main priority");
    move("Retriever", "G");
    mana += 2;
    stack.push("return Diver.G0");
    rec("sacrifice Retriever; lock Diver");
    stack.pop();
    move("Diver", "H");
    rec("all pass; return Diver");
    mana -= 3;
    move("Diver", "S");
    stack.push("Diver spell");
    rec("cast Diver");
    stack.pop();
    move("Diver", "B");
    rec("all pass; resolve Diver");
    move("Ornithopter", "G");
    mana += 2;
    rec("sacrifice Ornithopter");
    move("Diver", "G");
    mana += 2;
    const locked = z[choice];
    stack.push("return " + choice + "." + locked);
    rec("sacrifice Diver; lock target");
    if (exiles !== null) {
        if (exiles.length > 2 || new Set(exiles).size !== exiles.length || exiles.some(n => !z[n]?.startsWith("G") || n === "Faerie")) throw Error("illegal selection");
        stack.push("Macabre " + exiles.map(n => n + "." + z[n]).join(","));
        rec("active passes; opponent selects targets");
        move("Faerie", "G");
        rec("discard as cost; opponent passes");
        stack.pop();
        for (const n of exiles) move(n, "E");
        rec("all pass; exile simultaneously")
    }
    stack.pop();
    if (z[choice] === locked) move(choice, "H");
    rec("all pass; resolve or fail locked return");
    return {
        mana,
        z,
        trace
    }
}
const cases = [
    [
        [], "H2", "G1"
    ],
    [
        ["Retriever"], "E2", "G1"
    ],
    [
        ["Ornithopter"], "H2", "E2"
    ],
    [
        ["Retriever", "Ornithopter"], "E2", "E2"
    ],
    [null, "H2", "G1"]
];
for (const [e, r, o] of cases) {
    const a = trial('Retriever', e);
    if (a.mana !== 4 || a.z.Retriever !== r || a.z.Ornithopter !== o || a.z.Faerie !== (e === null ? 'H0' : 'G1')) throw Error('mismatch');
    console.log(JSON.stringify(a));
}
let rejected = 0;
for (const e of [
        ['Retriever', 'Retriever'],
        ['Retriever', 'Ornithopter', 'Diver']
    ]) {
    try {
        trial('Retriever', e)
    } catch (e) {
        rejected++
    }
}
if (rejected !== 2) throw Error('negative control');
for (const args of [
        ["Diver", []],
        ["Faerie", null],
        ["Retriever", ["Faerie"]]
    ]) {
    require("node:assert/strict").throws(() => trial(...args), /illegal/)
}
const check = trial("Ornithopter", ["Ornithopter", "Diver"]);
require("node:assert/strict").deepEqual(check.z, {
    Retriever: "G1",
    Diver: "E5",
    Ornithopter: "E2",
    Faerie: "G1"
});
