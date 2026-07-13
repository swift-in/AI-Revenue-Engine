from graph.state import SalesState
import pandas as pd


def export_agent(state: SalesState):

    df = pd.DataFrame(state["leads"])

    df.to_csv(
        "leads.csv",
        index=False
    )

    print("CSV Exported Successfully")

    return state