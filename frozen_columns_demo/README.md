# Frozen-columns AgGrid demo

Renders an AgGrid where columns cannot be moved or drag-and-dropped.
The `id` column is optionally pinned to the left (checkbox in the app).

## Setup (macOS, from the repo root)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r frozen_columns_demo/requirements.txt
streamlit run frozen_columns_demo/app.py
```

Open http://localhost:8501.

The app lives in its own folder so it imports the PyPI build of `st_aggrid`,
not the repo's source copy (that one needs a `yarn build` of the frontend first).

## What freezes the columns

| Setting | Where | Effect |
|---|---|---|
| `suppressMovable=True` | every column (`configure_default_column`) | header can't be dragged |
| `lockPosition=True` | every column | column can't change position |
| `lockPinned=True` | every column | user can't pin/unpin |
| `suppressMovableColumns=True` | grid options | turns off column moving grid-wide |
| `suppressDragLeaveHidesColumns=True` | grid options | dragging a header out doesn't hide it |
| `pinned="left"` | `id` column (optional) | keeps it fixed while scrolling sideways |
