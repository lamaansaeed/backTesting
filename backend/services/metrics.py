import numpy as np


def calculate_cagr(initial_value, final_value, years):

    return ((final_value / initial_value) ** (1 / years) - 1) * 100


def calculate_max_drawdown(equity_curve):

    peak = equity_curve[0]
    max_dd = 0

    for value in equity_curve:

        if value > peak:
            peak = value

        dd = (value - peak) / peak

        if dd < max_dd:
            max_dd = dd

    return max_dd * 100