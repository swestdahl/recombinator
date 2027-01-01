function trial(exile, choice) {
    if (!["Retriever", "Ornithopter"].includes(choice)) throw Error("illegal return");
    const z = {
        Retriever: "G1",
        Ornithopter: "G1",
        Diver: "B3"
    };
    let mana = 2;
    const trace = [{
        action: "post-Ornithopter sacrifice; Diver ready",
        mana,
        z: {
            ...z
        }
    }];
    z.Diver = "G4";
    mana += 2;
    const locked = choice + "." + z[choice];
    trace.push({
        action: "Diver dies; lock " + locked,
        mana,
        z: {
            ...z
        }
    });
    if (exile !== null) {
        if (!["Retriever", "Ornithopter", "Diver"].includes(exile)) throw Error("illegal exile");
        z[exile] = exile === "Diver" ? "E5" : "E2";
        trace.push({
            action: "conditional selective exile resolves",
            mana,
            z: {
                ...z
            }
        })
    }
    if (locked === choice + "." + z[choice]) z[choice] = "H2";
    trace.push({
        action: "resolve locked target or fail",
        mana,
        z: {
            ...z
        }
    });
    return {
        mana,
        z,
        trace
    }
}
const cases = [
    ["Retriever", "Retriever", "E2", "G1"],
    ["Ornithopter", "Retriever", "H2", "E2"],
    ["Retriever", "Ornithopter", "E2", "H2"],
    ["Ornithopter", "Ornithopter", "G1", "E2"],
    [null, "Retriever", "H2", "G1"]
];
for (const [exile, choice, r, o] of cases) {
    const a = trial(exile, choice);
    if (a.mana !== 4 || a.z.Retriever !== r || a.z.Ornithopter !== o || a.z.Diver !== 'G4') throw Error('mismatch');
    console.log(JSON.stringify(a));
}
for (const args of [
        [null, "Diver"],
        ["missing", "Retriever"]
    ]) require("node:assert/strict").throws(() => trial(...args), /illegal/);
