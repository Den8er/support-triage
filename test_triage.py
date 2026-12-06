from triage import evaluate, read, route, train


def test_split_and_abstention():
    assert not {r["text"].casefold() for r in read("train")} & {r["text"].casefold() for r in read("test")}
    model = train()
    assert route(model, "?!")["route"] == "review"
    report = evaluate(model)
    assert report["total"] == len(report["examples"]) == 18
    assert set(model.classes_) == {"billing", "delivery", "access"}
