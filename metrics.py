import numpy as np
import pandas as pd

strat = pd.read_csv("backtest_history.csv")
strat["Date"] = pd.to_datetime(strat["Date"], format="%Y%m%d")
bench = pd.read_csv("sp500_benchmark.csv")
bench["Date"] = pd.to_datetime(bench["Date"])

df = strat.merge(bench, on="Date", how="inner").set_index("Date").sort_index()

def stats(equity, rf_annual=0.02):
    r = equity.pct_change().dropna()
    years = (equity.index[-1] - equity.index[0]).days / 365.25
    cagr = (equity.iloc[-1] / equity.iloc[0]) ** (1 / years) - 1
    vol = r.std() * np.sqrt(252)
    sharpe = (r.mean() - rf_annual / 252) / r.std() * np.sqrt(252)
    max_dd = (equity / equity.cummax() - 1).min()
    return {"CAGR": cagr, "Vol": vol, "Sharpe": sharpe,
            "MaxDD": max_dd, "Calmar": cagr / abs(max_dd)}

out = pd.DataFrame({
    "Strategy": stats(df["Net_Worth"]),
    "S&P 500": stats(df["SP500_Net_Worth"]),
})
print(out.round(3))
