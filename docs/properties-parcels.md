# How L3R keys work

Counts are read from the files the MCP itself serves, **as of December 9, 2026**.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/properties-parcels-dark.gif">
    <img src="../assets/properties-parcels-light.gif" alt="An isometric city block with four lots, each with its own L3R key: a house, garden apartments of four buildings around a courtyard on one lot, a condominium tower with one key for the whole building, and an industrial site with warehouses, tanks and a crane lifting a container" width="600">
  </picture>
</p>

## The basics

- **Parcel** — Land the county maps and numbers for tax, with its parcel number (APN, PIN or BBL) and outline.
- **Property key** — L3R's ID for a property, `PROP-` plus 16 to 19 characters. Every answer points to it.
- **Building** — A structure on the ground, from FEMA's USA Structures, a city building number or a matched building outline.

## The rule

**Each parcel number gets one property key.** The key is built from the parcel number and the county's numbering. The same number always gives the same key. L3R never merges parcels into one key by guessing.

## How it plays out

- **One key** — A house on its own lot has one parcel number and one key.
- **Several buildings on one parcel** — A house with a garage and a barn, or a campus, all share the parcel's key. The card gives the building count and combined footprint. A building that crosses a parcel line belongs to the parcel holding its center.
- **Condos in New York City and San Francisco** — These cities give the building's land and every unit their own tax lots. The building gets one key that holds them all. A 40-unit building has one key over 41 lots. Each unit also has its own unit key.
- **Condos elsewhere** — A unit gets its own key where the county numbers it as its own parcel. Include the unit number with the address to land on it. Where the county numbers only the building, the units are counted on that one key.
- **Related lots** — Zoning lots, recorded assemblages and lots in the same project are shown beside the property, never merged in.

## Keys with no parcel yet

- **Address-and-building properties** — In counties where L3R holds no parcel map yet, each address point becomes a property. It sits in the building outline that holds it, or one close by, or stands alone when no building is near. Addresses and units in one building share one key. The card reads *"Property from address and building records; no county parcel boundary held yet."* It never shows a made-up parcel number, lot size or outline.
- **Points** — A latitude and longitude never makes a key of its own. It returns the property whose parcel holds the point. Failing that, it returns the nearest lot within 100 m, marked with its distance, or else the area's place and Census geography with no key.

## What the counts mean

| Count | Figure | What it counts |
|---|---|---|
| Properties | 128,227,351 | Property keys from county parcels. They come from 2,229 counties; seven of those show no count yet, and New York City and San Francisco are counted apart |
| Address-and-building properties | 4,849,263 | Keys from address points in 383 counties with no parcel map yet; 3,456,281 matched to a building |
| Buildings | 97,360,856 | FEMA USA Structures building records placed on 70,945,732 properties |
| City buildings | 1,279,100 | New York City and San Francisco buildings with their own building number |
| Condominium unit keys | 379,436 | Unit lots in New York City and San Francisco with their own key |

The 2,229 counties with parcel keys, New York City and San Francisco included, are home to about 92% of Americans, 311.7 million of 340.1 million people in the Census Bureau's Vintage 2024 county population estimates.

Properties and parcels are nearly the same number, because outside New York City and San Francisco each parcel number is one key. Buildings outnumber properties with a building because many parcels hold more than one. New York City and San Francisco lots are keyed in their own city tables and are not part of the 128 million.

## How keys stay stable

- **The same number keeps the same key** — Keys come from the parcel number, not from a file row or a date. Each new county release gives the same keys. Dashes, dots and spaces don't matter.
- **Splits and merges** — New parcel numbers get new keys. An old key is never reused for a different parcel.
- **Retired lots in New York City and San Francisco** — A retired lot number returns its current successor, marked as retired.
- **From address to parcel** — When a county gets a parcel map, an old address key still works and points to the parcel that holds it.
- **Renumbering** — If a county renumbers its parcels, the keys change with the numbers.
