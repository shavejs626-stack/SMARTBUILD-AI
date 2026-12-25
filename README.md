# SmartBuild AI
Constraint-based concept floor planner for residential, commercial and mixed-use buildings.

**Problem:** early room planning on a plot is slow trial and error.
**Architecture:** app.py (Streamlit) -> engine.py (validate, OR-Tools CP-SAT, Shapely checks, score) -> viz.py (Matplotlib, Plotly).
**Run:** `pip install -r requirements.txt` then `streamlit run app.py`. **Test:** `pytest`.
**Evaluation:** hard checks (boundary, overlap, corridor access, required rooms, stair alignment) and a 0-100 score (space 30, zoning 25, shape 25, adjacency 20).
**Limitations:** rectangles only, one front-to-back corridor, no doors/windows/structure, light and ventilation not analysed, not legally verified, no ML model.
**Future:** doors/windows, custom-size UI, more layout patterns, ML ranking with a licensed dataset.
**Screenshots:** add here.  **Live demo:** <your-streamlit-url>
