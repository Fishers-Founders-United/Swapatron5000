# Power module: solar, battery, and lighting budget

> **Draft. Nothing here is decided.** Planning figures, not measurements —
> nobody has measured the prototype yet. Every assumption is a named
> constant in [power_budget.py](power_budget.py); swap a number and re-run
> it to get a new budget.

This answers open question 1 in [electronics/README.md](../README.md):
how much power the whole thing needs per day, and what panel and battery
that implies for Fishers, Indiana.

## Daily loads

| Load | Assumption | Wh/day |
|---|---|---|
| Controller (ESP32-class) | 0.40 W average; Wi-Fi on only for the upload window | 9.6 |
| Sensor node | 0.05 W average; one reading a minute | 1.2 |
| LED strip | 3 W, door-switched, 1 hour a night total | 3.0 |
| **Subtotal** | | **13.8** |
| Design load | +20% charge-controller / conversion losses | **16.6 Wh/day** |

## Solar

December is the design case (about 2.0 peak sun hours a day in Indiana;
June/July average about 5.5).

- Panel needed for December: 16.6 / (2.0 × 0.75 derate) ≈ **11 W**
- **Fit a 20 W panel** for margin. In summer the same panel makes about
  82 Wh/day, well over the load.

## Battery

Two cases size the pack, and the script prints both:

- **Sunless days:** 3 days of autonomy at the design load need about 50 Wh
  usable — at 80% max depth of discharge, 62 Wh stored ≈ 4.9 Ah at 12.8 V.
- **Cold snap:** in Fishers a cold snap usually comes with clear weather,
  so the panel keeps making power the pack cannot accept (LiFePO4 must not
  charge below 0 °C) while the load keeps drawing. Covering 5 days below
  0 °C needs about 83 Wh usable — 104 Wh stored ≈ 8.1 Ah. This case, not
  the cloudy spell, drives the pack size.

- Chemistry: **LiFePO4** (lithium iron phosphate) — tolerates a closed box
  in summer heat, long cycle life, no mains power involved.
- Temperature rating: discharge −20 °C to +60 °C. LiFePO4 must not be
  charged below 0 °C, so the charge controller needs a low-temperature
  charge cutoff (or a small heater) for Indiana winters.
- **Fit a 12.8 V 10 Ah LiFePO4 pack (about 128 Wh)** for margin, in an
  enclosure rated IP65 or better, per the electronics ground rules.

## Run it

```
python3 electronics/power/power_budget.py
```
