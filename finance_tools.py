"""Finance helper functions written in notebook 6 (Working with functions).

This module is a plain Python file that sits in the same folder as the
notebooks. Import it from a notebook with:

    import finance_tools
    price = finance_tools.bond_valuation(50, 0.05, 10, 1000)

or

    from finance_tools import bond_valuation, black_scholes_call
"""

import math

from scipy.stats import norm


def bond_valuation(coupon, rate, years, face_value):
    """Price a bond that pays one coupon a year.

    Uses the annual-coupon bond pricing formula:
    price = coupon * (1 - (1 + rate) ** -years) / rate
            + face_value / (1 + rate) ** years

    Parameters
    ----------
    coupon : annual coupon payment in currency, e.g. 50
    rate : yield to maturity as a decimal, e.g. 0.05 for 5%
    years : whole years to maturity, e.g. 10
    face_value : amount repaid at maturity, e.g. 1000

    Returns
    -------
    The price of the bond today, in the same currency as the coupon.
    When rate is 0 nothing is discounted, so the price is simply the
    sum of the coupons plus the face value.
    """
    if rate == 0:
        return coupon * years + face_value
    coupon_part = coupon * (1 - (1 + rate) ** -years) / rate
    face_value_part = face_value / (1 + rate) ** years
    return coupon_part + face_value_part


def black_scholes_call(S, K, T, r, sigma):
    """Price a European call option with the Black-Scholes formula.

    Assumptions: European exercise (only at expiry), no dividends,
    constant annualised volatility and risk-free rate, and continuous
    compounding.

    Parameters
    ----------
    S : current share price (spot)
    K : strike price
    T : time to expiry in years
    r : continuously compounded risk-free rate as a decimal
    sigma : annualised volatility of the share's returns as a decimal

    Returns
    -------
    A tuple (price, delta): the call price and its delta, which is
    N(d1), the sensitivity of the price to a small change in S.
    """
    d1 = (math.log(S / K) + (r + sigma ** 2 / 2) * T) / (sigma * math.sqrt(T))
    d2 = d1 - sigma * math.sqrt(T)
    price = S * norm.cdf(d1) - K * math.exp(-r * T) * norm.cdf(d2)
    delta = norm.cdf(d1)
    return price, delta
