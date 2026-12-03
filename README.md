# Food Tracker

A personal food and nutrient tracker. Log what you eat, see whether you got
enough vitamins and minerals, and get dinner suggestions based on what was
lacking. No AI: just nutrient data and calculations.

## Data

Nutrient data from the Swedish Food Agency (Livsmedelsverket),
licensed under CC BY 4.0.
https://dataportal.livsmedelsverket.se/livsmedel/swagger/index.html

## Setup

    pip install requests
    python import_livsmedel.py

## Status

- [x] Fetch food list from the API (with paging)
- [ ] Fetch nutrients per food
- [ ] Store in SQLite
- [ ] Logging interface
- [ ] Daily summary
- [ ] Dinner suggestions