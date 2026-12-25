import pytest
from smartbuild.engine import generate, Infeasible

HOME = {"living": 1, "kitchen": 1, "bedroom": 2, "bathroom": 1}
def cfg(**kw):
    return {"width": 30, "length": 50, "floors": [HOME], **kw}

@pytest.mark.parametrize("w,l", [(20, 40), (25, 40), (30, 50), (40, 60)])
def test_plot_sizes(w, l):
    c, layouts, _ = generate(cfg(width=w, length=l))
    assert layouts and all(x["valid"] for x in layouts)

def test_multi_floor_mixed():
    _, layouts, _ = generate(cfg(building="mixed", floors=[{"shop": 2, "washroom": 1}, HOME]))
    assert layouts[0]["valid"]

def test_commercial_metres():
    assert generate(cfg(building="commercial", unit="metres", width=12, length=18, front=1, rear=1,
                        floors=[{"reception": 1, "office": 2, "conference": 1, "washroom": 1}]))[1]

@pytest.mark.parametrize("bad", [
    cfg(width=15, length=20, floors=[{"bedroom": 8}]), cfg(width=-30), cfg(front=30, rear=30),
    cfg(floors=[]), cfg(floors=[{"shop": 1}]), cfg(floors=[{"bedroom": -1}])])
def test_rejected(bad):
    with pytest.raises(Infeasible):
        generate(bad)
