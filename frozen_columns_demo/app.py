"""Minimal streamlit-aggrid demo: columns are frozen (no move, no drag-and-drop).

Run:  streamlit run frozen_columns_demo/app.py
"""
import pandas as pd
import streamlit as st
from st_aggrid import AgGrid, GridOptionsBuilder

st.set_page_config(page_title="Frozen columns AgGrid", layout="wide")
st.title("AgGrid with frozen columns")

df = pd.DataFrame(
    {
        "id": range(1, 21),
        "name": [f"Item {i}" for i in range(1, 21)],
        "category": ["A", "B", "C", "D"] * 5,
        "price": [round(9.99 + i * 1.5, 2) for i in range(20)],
        "qty": [(i * 7) % 13 for i in range(20)],
        "notes": ["lorem ipsum dolor sit amet"] * 20,
    }
)

pin_first = st.checkbox("Pin the 'id' column to the left", value=True)

gb = GridOptionsBuilder.from_dataframe(df)

# Applies to every column:
gb.configure_default_column(
    suppressMovable=True,   # header can't be dragged to reorder
    lockPosition=True,      # column stays where it is (no moving left/right)
    lockPinned=True,        # user can't pin/unpin by dragging or via the menu
    resizable=True,
    sortable=True,
    filter=True,
)

# Grid-wide switches:
gb.configure_grid_options(
    suppressMovableColumns=True,        # belt and braces: disables all column moving
    suppressDragLeaveHidesColumns=True, # dragging a header out of the grid won't hide it
)

if pin_first:
    gb.configure_column("id", pinned="left")

AgGrid(
    df,
    gridOptions=gb.build(),
    height=500,
    key=f"grid_{pin_first}",
)
