import io, json
import streamlit as st
from matplotlib.backends.backend_pdf import PdfPages
from engine import generate, Infeasible, ROOMS
from viz import plot_floor, plot_3d, plt

st.set_page_config(page_title="SmartBuild AI", layout="wide")
st.title("SmartBuild AI")
st.caption("Residential and commercial floor plan concepts")
st.warning("Concept only. Verify with a licensed architect and structural engineer and local bye-laws before construction.")

with st.sidebar:
    if st.button("Clear inputs"):
        st.session_state.clear(); st.rerun()
    building = st.selectbox("Building type", ["residential", "commercial", "mixed"])
    unit = st.selectbox("Unit", ["feet", "metres"])
    f = 1 if unit == "feet" else 0.3048
    width = st.number_input("Plot width", 1.0, value=round(30.0 * f, 1))
    length = st.number_input("Plot length", 1.0, value=round(50.0 * f, 1))
    road = st.selectbox("Road facing", ["South", "North", "East", "West"])
    setbacks = {s: st.number_input(f"{s.title()} setback", 0.0, value=round(float(v) * f, 1))
                for s, v in [("front", 3), ("rear", 3), ("left", 0), ("right", 0)]}
    coverage = st.slider("Max ground coverage", 0.3, 1.0, 0.8)
    far = st.slider("Max FAR", 0.5, 6.0, 3.0)
    count = int(st.number_input("Number of floors", 1, 6, 1))

allowed = [
    t for t, v in ROOMS.items()
    if t != "staircase"
    and (
        (building == "residential" and v[3] in ["residential", "wet", "service", "open", "parking"])
        or
        (building == "commercial" and v[3] in ["commercial", "wet", "service", "open", "parking"])
        or
        (building == "mixed" and t != "staircase")
    )
]
floors = []
for i, tab in enumerate(st.tabs([f"Floor {i}" for i in range(count)])):
    with tab:
        cols, req = st.columns(4), {}
        for j, t in enumerate(allowed):
            q = cols[j % 4].number_input(t.replace("_", " ").title(), 0, 10, 0, key=f"{building}-{i}-{t}")
            if q: req[t] = int(q)
        floors.append(req)

cfg = dict(building=building, unit=unit, width=width, length=length, road=road, floors=floors,
           max_coverage=coverage, max_far=far, **setbacks)
if st.button("Generate floor plans", type="primary"):
    st.session_state.pop("result", None)
    try:
        with st.spinner("Optimizing layouts..."):
            st.session_state.result = (*generate(cfg), cfg)
    except Infeasible as e:
        st.error(str(e))

if "result" in st.session_state:
    c, layouts, secs, used_cfg = st.session_state.result
    if used_cfg != cfg:
        st.info("Inputs changed. Press Generate again to update the results.")
    st.subheader(f"{len(layouts)} valid layout(s) in {secs}s")
    st.table([{"Layout": i + 1, "Score": l["score"], "Utilization %": l["utilization_pct"], "Valid": l["valid"]}
              for i, l in enumerate(layouts)])
    i = st.radio("View layout", range(len(layouts)), format_func=lambda i: f"Layout {i + 1}", horizontal=True)
    best = layouts[i]
    plan, three, report = st.tabs(["2D plan", "3D view", "Area and evaluation"])
    pdf = io.BytesIO()
    with plan, PdfPages(pdf) as pages:
        for n in range(len(best["floors"])):
            fig = plot_floor(c, best, n)
            png = io.BytesIO(); fig.savefig(png, format="png", dpi=200)
            pages.savefig(fig); st.pyplot(fig); plt.close(fig)
            st.download_button(f"Download floor {n} PNG", png.getvalue(), f"floor_{n}.png")
    with plan:
        st.download_button("Download PDF", pdf.getvalue(), "smartbuild_plan.pdf")
        st.download_button("Download configuration", json.dumps(used_cfg, indent=2), "config.json")
        st.download_button("Download layout data", json.dumps(best, indent=2), "layout.json")
    with three:
        st.plotly_chart(plot_3d(c, best))
        st.caption("Simple room blocks only: no walls, doors, windows, roof or structure.")
    with report:
        st.json({"score_breakdown": best["breakdown"], "failed_constraints": best["failed"], "areas": best["report"]})
