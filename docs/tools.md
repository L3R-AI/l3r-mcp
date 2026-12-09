# Tools reference

All tools are read-only and idempotent, and each takes one input per call: one address, one
identifier, one area, one facility, or one capped list of public reference data. Every property tool also takes a point (`lat` and `lon`): a point inside a parcel reads that parcel, and a point with no parcel reads the location itself. Each result has two parts: a short Markdown card as the text content block, ready to
show as is, and the full answer as JSON in `structuredContent`. No tool calls a model.

| Tool | Title | Annotations |
|---|---|---|
| [`lookup_property`](#lookup_property) | Look up a US property | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: true` |
| [`census_for_area`](#census_for_area) | Census figures for an area | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`zoning_for_property`](#zoning_for_property) | Zoning for a US property | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`hazards_for_property`](#hazards_for_property) | Hazards for a US property | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`nearby_for_property`](#nearby_for_property) | Infrastructure, utilities and energy around a US property | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`districts_for_property`](#districts_for_property) | Political and school districts for a US property or point | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`energy_service_for_property`](#energy_service_for_property) | Grid, electric utility, supplier and gas for a US property | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`site_screen_for_property`](#site_screen_for_property) | Site screen for a US property (flood, wetlands, protected areas, contamination, terrain, sewer) | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`data_center_projects`](#data_center_projects) | Data center projects from official records (permits, zoning, dockets, air permits) | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`energy_plant_history`](#energy_plant_history) | Power plant generation history (EIA-923) | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`electricity_state_profile`](#electricity_state_profile) | State electricity prices, sales and emissions (EIA) | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`grid_demand_mix`](#grid_demand_mix) | Hourly electricity demand and fuel mix by balancing authority (EIA-930) | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`grid_interchange`](#grid_interchange) | Electricity interchange between balancing authorities (EIA-930) | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`coal_shipments`](#coal_shipments) | Coal shipments from mines to power plants (EIA) | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`lookup_facility`](#lookup_facility) | Look up a US facility (plant, data center, warehouse or DC, airport, port, water system and more) | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`coverage_for_county`](#coverage_for_county) | What L3R covers: a county, a state or the US | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`list_reference_data`](#list_reference_data) | Ranked lists and counts from public reference data | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`show_property_map`](#show_property_map) | Show a property's map | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`city_hall_for_place`](#city_hall_for_place) | What's happening at city hall | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`projects_for_property`](#projects_for_property) | Planning and entitlement cases at a property | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`municipal_for_property`](#municipal_for_property) | The city or county that governs a property | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`affordable_for_place`](#affordable_for_place) | Affordable housing for a city | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`property_profile`](#property_profile) | Profile of a US property | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: true` |
| [`zoning_table_for_city`](#zoning_table_for_city) | Zoning rules table for a city | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`show_property_photo`](#show_property_photo) | Show a property's photo | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: true` |
| [`mineral_production`](#mineral_production) | Mineral production on federal and tribal lands (ONRR) | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`ordinances_for_place`](#ordinances_for_place) | Recent ordinances, local laws and agency rules for a city | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`municipal_code_for_place`](#municipal_code_for_place) | Municipal code text for a place | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`developments_for_place`](#developments_for_place) | New developments in a city | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`land_use_changes_for_place`](#land_use_changes_for_place) | Rezonings and landmark designations in a city | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`energy_benchmarking_for_property`](#energy_benchmarking_for_property) | Energy benchmarking and NYC Local Law 97 for a property | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`energy_benchmarking_for_place`](#energy_benchmarking_for_place) | Energy benchmarking and NYC Local Law 97 across a city | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`housing_programs_for_place`](#housing_programs_for_place) | Housing incentive and exemption programs for a city, and how the law changed them | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`history_for_property`](#history_for_property) | What was on a US lot over time | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`contamination_for_county`](#contamination_for_county) | Contamination and enforcement history for a US county | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`public_lands_for_place`](#public_lands_for_place) | Public lands watch for a US place | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`school_lookup`](#school_lookup) | A US school or college by name | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`schools_for_property`](#schools_for_property) | Schools for a US property or point | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`elections_for_place`](#elections_for_place) | Election results for a place | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`disruptions`](#disruptions) | Disruptions in a state or region | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`company_footprint`](#company_footprint) | Company footprint | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`industry`](#industry) | Industry by NAICS or place | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`infrastructure_operators`](#infrastructure_operators) | Who runs the infrastructure | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`market_signals`](#market_signals) | Market signals by topic | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`debt_clock`](#debt_clock) | Debt clock: dated official figures | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`world_for_country`](#world_for_country) | Strategic sites by country | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`supply_chain`](#supply_chain) | Supply chain: ports, rail, air, river, Great Lakes, border | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`place_pulse`](#place_pulse) | Place pulse for a city or county | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |
| [`livability_for_place`](#livability_for_place) | Livability: parks, health, environment, housing and spending for a US place | `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` |

Each tool's description and input table match the live server's `tools/list` as of December 8, 2026. Every example below is real output from the live server at `https://mcp.l3r.io/mcp`, captured on November 8, 2026. The examples for `districts_for_property`, `energy_service_for_property` and `site_screen_for_property` were captured on November 11, 2026, as were those for `data_center_projects`, `energy_plant_history`, `electricity_state_profile`, `grid_demand_mix`, `grid_interchange` and `coal_shipments`. The examples for `coverage_for_county` and `list_reference_data` were captured on November 12, 2026. The cards for `lookup_property`, `zoning_for_property`, `property_profile` and `zoning_table_for_city` were captured on November 17, 2026. The examples for `mineral_production`, `ordinances_for_place`, `municipal_code_for_place`, `developments_for_place`, `land_use_changes_for_place` and both `energy_benchmarking` tools were captured on November 25, 2026. The `elections_for_place` example and the shipyard example for `site_screen_for_property` were captured on November 30, 2026. The sections for `disruptions`, `company_footprint`, `industry`, `infrastructure_operators`, `market_signals`, `debt_clock`, `supply_chain`, `place_pulse` and `livability_for_place`, added on December 4, 2026, give each tool's description and input. The `world_for_country` example and the Texas master-planned community example for `developments_for_place` were captured on December 8, 2026; where an example ends in `...`, the rest of the card is left out. Each
passed the server's own answer gates: a key allowlist at every depth, a guard against owner, holder and contact fields,
and a size cap. Nothing was edited by hand.

**Contents**

- [`lookup_property`](#lookup_property)
- [`census_for_area`](#census_for_area)
- [`zoning_for_property`](#zoning_for_property)
- [`hazards_for_property`](#hazards_for_property)
- [`nearby_for_property`](#nearby_for_property)
- [`districts_for_property`](#districts_for_property)
- [`energy_service_for_property`](#energy_service_for_property)
- [`site_screen_for_property`](#site_screen_for_property)
- [`data_center_projects`](#data_center_projects)
- [`energy_plant_history`](#energy_plant_history)
- [`electricity_state_profile`](#electricity_state_profile)
- [`grid_demand_mix`](#grid_demand_mix)
- [`grid_interchange`](#grid_interchange)
- [`coal_shipments`](#coal_shipments)
- [`lookup_facility`](#lookup_facility)
- [`coverage_for_county`](#coverage_for_county)
- [`list_reference_data`](#list_reference_data)
- [`show_property_map`](#show_property_map)
- [`city_hall_for_place`](#city_hall_for_place)
- [`projects_for_property`](#projects_for_property)
- [`municipal_for_property`](#municipal_for_property)
- [`affordable_for_place`](#affordable_for_place)
- [`property_profile`](#property_profile)
- [`zoning_table_for_city`](#zoning_table_for_city)
- [`show_property_photo`](#show_property_photo)
- [`mineral_production`](#mineral_production)
- [`ordinances_for_place`](#ordinances_for_place)
- [`municipal_code_for_place`](#municipal_code_for_place)
- [`developments_for_place`](#developments_for_place)
- [`land_use_changes_for_place`](#land_use_changes_for_place)
- [`energy_benchmarking_for_property`](#energy_benchmarking_for_property)
- [`energy_benchmarking_for_place`](#energy_benchmarking_for_place)
- [`housing_programs_for_place`](#housing_programs_for_place)
- [`history_for_property`](#history_for_property)
- [`contamination_for_county`](#contamination_for_county)
- [`public_lands_for_place`](#public_lands_for_place)
- [`school_lookup`](#school_lookup)
- [`schools_for_property`](#schools_for_property)
- [`elections_for_place`](#elections_for_place)
- [`disruptions`](#disruptions)
- [`company_footprint`](#company_footprint)
- [`industry`](#industry)
- [`infrastructure_operators`](#infrastructure_operators)
- [`market_signals`](#market_signals)
- [`debt_clock`](#debt_clock)
- [`world_for_country`](#world_for_country)
- [`supply_chain`](#supply_chain)
- [`place_pulse`](#place_pulse)
- [`livability_for_place`](#livability_for_place)
- [Errors and refusals](#errors-and-refusals)

---

## `lookup_property`

Use this when someone asks about a US street address, home, building, parcel or property. For a photo, call show_property_photo. Find a US property by address or parcel identifier: L3R's key (PROP- plus 16 to 19 hex characters), a summary line, property type, building facts (footprint_sqft is the roof footprint, not living area; units is one figure, others in other_counts: answer with units; parcel area is the mapped outline, not deed acreage), each sourced and shown only where held and licensed; building name and designations; parcels, buildings, location and Census geography.

Accepts an address, a tall building's name with its city, a county APN (with state and county), an SF block/lot, an NYC BBL or BIN, a PROP-/PARCEL-/BLDG- key, a subdivision with its state, or lat and lon (the parcel holding the point, else the nearest lot within 100 m as NEAREST, never an exact match). One per call. Status MATCHED, AMBIGUOUS (add county or unit), NEAREST, LOCATION_ONLY, OUTSIDE_COVERAGE, UNMATCHED or NO_PLACE. A missing fact is left out, never estimated. No owners, values, sale prices, outlines or bulk. Does not return assessed values, tax bills, tax payments or value estimates.

With detail 'full', a lot's card gives its taxing units' published rates where held (Texas with an illustrative $500,000 homestead example), never this home's value, bill or payments. A home's card gives the Census figures as one line; census 'full' shows the table. A matched card may carry 'Street View (month)' and 'Satellite' links. Give the Street View and Satellite as links; never embed them as images. Only photos of this exact address; a map you draw uses the card's point. A Texas lot may also carry an inline aerial (Texas GIO StratMap) with a blue dot on the building. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `census` | string | no | `summary` (one line) or `full` (the table). |
| `city` | string | no |  |
| `county` | string | no | County (for a parcel number). |
| `detail` | string, one of `short`, `full` | no | `full` adds investor facts (Opportunity Zone, LIHTC, rents, tax rates, transit) and schools. |
| `lat` | number, -90 to 90 | no | Latitude, WGS84 (with lon, instead of query). |
| `lon` | number, -180 to 180 | no | Longitude, WGS84. |
| `query` | string | no | One address or parcel identifier (or lat and lon instead). |
| `state` | string | no | Two-letter state (for a parcel number). |
| `zip` | string | no |  |

Accepted forms of `query`, exactly one per call:

- A street address, with city and state or a ZIP code.
- A county parcel number (APN or PIN) as the county prints it. Give `state` and `county`.
- A San Francisco block and lot (`3725018`, `3725/018`).
- A New York City BBL (`1008350041`, `1-00835-0041`, `Manhattan block 835 lot 41`) or BIN.
- An L3R `PROP-`, `PARCEL-` or `BLDG-` key.
- Or, instead of `query`, one point (`lat` and `lon`) in the 50 states, DC or Puerto Rico. The answer is the property whose parcel holds the point. Otherwise it is the nearest held lot within 100 m (status `NEAREST`, with its distance, never an exact match). Otherwise it is the place and its Census geography.

### Statuses

| Status | Meaning |
|---|---|
| `MATCHED` | One property found. |
| `AMBIGUOUS` | Up to 3 candidates. Add the county or unit. |
| `NEAREST` | A point only. No parcel holds it. The nearest held lot within 100 m is returned, with its distance. |
| `LOCATION_ONLY` | The place and its Census geography, but no parcel is held. |
| `OUTSIDE_COVERAGE` | A point outside the US and Puerto Rico. |
| `UNMATCHED` | Nothing found. `reason` and `what_would_resolve` say why and what to try. |
| `NO_PLACE` | The query did not resolve to a US place. |

### Response fields

| Field | Contents |
|---|---|
| `property_key` | The stable `PROP-…` key. Use it with the other tools. |
| `summary` | One plain line, for example "Single-family home, ~3,289 sq ft living area, built 2001". |
| `property_type` | Class (for example `single_family`, `multifamily`, `commercial`, `vacant_land`) with the source's own code and description. |
| `building_facts` | Building count, roof footprint, height, occupancy, year built, floors, units, living area, bedrooms, bathrooms and rooms, each with its source and license. Only where the fact is held and its terms allow it. |
| `building_name` | A landmark record's name for the building, where one names it. |
| `parcels`, `buildings`, `related` | Parcel numbers and `PARCEL-` keys, `BLDG-` keys and NYC BINs, and related groups. Capped at 50, 50 and 10 members per group, with true `counts` and `truncated: true`. |
| `location`, `geography`, `census` | The point where the source allows it, the state, county, place and tract, and ACS 2020–2024 figures for the tract, place and county. A top-coded figure carries `top_coded` and a display string such as `250,000+`. |
| `more` | Which of zoning, hazards and nearby hold something for this property. |
| `missing` | What is not held, for example `PROPERTY_TYPE_NOT_HELD`. A missing fact is left out, never estimated. |
| `attribution` | Credits to show with the result. |

Roof footprint is ground area from aerial mapping. It is not living area or square footage. An NYC condominium unit is
described by its building's billing lot. No owners, values, sale prices, outlines or bulk lists are returned.

### Examples

**An office building, by address**

Building facts and permits for a downtown Austin office tower.

Call:

```json
{"name": "lookup_property", "arguments": {"query": "401 Congress Ave, Austin, TX"}}
```

Card:

```markdown
### Frost Bank Tower
401 Congress Ave, Austin, TX

**Building**
| Fact | Value |
|---|---|
| Type | Office building (commercial real property) |
| Property ID | 192833 |
| Lot area | ~1.3 acres (measured from the county's parcel outline, not the deed acreage) |
| Building area | ~546,000 sq ft |
| Floors | 33 |
| Buildings | 1 |
| Roof footprint | ~92,100 sq ft (from aerial mapping, not living area) |
| Built | 2002 |

**Activity**
**Building permits: 729 on record as of Oct 23, 2026, newest 3**
- 2026-060803 EP: Electrical Permit, remodel, issued May 18, 2026, active.
- 2026-060802 PP: Plumbing Permit, remodel, issued May 18, 2026, final.
- 2026-060802 MP: Mechanical Permit, remodel, issued May 18, 2026, final.
_726 more permits (Athena has the full history)_

From Athena by L3R (PROP-BB7EE15E11E023427CB). Sources: Texas GIO, USA Structures (CC BY 4.0), Travis CAD, City of Austin Development Services, City of Austin, City of Austin open data.

Full permit history, zoning or rights for this property? Ask Athena, L3R's property expert → https://3drights.com

Map: https://mcp.l3r.io/map/PROP-BB7EE15E11E023427CB.791fb21eeb9b.png
```

**A San Francisco home**

Facts from the Assessor's roll, including bedrooms and bathrooms.

Call:

```json
{"name": "lookup_property", "arguments": {"query": "710 Steiner St, San Francisco, CA"}}
```

Card:

```markdown
### 710 Steiner St, San Francisco, CA
**Single-family home, ~3,683 sq ft, 4 bedrooms, 4 bathrooms (11 rooms), built 1898**

- Parcel: SF block/lot 0803017
- Type: Single-family home (D: Dwelling)
- Buildings: 3 floors
- Units: 1
- Building area: ~3,683 sq ft
- Rooms: 4 bedrooms, 4 bathrooms (11 rooms)
- Year built: 1898

| 2020–2024 ACS | Tract 163 | San Francisco | San Francisco County |
|---|---:|---:|---:|
| Median household income | $135,658 | $140,970 | $140,970 |
| Median home value | $1,161,800 | $1,394,500 | $1,394,500 |
| Median gross rent | $2,267 | $2,476 | $2,476 |
| Owner-occupied homes | 17% | 38% | 38% |

_Also held: hazard ratings (hazards_for_property); infrastructure, utilities and energy nearby (nearby_for_property)._

From Athena by L3R (PROP-41C64FDB3980343D). Sources: San Francisco Assessor-Recorder and DataSF, SF Assessor-Recorder (DataSF), Census ACS 2020–24.

_This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau._

Zoning, rights or permits for this property? Ask Athena, L3R's assistant → https://3drights.com
```

**A New York City lot, by BBL**

The building is named by a landmark record.

Call:

```json
{"name": "lookup_property", "arguments": {"query": "1-00835-0041"}}
```

Card:

```markdown
### Empire State Building
338 5 Avenue, New York, NY 10001
**Office building, 1 building, 102 floors, ~2,812,739 sq ft, built 1931**

- Parcel: NYC BBL 1008350041
- Type: Office building (land use 05, building class O4: Commercial and office buildings)
- Buildings: 1 building, 102 floors
- Units: 513
- Building area: ~2,812,739 sq ft
- Year built: 1931

| 2020–2024 ACS | Tract 76 | New York | New York County |
|---|---:|---:|---:|
| Median household income | $193,644 | $80,483 | $103,931 |
| Median home value | – | $777,600 | $1,090,500 |
| Median gross rent | $3,304 | $1,821 | $2,197 |
| Owner-occupied homes | 30% | 33% | 25% |

_Also held: this city's zoning rules by district (zoning_for_property); hazard ratings (hazards_for_property); infrastructure, utilities and energy nearby (nearby_for_property)._

From Athena by L3R (PROP-D168D2CBF662B6AB). Sources: NYC DOF/DCP (NYC Open Data), NYC PLUTO, NYC LPC, Census ACS 2020–24.

_This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau._

Zoning, rights or permits for this property? Ask Athena, L3R's assistant → https://3drights.com
```

## `census_for_area`

Use this when someone asks about the people and housing of a US neighborhood, city or county: population, income, home values, rents or how many own or rent. Census basics for the area of a US address, a county by name ('Loving County, TX'), a PROP- key or a GEOID (county, place or tract): population, housing units, owner and renter units, median household income, home value and gross rent, each with its 90% margin of error (2020-2024 ACS 5-year), by tract, place and county; top codes carry a display string such as '250,000+'. Plus the county's and metro's top industries (County Business Patterns). Give exactly one of address, property_key or geoid.

Status READ, NOT_HELD or NO_PLACE; a missing figure is null, never estimated. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `address` | string | no | A US street address with city and state, or a county by name with its state, e.g. `Loving County, TX`. |
| `geoid` | string | no | A Census GEOID: 5-digit county, 7-digit place, 11-digit tract. |
| `property_key` | string | no | A PROP- key from lookup_property. |

Give exactly one of `address`, `property_key` or `geoid`.

### Statuses

| Status | Meaning |
|---|---|
| `READ` | Figures returned in `areas`. |
| `NOT_HELD` | No figures held for this area. |
| `NO_PLACE` | The address or key did not resolve to a place. |

### Response fields

- `areas[]`: one entry per level (`tract`, `place`, `county`) with `geoid`, `name` and each figure as `{est, moe}`.
- A missing figure is `null`, never estimated. A Census top or bottom code (for example 250001) carries `top_coded` or
  `bottom_coded` and a display string such as `250,000+`.
- `geography`, `attribution` and `census_notice`. Show the Census notice with the figures.

### Examples

**Figures for an address's area**

Tract, place and county.

Call:

```json
{"name": "census_for_area", "arguments": {"address": "675 Ponce De Leon Ave NE, Atlanta, GA 30308"}}
```

Card:

```markdown
### Census figures: Tract 13.02 / Atlanta / Fulton County

| 2020–2024 ACS | Tract 13.02 | Atlanta | Fulton County |
|---|---:|---:|---:|
| Median household income | $106,661 | $85,652 | $95,292 |
| Median home value | $396,400 | $439,600 | $458,800 |
| Median gross rent | $1,858 | $1,711 | $1,732 |
| Owner-occupied homes | 57% | 46% | 54% |

Population: Tract 13.02 1,916, Atlanta 505,268, Fulton County 1,076,561.

From Athena by L3R (PROP-742CC7940929A11EE71). Sources: Census ACS 2020–24.

_This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau._

Zoning, rights or permits for this property? Ask Athena, L3R's assistant → https://3drights.com
```

<details><summary>Full JSON</summary>

```json
{
  "status": "READ",
  "query_kind": "ADDRESS",
  "areas": [
    {
      "level": "tract",
      "geoid": "13121001302",
      "name": "Census Tract 13.02; Fulton County; Georgia",
      "acs": "2020-2024 ACS 5-year",
      "population": {
        "est": 1916.0,
        "moe": 261.0
      },
      "housing_units": {
        "est": 1155.0,
        "moe": 116.0
      },
      "occupied_units": {
        "est": 1093.0,
        "moe": 146.0
      },
      "owner_occupied": {
        "est": 623.0,
        "moe": 197.0
      },
      "renter_occupied": {
        "est": 470.0,
        "moe": 191.0
      },
      "owner_share": 0.569991,
      "median_household_income": {
        "est": 106661.0,
        "moe": 31946.0
      },
      "median_home_value": {
        "est": 396400.0,
        "moe": 117044.0
      },
      "median_gross_rent": {
        "est": 1858.0,
        "moe": 528.0
      }
    },
    {
      "level": "place",
      "geoid": "1304000",
      "name": "Atlanta city, Georgia",
      "acs": "2020-2024 ACS 5-year",
      "population": {
        "est": 505268.0,
        "moe": 79.0
      },
      "housing_units": {
        "est": 265899.0,
        "moe": 2133.0
      },
      "occupied_units": {
        "est": 236468.0,
        "moe": 2330.0
      },
      "owner_occupied": {
        "est": 109792.0,
        "moe": 2262.0
      },
      "renter_occupied": {
        "est": 126676.0,
        "moe": 2540.0
      },
      "owner_share": 0.4643,
      "median_household_income": {
        "est": 85652.0,
        "moe": 1846.0
      },
      "median_home_value": {
        "est": 439600.0,
        "moe": 10668.0
      },
      "median_gross_rent": {
        "est": 1711.0,
        "moe": 22.0
      }
    },
    {
      "level": "county",
      "geoid": "13121",
      "name": "Fulton County, Georgia",
      "acs": "2020-2024 ACS 5-year",
      "population": {
        "est": 1076561.0,
        "moe": null
      },
      "housing_units": {
        "est": 507119.0,
        "moe": 197.0
      },
      "occupied_units": {
        "est": 462481.0,
        "moe": 1915.0
      },
      "owner_occupied": {
        "est": 251193.0,
        "moe": 3472.0
      },
      "renter_occupied": {
        "est": 211288.0,
        "moe": 3701.0
      },
      "owner_share": 0.543142,
      "median_household_income": {
        "est": 95292.0,
        "moe": 1748.0
      },
      "median_home_value": {
        "est": 458800.0,
        "moe": 6100.0
      },
      "median_gross_rent": {
        "est": 1732.0,
        "moe": 16.0
      }
    }
  ],
  "geography": {
    "county_fips": "13121",
    "tract_geoid": "13121001302",
    "place_geoid": "1304000",
    "state": "GA",
    "county": "Fulton County, Georgia",
    "place": "Atlanta city, Georgia"
  },
  "attribution": [
    "From Athena by L3R (l3r.io)",
    "U.S. Census Bureau, 2020-2024 ACS 5-year estimates. This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau."
  ],
  "athena_url": "https://3drights.com",
  "property_key": "PROP-742CC7940929A11EE71",
  "terms_url": "https://l3r.io/mcp/terms",
  "docs_url": "https://l3r.io/mcp",
  "census_notice": "This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau."
}
```

</details>

## `zoning_for_property`

Use this when someone asks about the zoning of a US address, what can be built there, height or density limits, or setbacks. Base zoning for one US property: its district from the official zoning map where its terms allow display, credited with an as-of date; where rules are quoted (New York City, Los Angeles, San Francisco, Chicago and 185 more places, 57 of them residential districts only), FAR, height, setbacks, lot size and density with code section, quote and link; in St. Louis, a link to the code instead. A county with no zoning says so with its legal basis.

Give property_key or query, or district and city ('RS-3', 'Tulsa, OK') for that district's rules alone; full code text: municipal_code_for_place. Status SHOWN, NO_ZONING, NOT_SHOWN, NOT_HELD, DISTRICT_RULES, AMBIGUOUS or UNMATCHED. Overlays held at the lot are named only (one not named may still apply); zoning cases show their latest vote. Variances and recorded restrictions are not applied; ADU and duplex permission are not answered. Not a zoning determination. Or give a point (lat and lon): the parcel holding it, else the nearest lot within 100 m (said as the nearest, with its distance: never an exact match), else the point's place.

Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `city` | string | no | City (with district: the city whose code to read, e.g. `Tulsa, OK`; with query: the address's city). |
| `county` | string | no | County (for a parcel number). |
| `district` | string | no | A zoning district code, with city, when no property is given (e.g. RS-3). |
| `lat` | number, -90 to 90 | no | Latitude, WGS84 (with lon, instead of query). |
| `lon` | number, -180 to 180 | no | Longitude, WGS84. |
| `property_key` | string | no | A PROP- key from lookup_property. |
| `query` | string | no | Or one address or parcel identifier. |
| `state` | string | no | Two-letter state (for a parcel number). |
| `zip` | string | no |  |

Give `property_key`, `query`, or `lat` with `lon`, or `district` with `city`. Not both a property and a district.

### Statuses

| Status | Meaning |
|---|---|
| `SHOWN` | District or districts returned, with rules where the city's code is compiled. |
| `NO_ZONING` | The county has no zoning. `no_zoning` carries the answer and its legal basis. |
| `NOT_SHOWN` | A map for the property is held, but its publisher's terms do not allow showing it here. |
| `NOT_HELD` | No zoning held for this place or district. |
| `DISTRICT_RULES` | Rules for the `district` and `city` asked for, from the code alone. |
| `AMBIGUOUS` | More than one property fits. Add detail. |
| `UNMATCHED` | Nothing found. |

### Response fields

- `zoning.districts[]`: `code`, `name`, `share` of the lot, `primary`, and a `source_ref`.
- `zoning.district_rules`: the code's name and link, and `rules[]`, each with `field`, `value`, `unit`, `condition`,
  `section`, a short `quote` and `as_of`.
- `zoning.no_zoning`: `answer`, `basis` and `exceptions`.
- `zoning.not_applied`: what the answer leaves out.
- `sources[]` with each publisher and as-of date, `disclaimer` and `attribution`.

### Limits

Not a zoning determination. This is base zoning only. Overlays, special districts, variances, pending changes and
recorded restrictions are not applied, and ADU and duplex permission are not answered. Confirm with the city or county
before relying on it.

### Examples

**A district from the official map**

The map's publisher is credited, with an as-of date.

Call:

```json
{"name": "zoning_for_property", "arguments": {"query": "401 Congress Ave, Austin, TX"}}
```

Card:

```markdown
### 401 Congress Ave, Austin, TX

**Zoning: CBD-CURE-DDB400 (98% of the lot), map as of Oct 31, 2026**
| Rule | Value |
|---|---|
| Height and bulk | 350 ft |
| FAR | Base 8; more on eligible sites with the downtown density bonus, see § 25-2-586 |
| Min lot | Area none required; width none required |
| Lot coverage | Max impervious cover 100%; building 100% |
| Setbacks | none required |
_Code: § 25-2-492(D)_
_CURE and DDB400 named, not applied; they can change these rules._

_Overlays: Congress Avenue overlay (70% of the lot), Convention Center overlay (30% of the lot), Capitol View Corridor (South Congress at East Live Oak) (10% of the lot) overlay district, CURE (Central urban redevelopment) and DDB400 (Downtown density bonus 400) combining districts (City Code § 25-2-32), Congress Avenue (National Register) (70% of the lot) historic district (named only, rules not applied)._

**Density bonus programs**
In a density bonus district (eligible): DDB400 (Downtown density bonus 400) (zoning CBD-CURE-DDB400). The district allows a bonus; no use of it is on record here.

**Council votes on zoning cases here:** none held. The City of Austin council voting record runs from Jan 6, 2023; a zoning case is placed on the parcel holding its own point, so a case filed under a neighboring address shows there.

From Athena by L3R (PROP-BB7EE15E11E023427CB). Sources: City of Austin zoning map, Austin City Code, Title 25, City of Austin council voting record.

_Not a zoning determination: overlays are named, not applied, and others may apply. Confirm with the city or county._
```

**One district's rules, from the code alone**

Call:

```json
{"name": "zoning_for_property", "arguments": {"district": "RS-3", "city": "Tulsa, OK"}}
```

Card:

```markdown
### Zoning district RS-3, Tulsa, OK

**District rules (RS-3, Tulsa Zoning Code (Title 42))**
- Max height: 35 ft (§ 5.030-A)
- Front setback (Arterial or fwy service rd.): 35 ft (§ 5.030-A)
- Front setback (Other streets): 25 ft (§ 5.030-A)
- Side setback: 5 ft (§ 5.030-A)
- Rear setback: 20 ft (§ 5.030-A)
- Lot area per unit (Detached house): 6,900 sq ft per unit (§ 5.030-A)
- Lot area per unit (Patio house): 6,900 sq ft per unit (§ 5.030-A)
- Lot area per unit (Townhouse): 4,500 sq ft per unit (§ 5.030-A)
- Min lot area (Detached house): 6,900 sq ft (§ 5.030-A)
- Min lot area (Patio house): 6,900 sq ft (§ 5.030-A)
- Min lot area (Townhouse): 4,500 sq ft (§ 5.030-A)
- Min lot width (Detached house): 60 ft (§ 5.030-A)
- Min lot width (Patio house): 60 ft (§ 5.030-A)
- Min lot width (Townhouse): 30 ft (§ 5.030-A)
Code: https://www.municode.com/library/ok/tulsa/codes/code_of_ordinances

_Not a zoning determination. Base zoning only: overlays, special districts, variances, pending changes and recorded restrictions are not applied. Confirm with the city or county before relying on it._

From Athena by L3R. Sources: Tulsa Zoning Code (Title 42).

Overlays, permits or what you could build here? Ask Athena, L3R's assistant → https://3drights.com
```

**A county with no zoning**

Unincorporated Texas. The answer gives its legal basis.

Call:

```json
{"name": "zoning_for_property", "arguments": {"query": "24300 Hamilton Pool Rd, Dripping Springs, TX 78620"}}
```

Card:

```markdown
### 24300 Hamilton Pool Rd, Dripping Springs, TX 78620
**Zoning (base district)**
- No county zoning; city rules may apply nearby.
- Basis: Texas counties have no general zoning power: county zoning exists only under narrow statutory exceptions (e.g. lake, airport and military-base areas, Tex. Loc. Gov't Code ch. 231). City zoning applies inside city limits, and a city's extraterritorial jurisdiction regulates subdivision only (LGC 212.003).
- Exceptions: Narrow statutory special-purpose county zoning areas (LGC ch. 231); the answer does not apply inside them. Houston has no zoning ordinance but is a city (its own letter: https://houstontx.gov/planning/DevelopRegs/docs_pdfs/2026/No-Zoning-Letter-and-Boundary-Map-061726.pdf) and is not covered by this source.

_Not a zoning determination. Base zoning only: overlays, special districts, variances, pending changes and recorded restrictions are not applied. Confirm with the city or county before relying on it._

From Athena by L3R (PROP-7E0251FF4880BBBD7D0). Sources: L3R no-zoning answer.

Overlays, permits or what you could build here? Ask Athena, L3R's assistant → https://3drights.com
```

## `hazards_for_property`

Use this when someone asks about natural hazard risk at a US address (flood, wildfire, earthquake, hurricane, heat) or nearby Superfund and brownfield sites. Hazard screening for one US property: FEMA National Risk Index ratings for its tract with FEMA's required statement; Superfund, brownfield, spill and EPA enforcement records within 1 mile and ATSDR assessments; the FEMA flood zone and FIRM panel where FEMA's flood map is loaded (coverage_for_county says where; else not loaded or not mapped is said: never 'outside a flood zone'). Status READ, PARTIAL, NOT_HELD, AMBIGUOUS or UNMATCHED.

A tract rating is not a parcel assessment, and not being in a mapped flood zone never means no flood risk. Area environment and health context: livability_for_place. Or give a point (lat and lon): the parcel holding it, else the nearest lot within 100 m (said as the nearest, with its distance: never an exact match), else the point's place. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `city` | string | no |  |
| `county` | string | no | County (for a parcel number). |
| `lat` | number, -90 to 90 | no | Latitude, WGS84 (with lon, instead of query). |
| `lon` | number, -180 to 180 | no | Longitude, WGS84. |
| `property_key` | string | no | A PROP- key from lookup_property. |
| `query` | string | no | Or one address or parcel identifier. |
| `state` | string | no | Two-letter state (for a parcel number). |
| `zip` | string | no |  |

Give `property_key`, `query`, or `lat` with `lon`.

### Statuses

| Status | Meaning |
|---|---|
| `READ` | Ratings and EPA sites returned. |
| `PARTIAL` | Part of the screening is held, for example ratings without a point for the EPA search. |
| `NOT_HELD` | Neither is held for this property. |
| `AMBIGUOUS` | More than one property fits. Add detail. |
| `UNMATCHED` | Nothing found. |

### Response fields

- `hazards.risk_index`: `tract_geoid`, `overall`, `expected_annual_loss`, `ratings` by hazard, `basis` and FEMA's `statement`.
- `hazards.cleanups`: `within_miles`, counts of `superfund_npl` and `brownfields`, and `sites[]` with `program`, `status`, `distance_mi` and an EPA `url`.
- `hazards.flood`: why no flood zone is given.
- `not_held[]`, `disclaimer`, `sources[]` and `attribution`.

### Limits

A rating describes the Census tract, not the parcel. The FEMA flood zone is not given yet, and not being shown in a
mapped flood zone never means no flood risk. An EPA site nearby is not a finding about the property, and absence from
EPA's lists is not a clean bill. Screening information only, not a hazard, flood or environmental determination.

### Examples

**Tract ratings and nearby EPA sites**

Ratings for the tract. No Superfund or brownfield sites are within a mile.

Call:

```json
{"name": "hazards_for_property", "arguments": {"query": "1200 Getty Center Dr, Los Angeles, CA 90049"}}
```

Card:

```markdown
### 1200 Getty Center Dr, Los Angeles, CA 90049
**Hazards (screening)**
- Overall risk (FEMA National Risk Index, tract 06037262302): Relatively High
- Wildfire: Relatively Moderate · Earthquake: Relatively High · Inland flooding: Relatively High · Tornado: Very Low · Heat wave: Very Low
- _FEMA tract rating, planning only: a rating for the Census tract, not an assessment of this parcel_
- Flood zone: not given. FEMA's flood map (NFHL) is not loaded yet, so no flood zone is given here. Not being shown in a mapped flood zone never means no flood risk.
- EPA sites within 1 mile: 0 Superfund (NPL); 0 brownfields
- _EPA sites within 1 mile of the property's public point (straight-line distance); a nearby site is not a finding about this property, and absence from EPA's lists is not a clean bill_

_Screening information only, not a hazard, flood or environmental determination. Tract ratings describe the Census tract, not this parcel._

_This product uses the Federal Emergency Management Agency's National Risk Index dataset API or downloadable datasets but is not endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the data have been retrieved from the Agency's website(s)._

From Athena by L3R (PROP-E667A394F6BE301459D). Sources: FEMA National Risk Index, EPA FRS.

Zoning, rights or permits for this property? Ask Athena, L3R's assistant → https://3drights.com
```

<details><summary>Full JSON</summary>

```json
{
  "query_kind": "ADDRESS",
  "property_key": "PROP-E667A394F6BE301459D",
  "geography": {
    "state": "CA",
    "county_fips": "06037",
    "county": "Los Angeles County, California",
    "place_geoid": "0644000",
    "place": "Los Angeles city, California"
  },
  "location": {
    "lat": 34.082794,
    "lon": -118.475323,
    "precision": "PARCEL_POINT",
    "source": "County of Los Angeles",
    "licence": "Open data, shown with attribution"
  },
  "parcels": [
    {
      "parcel_id": "4429037025",
      "parcel_key": "PARCEL-E667A394F6BE301459D",
      "namespace": "apn:06037",
      "county_fips": "06037",
      "role": "PRIMARY",
      "source": "County of Los Angeles",
      "licence": "Open data, shown with attribution",
      "as_of": "2026-10-13"
    }
  ],
  "counts": {
    "parcels": 1,
    "buildings": 0,
    "units": 0
  },
  "status": "READ",
  "hazards": {
    "risk_index": {
      "tract_geoid": "06037262302",
      "overall": "Relatively High",
      "expected_annual_loss": "Relatively High",
      "ratings": {
        "avalanche": "Not Applicable",
        "coastal_flooding": "No Rating",
        "cold_wave": "No Rating",
        "drought": "Very Low",
        "earthquake": "Relatively High",
        "hail": "Very Low",
        "heat_wave": "Very Low",
        "hurricane": "No Rating",
        "ice_storm": "Not Applicable",
        "inland_flooding": "Relatively High",
        "landslide": "Relatively Low",
        "lightning": "Very Low",
        "strong_wind": "Very Low",
        "tornado": "Very Low",
        "tsunami": "Not Applicable",
        "volcanic_activity": "Not Applicable",
        "wildfire": "Relatively Moderate",
        "winter_weather": "Very Low"
      },
      "basis": "FEMA tract rating, planning only: a rating for the Census tract, not an assessment of this parcel",
      "nri_version": "December 2025",
      "source_ref": "fema_nri",
      "statement": "This product uses the Federal Emergency Management Agency's National Risk Index dataset API or downloadable datasets but is not endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the data have been retrieved from the Agency's website(s)."
    },
    "flood": {
      "basis": "FEMA's flood map (NFHL) is not loaded yet, so no flood zone is given here. Not being shown in a mapped flood zone never means no flood risk."
    },
    "cleanups": {
      "within_miles": 1.0,
      "superfund_npl": 0,
      "superfund_npl_current": 0,
      "brownfields": 0,
      "sites": [],
      "basis": "EPA sites within 1 mile of the property's public point (straight-line distance); a nearby site is not a finding about this property, and absence from EPA's lists is not a clean bill",
      "source_ref": "epa_cleanups",
      "point_precision": "PARCEL_POINT"
    }
  },
  "sources": [
    {
      "ref": "fema_nri",
      "name": "FEMA National Risk Index, census tracts (version 1.20.0, December 2025)",
      "url": "https://hazards.fema.gov/nri/",
      "licence": "FEMA National Risk Index terms (planning use, cited)",
      "as_of": "2026-10-18"
    },
    {
      "ref": "epa_cleanups",
      "name": "U.S. EPA Facility Registry Service: Superfund NPL (SEMS) and brownfields (ACRES) sites",
      "url": "https://www.epa.gov/frs",
      "licence": "Public domain (17 U.S.C. 105); credit EPA",
      "as_of": null
    }
  ],
  "not_held": [
    {
      "what": "FEMA flood zone",
      "why": "FEMA's NFHL flood map is not loaded yet"
    }
  ],
  "disclaimer": "Screening information only, not a hazard, flood or environmental determination. Tract ratings describe the Census tract, not this parcel.",
  "attribution": [
    "From Athena by L3R (l3r.io); property key PROP-E667A394F6BE301459D",
    "FEMA National Risk Index, census tracts (version 1.20.0, December 2025). This product uses the Federal Emergency Management Agency's National Risk Index dataset API or downloadable datasets but is not endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the data have been retrieved from the Agency's website(s).",
    "U.S. EPA Facility Registry Service: Superfund NPL (SEMS) and brownfields (ACRES) sites (Public domain (17 U.S.C. 105); credit EPA)"
  ],
  "athena_url": "https://3drights.com",
  "terms_url": "https://l3r.io/mcp/terms",
  "docs_url": "https://l3r.io/mcp"
}
```

</details>

## `nearby_for_property`

Use this when someone asks what is near a US address: utilities, highways, rail, airports, transmission lines, schools, hospitals, parks or other infrastructure. What is around a US property, kept short: the nearest item per category with its straight-line distance and source (limit 1 to 3). Give property_key or query. Default topics: utilities, transport, energy (plants, pipelines, transmission, queues), renewables, data_centers, community (school, hospital), broadband, ev and military.

Only when asked: towers, mines (BLM claims counted, never a claim name or claimant), space, dams, industry, federal, wind_solar, subsurface, energy_sites ('nuclear plants near X', hydro, terminals, refineries), fuel, rail, maritime, bridges, freight, aviation (airspace and drone rules at the point: never flight permission), roads and culture (IMLS museums, last updated 2018, and libraries). E.g. 'power plants near X' -> topics=['energy']; 'any dams near X' -> topics=['dams']; 'can I fly a drone at X' -> topics=['aviation']. Straight-line distances only, never a survey or locate. A category with nothing shown is listed in not_held; it never means the thing does not exist.

Official public records only; no owners, values or sales. Or give a point (lat and lon): the parcel holding it, else the nearest lot within 100 m (said as the nearest, with its distance: never an exact match), else the point's place. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `city` | string | no |  |
| `county` | string | no | County (for a parcel number). |
| `lat` | number, -90 to 90 | no | Latitude, WGS84 (with lon, instead of query). |
| `limit` | integer, 1 to 3 | no | Items per category, 1 to 3 (default 1). |
| `lon` | number, -180 to 180 | no | Longitude, WGS84. |
| `property_key` | string | no | A PROP- key from lookup_property. |
| `query` | string | no | Or one address or parcel identifier. |
| `state` | string | no | Two-letter state (for a parcel number). |
| `topics` | array of strings, at most 26 | no | Only these categories (default: utilities, transport, energy, renewables, data_centers, community, broadband, ev, military; the other topics only when asked). |
| `zip` | string | no |  |

Give `property_key`, `query`, or `lat` with `lon`.

### Topics

| Topic | What it returns |
|---|---|
| `utilities` | EPA water service area at the point, nearest community water system and wastewater plant. |
| `transport` | Nearest interstate, US or state highway, rail line, public-use airport and port. |
| `energy` | Nearest EIA-860 power plant: fuel and MW. |
| `renewables` | Nearest solar, wind or storage project, operating or proposed, within 10 miles. |
| `data_centers` | Registry rows that a government record places: name, status and MW. |
| `community` | Nearest public school (NCES) and hospital (CMS). |
| `broadband` | Top fixed providers at the point with max advertised speeds, from the FCC National Broadband Map. Satellite is not listed. |
| `ev` | Nearest open public EV charging station (AFDC): network, DC fast and Level 2 ports. |
| `towers` | FCC-registered antenna structures: type and height. Only when asked. |
| `mines` | Active MSHA mines and quarries: commodity. Only when asked. |

### Response fields

- `status` is `READ` when the property has a point. Otherwise the lookup's own status (`AMBIGUOUS`, `UNMATCHED` and so on) comes back with its `reason`.
- `nearby`: one object per topic group, each item with `name`, `distance_mi`, the kind-specific fields, `source` and `licence`.
- `not_held[]`: categories with nothing held. A category left off the card never means the thing does not exist.
- `topics`, `limit`, `attribution` and `location`.

### Limits

`limit` is 1 to 3 items per category, and a value outside that range is refused. Substations, transmission lines and
interconnection queues are not shown yet. Data comes from federal open data (EIA, EPA, FAA, BTS NTAD, Census TIGER,
NCES, CMS, FCC, MSHA) and official public records. Company names such as a plant's operating utility do show. Owners,
values and sales do not.

### Examples

**The default card**

Call:

```json
{"name": "nearby_for_property", "arguments": {"query": "401 Congress Ave, Austin, TX"}}
```

Card:

```markdown
### Around 401 Congress Ave, Austin, TX
- **Utilities:** inside a community water system's water service area [EPA]; wastewater plant Goforth Wwtp 4.3 mi [EPA ECHO]
- **Transport:** I-35 0.48 mi [TIGER]; E 1st St 0.23 mi [TIGER]; rail Central Subdivision (AWRR) 0.23 mi [NTAD]; airport Austin-Bergstrom International (AUS) 6.6 mi [FAA]; port Victoria, TX 112.6 mi [NTAD]
- **Energy:** Hal C Weaver Power Plant (natural gas, 152 MW, operated by University of Texas at Austin) 1.5 mi [EIA-860]; renewable Austin (hydroelectric, 18 MW, operated by Lower Colorado River Authority) 3.1 mi [EIA-860]
- **Schools and hospitals:** school Sanchez El (Elementary, grades PK-06) 0.74 mi [NCES]; hospital Dell Seton Med Center At The University Of Tx (Acute Care Hospitals) about 0.8 mi [CMS]
- **EV charging within 10 mi:** ChargePoint Network, 2 Level 2 430 ft [AFDC]

From Athena by L3R (PROP-BB7EE15E11E023427CB). Sources: EPA water service areas, EPA ECHO, Census TIGER/Line, BTS NTAD rail, FAA/BTS NTAD airports, USACE/BTS NTAD ports, U.S. Energy Information Administration, Form EIA-860 2025, NCES schools, CMS hospitals, U.S. DOE Alternative Fuels Data Center, NLR data; no endorsement implied. Straight-line distances.

Power, water, access or rights here? Ask Athena, L3R's assistant → https://3drights.com
```

**Three topics, two items each**

`topics` narrows the answer and `limit` raises the count.

Call:

```json
{"name": "nearby_for_property", "arguments": {"query": "30 W Pershing Rd, Kansas City, MO 64108", "topics": ["energy", "transport", "ev"], "limit": 2}}
```

Card:

```markdown
### Around 30 W Pershing Rd, Kansas City, MO 64108
- **Transport:** I-35 0.42 mi [TIGER]; US Hwy 71 0.76 mi [TIGER]; rail Main Tracks Subdivision (KCTL) 0.18 mi [NTAD]; airport Kansas City Downtown/Wheeler Field (MKC) 2.7 mi [FAA]; airport Kansas City/Lee'S Summit Regional (LXT) 14.3 mi [FAA]; port Heartland Port Authority, MO 142.3 mi [NTAD]; port Mid-America Port, IA, IL and MO 187.2 mi [NTAD]
- **Energy:** Grand Ave Plant (natural gas, 5.0 MW, operated by Vicinity Energy Kansas City) 1.9 mi [EIA-860]; Northeast (MO) (petroleum, 540 MW, operated by Evergy Metro) 3.0 mi [EIA-860]
- **EV charging within 10 mi:** ChargePoint Network, 2 Level 2 0.11 mi [AFDC]; ChargePoint Network, 2 Level 2 0.11 mi [AFDC]

From Athena by L3R. Sources: Census TIGER/Line, BTS NTAD rail, FAA/BTS NTAD airports, USACE/BTS NTAD ports, U.S. Energy Information Administration, Form EIA-860 2025, U.S. DOE Alternative Fuels Data Center, NLR data; no endorsement implied. Straight-line distances.

Power, water, access or rights here? Ask Athena, L3R's assistant → https://3drights.com
```

<details><summary>Full JSON</summary>

```json
{
  "status": "READ",
  "query_kind": "ADDRESS",
  "what_would_resolve": [
    "the parcel number with its county"
  ],
  "reason": "NOT_IN_OPEN_INDEX",
  "geography": {
    "state": "MO",
    "county": "Jackson County, Missouri",
    "place": "Kansas City city, Missouri",
    "county_fips": "29095"
  },
  "attribution": [
    "From Athena by L3R (l3r.io)",
    "U.S. Census Bureau TIGER/Line 2026 primary and secondary roads (U.S. Government work, not copyrighted)",
    "North American Rail Network via BTS NTAD (U.S. Government work)",
    "FAA airports via BTS NTAD (U.S. Government work)",
    "USACE principal ports via BTS NTAD (U.S. Government work)",
    "U.S. Energy Information Administration, Form EIA-860 2025 (public domain)",
    "U.S. DOE Alternative Fuels Data Center, NLR data; no endorsement implied (AFDC data terms)"
  ],
  "location": {
    "lat": 39.083959,
    "lon": -94.584678,
    "precision": "ADDRESS_RANGE"
  },
  "status_detail": "LOCATION_ONLY",
  "nearby": {
    "transport": {
      "interstate": [
        {
          "name": "I-35",
          "distance_mi": 0.42,
          "kind": "interstate",
          "route": "I-35",
          "source": "U.S. Census Bureau TIGER/Line 2026 primary and secondary roads",
          "licence": "U.S. Government work, not copyrighted"
        }
      ],
      "major_road": [
        {
          "name": "US Hwy 71",
          "distance_mi": 0.76,
          "kind": "primary",
          "route": "US Hwy 71",
          "source": "U.S. Census Bureau TIGER/Line 2026 primary and secondary roads",
          "licence": "U.S. Government work, not copyrighted"
        }
      ],
      "rail_line": [
        {
          "name": "Main Tracks Subdivision",
          "distance_mi": 0.18,
          "kind": "rail",
          "railroad": "KCTL",
          "source": "North American Rail Network via BTS NTAD",
          "licence": "U.S. Government work"
        }
      ],
      "airport": [
        {
          "name": "Kansas City Downtown/Wheeler Field",
          "distance_mi": 2.7,
          "kind": "commercial service",
          "ident": "MKC",
          "source": "FAA airports via BTS NTAD",
          "licence": "U.S. Government work"
        },
        {
          "name": "Kansas City/Lee'S Summit Regional",
          "distance_mi": 14.3,
          "kind": "public use",
          "ident": "LXT",
          "source": "FAA airports via BTS NTAD",
          "licence": "U.S. Government work"
        }
      ],
      "port": [
        {
          "name": "Heartland Port Authority, MO",
          "distance_mi": 142.3,
          "kind": "principal port",
          "source": "USACE principal ports via BTS NTAD",
          "licence": "U.S. Government work"
        },
        {
          "name": "Mid-America Port, IA, IL and MO",
          "distance_mi": 187.2,
          "kind": "principal port",
          "source": "USACE principal ports via BTS NTAD",
          "licence": "U.S. Government work"
        }
      ]
    },
    "energy": {
      "power_plants": [
        {
          "name": "Grand Ave Plant",
          "distance_mi": 1.9,
          "fuel": "natural gas",
          "mw": 5.0,
          "status": "operating",
          "ident": "EIA 58205",
          "operator": "Vicinity Energy Kansas City",
          "source": "U.S. Energy Information Administration, Form EIA-860 2025",
          "licence": "public domain"
        },
        {
          "name": "Northeast (MO)",
          "distance_mi": 3.0,
          "fuel": "petroleum",
          "mw": 540.0,
          "status": "operating",
          "ident": "EIA 2081",
          "operator": "Evergy Metro",
          "source": "U.S. Energy Information Administration, Form EIA-860 2025",
          "licence": "public domain"
        }
      ]
    },
    "ev": {
      "stations": [
        {
          "distance_mi": 0.11,
          "kind": "Level 2",
          "ident": "AFDC 80525",
          "source": "U.S. DOE Alternative Fuels Data Center, NLR data; no endorsement implied",
          "licence": "AFDC data terms",
          "network": "ChargePoint Network",
          "ports": "2 Level 2"
        },
        {
          "distance_mi": 0.11,
          "kind": "Level 2",
          "ident": "AFDC 172022",
          "source": "U.S. DOE Alternative Fuels Data Center, NLR data; no endorsement implied",
          "licence": "AFDC data terms",
          "network": "ChargePoint Network",
          "ports": "2 Level 2"
        }
      ]
    }
  },
  "not_held": [
    {
      "category": "substation",
      "note": "Not shown: no open national substation layer."
    },
    {
      "category": "transmission_line",
      "note": "Not shown: no national transmission-line layer is available for public display."
    },
    {
      "category": "interconnection_queue",
      "note": "Not shown: the RTO queue lists name a county, not a point, and no national compilation is available for public display."
    }
  ],
  "topics": [
    "transport",
    "energy",
    "ev"
  ],
  "limit": 2,
  "build": "p1-20261106",
  "version": "v3",
  "terms_url": "https://l3r.io/mcp/terms",
  "docs_url": "https://l3r.io/mcp"
}
```

</details>

## `districts_for_property`

Use this when someone asks which congressional, state legislative or school district a US address is in. The districts a US property or point sits in, from Census TIGER/Line: its U.S. House district (119th Congress, and the 120th's from January 3, 2027 where the map changed), state legislative and school districts, county, place and tract, with who holds each seat (name, party, term start, website; public-domain congress-legislators and Open States data, weekly). No precincts or polling places. A point near a line is flagged; a split tract lists every district. Census boundaries are for statistics, not a legal determination: the state or local election office decides.

Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `city` | string | no |  |
| `county` | string | no | County (for a parcel number). |
| `lat` | number, -90 to 90 | no | Latitude, WGS84 (with lon, instead of query). |
| `lon` | number, -180 to 180 | no | Longitude, WGS84. |
| `property_key` | string | no | A PROP- key from lookup_property. |
| `query` | string | no | Or one address or parcel identifier. |
| `state` | string | no | Two-letter state (for a parcel number). |
| `zip` | string | no |  |

Give `property_key`, `query`, or `lat` with `lon`. Not a property and a point together.

### Statuses

| Status | Meaning |
|---|---|
| `READ` | Districts returned. |
| `NO_POINT` | The property has no public point and no Census tract to read. |
| `NOT_HELD` | The district maps are not available right now. |
| `OUTSIDE_COVERAGE` | A point outside the 50 states, DC and Puerto Rico. |
| `AMBIGUOUS` | More than one property fits. Add detail. |
| `UNMATCHED` | Nothing found. |

### Response fields

- `districts.us_house`: `congress`, `district`, `name`, `at_large`, `voting`, `until`, and `same_next`. `same_next` says whether the district stays the same from January 3, 2027. When it changes, `us_house_next` gives the new one, with its start date in `from`.
- `districts.state_senate` and `districts.state_house`: `district`, `geoid` and `name`, as the Census prints them.
- `districts.school[]`: `kind` (`unified`, `elementary` or `secondary`), `geoid`, `name` and `grades`.
- `basis` says how the districts were found: the property's point, the parcel's point, or the Census tract. A tract split between districts lists every district it spans, with shares.
- A point close to a district line is flagged.
- `geography`, `not_held[]`, `confirm_url`, `disclaimer` and `attribution`.

### Limits

District names and numbers only. No representatives' names, precincts or polling places. Census boundaries are drawn for statistics. They are not a legal determination: the state or local election office places each address. The answer links to vote.gov for election offices.

### Examples

**A property, by address**

U.S. House, state legislature and school district for a San Francisco address. The lookup matched the address to 1019 Stockton St.

Call:

```json
{"name": "districts_for_property", "arguments": {"query": "1021 Stockton St, San Francisco, CA"}}
```

Card:

```markdown
### Districts at 1019 Stockton St, San Francisco, CA
- **U.S. House (119th Congress):** California's 11th district; the same district from January 3, 2027
- **State senate:** State Senate District 11
- **State house:** Assembly District 17
- **School district (unified):** San Francisco Unified School District, grades K-12
- **County and place:** San Francisco County, in San Francisco, CA

_Read at the property's point. Census boundaries drawn for statistics, not a legal determination: the state or local election office places each address. Election offices by state: https://vote.gov/_

From Athena by L3R (PROP-440992A6740C3CD4). Sources: Census TIGER/Line.
```

<details><summary>Full JSON</summary>

```json
{
  "status": "READ",
  "query_kind": "ADDRESS",
  "property_key": "PROP-440992A6740C3CD4",
  "match": {
    "confidence": 0.95,
    "method": "ADDRESS"
  },
  "athena_url": "https://3drights.com",
  "attribution": [
    "From Athena by L3R (l3r.io)",
    "U.S. Census Bureau, TIGER/Line Shapefiles (2025: 119th Congress districts) (public domain; credit the U.S. Census Bureau)",
    "U.S. Census Bureau, TIGER/Line Shapefiles (2026: state legislative districts, upper) (public domain; credit the U.S. Census Bureau)",
    "U.S. Census Bureau, TIGER/Line Shapefiles (2026: state legislative districts, lower) (public domain; credit the U.S. Census Bureau)",
    "U.S. Census Bureau, TIGER/Line Shapefiles (2026: unified school districts) (public domain; credit the U.S. Census Bureau)"
  ],
  "disclaimer": "Census boundaries drawn for statistics, not a legal determination: the state or local election office places each address.",
  "geography": {
    "state": "CA",
    "county": "San Francisco County, California",
    "place": "San Francisco city, California",
    "county_fips": "06075",
    "place_geoid": "0667000",
    "tract_geoid": "06075011300"
  },
  "location": {
    "address": "1019 STOCKTON ST",
    "lat": 37.795262,
    "lon": -122.408496
  },
  "status_detail": "MATCHED",
  "districts": {
    "us_house": {
      "congress": 119,
      "district": "11",
      "geoid": "0611",
      "name": "Congressional District 11",
      "at_large": false,
      "voting": true,
      "basis": "PROPERTY_POINT",
      "until": "2027-01-03",
      "same_next": true
    },
    "state_senate": {
      "district": "11",
      "geoid": "06011",
      "name": "State Senate District 11",
      "basis": "PROPERTY_POINT"
    },
    "state_house": {
      "district": "17",
      "geoid": "06017",
      "name": "Assembly District 17",
      "basis": "PROPERTY_POINT"
    },
    "school": [
      {
        "kind": "unified",
        "geoid": "0634410",
        "name": "San Francisco Unified School District",
        "grades": "K-12",
        "basis": "PROPERTY_POINT"
      }
    ]
  },
  "not_held": [],
  "basis": "PROPERTY_POINT",
  "confirm_url": "https://vote.gov/",
  "build": "p1-20261106",
  "version": "v1",
  "terms_url": "https://mcp.l3r.io/terms",
  "docs_url": "https://l3r.io/mcp"
}
```

</details>

**A point in DC**

A point instead of an address. DC has a non-voting delegate and no state legislature.

Call:

```json
{"name": "districts_for_property", "arguments": {"lat": 38.8899, "lon": -77.0091}}
```

Card:

```markdown
### Districts at 38.88990, -77.00910 (Washington, DC)
- **U.S. House (119th Congress):** the District of Columbia's Delegate (at large, non-voting); the same district from January 3, 2027
- **State legislature:** The District of Columbia has no state legislature (its Council is elected by ward and at large).
- **School district (unified):** District of Columbia Public Schools, grades PK-12
- **County and place:** District of Columbia, in Washington, DC

_Read at the point. Census boundaries drawn for statistics, not a legal determination: the state or local election office places each address. Election offices by state: https://vote.gov/_

From Athena by L3R. Sources: Census TIGER/Line.
```

## `energy_service_for_property`

Use this when someone asks who supplies electricity or gas to a US address, its grid, energy prices or power infrastructure. What energy a US house or building connects to, layer by layer, each with its source and certainty: the grid (balancing authority, ISO/RTO), the wires utility (a state map, else the federal map worded 'likely'), the retail supplier, the gas utility where mapped; the county's interconnection queue where the ISO's terms allow and planned retirements; renewables potential and nearby turbines; the utility's FERC figures and rates; solar output at the address; and the large-load power wait as official records state it, never an L3R estimate. Give property_key or query.

The general setup for the location, never a record for one house: the owner's bill shows the actual supplier. Or give a point (lat and lon): the parcel holding it, else the nearest lot within 100 m (said as the nearest, with its distance: never an exact match), else the point's place. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `city` | string | no |  |
| `county` | string | no | County (for a parcel number). |
| `lat` | number, -90 to 90 | no | Latitude, WGS84 (with lon, instead of query). |
| `lon` | number, -180 to 180 | no | Longitude, WGS84. |
| `property_key` | string | no | A PROP- key from lookup_property. |
| `query` | string | no | Or one address or parcel identifier. |
| `state` | string | no | Two-letter state (for a parcel number). |
| `zip` | string | no |  |

Give `property_key`, `query`, or `lat` with `lon`.

### Statuses

| Status | Meaning |
|---|---|
| `READ` | Layers returned. A layer that is not held is listed in `not_held`. |
| `NO_POINT` | The property has no point or county to read. |
| `NOT_HELD` | The energy data is not available right now. |
| `AMBIGUOUS` | More than one property fits. Add detail. |
| `UNMATCHED` | Nothing found. |

### Response fields

- `energy_service.grid`: `code`, `name`, `rto`, `interconnect`, `certainty`, `basis`, `source` and `licence`.
- `energy_service.delivery`: the wires utility `name`, `utility_type`, `certainty`, `basis`, and `others[]` with the other utilities in the county.
- `energy_service.supplier`: `choice` (`utility` or `customer choice`), or, for a community choice or municipal aggregation program, `programme`, `kind`, `operator`, `opt_out` and `url`, `certainty`, `state_status`, `basis` and `note`.
- `energy_service.plants[]`: the nearest plant, with `distance_mi`, `fuel`, `mw` and `status`.
- `certainty` is `INSIDE_MAP` where an open state map holds the point, `PLACE` or `COUNTY` where a city's or county's utility is read from EIA-861 (worded "likely"), and `STATE` for a state-wide fact such as retail choice.
- `not_held[]`, `geography`, `location` and `attribution`.

### Limits

This is the general setup for the location. It is not a record for one house: the owner's bill shows the actual supplier and plan. A single wires utility is named only where a state map holds the point. Otherwise it is the utility EIA-861 lists for the county, worded "likely", with the others named. Natural gas is given only where an open state map holds it. Electricity data is EIA-861 (2025) and EIA-860. Utility names are company names.

### Examples

**A county with two utilities**

Menlo Park, California. No open territory map places the point, so the wires utility is "likely". The city's community choice program, if any, is not held.

Call:

```json
{"name": "energy_service_for_property", "arguments": {"query": "870 Santa Cruz Ave, Menlo Park, CA"}}
```

Card:

```markdown
### Energy at 870 Santa Cruz Ave, Menlo Park, CA
- **Grid:** CAISO (California ISO) (CISO balancing authority) [EIA-861]
- **Wires (delivery):** likely Pacific Gas & Electric Co.; 2 utilities serve this county (also City & County of San Francisco) (investor-owned utility) [EIA-861]
- **Supplier:** the utility itself (bundled service) [EIA-861]. Community choice aggregators serve many California cities in this utility's territory; the city's program, if any, is not held here.
- **Natural gas:** not held. No open natural gas service-territory map is held for this location; CA gas retail choice: partial.
- **Nearest plant:** SRI International Cogen Project 0.79 mi [EIA-860]. A house draws from the grid as a whole, not from any one plant; the plants below are only what is nearby.

That's the general setup for this location, not a record for this house; the owner's bill shows the actual supplier and plan.

From Athena by L3R (PROP-2B077424A725D5AEC0C). Sources: U.S. EIA Form EIA-861 service territories, via Catalyst Cooperative PUDL (CC BY 4.0), U.S. EIA Form EIA-861 sales, reliability and balancing authorities, via Catalyst Cooperative PUDL (CC BY 4.0), U.S. Energy Information Administration, Form EIA-860 2025.
```

<details><summary>Full JSON</summary>

```json
{
  "status": "READ",
  "query_kind": "ADDRESS",
  "property_key": "PROP-2B077424A725D5AEC0C",
  "match": {
    "confidence": 0.9,
    "method": "ADDRESS"
  },
  "athena_url": "https://3drights.com",
  "geography": {
    "state": "CA",
    "county": "San Mateo County, California",
    "place": "Menlo Park city, California",
    "county_fips": "06081",
    "place_geoid": "0646870"
  },
  "attribution": [
    "From Athena by L3R (l3r.io)",
    "U.S. EIA Form EIA-861 service territories, via Catalyst Cooperative PUDL (CC BY 4.0)",
    "U.S. EIA Form EIA-861 sales, reliability and balancing authorities, via Catalyst Cooperative PUDL (CC BY 4.0)",
    "U.S. Energy Information Administration, Form EIA-860 2025 (public domain)"
  ],
  "location": {
    "lat": 37.450466,
    "lon": -122.185926
  },
  "status_detail": "MATCHED",
  "energy_service": {
    "grid": {
      "code": "CISO",
      "name": "California Independent System Operator",
      "rto": "CAISO (California ISO)",
      "interconnect": "western",
      "certainty": "COUNTY",
      "basis": "every wires utility EIA-861 lists for this county reports to this balancing authority",
      "source": "U.S. EIA Form EIA-861 sales, reliability and balancing authorities, via Catalyst Cooperative PUDL",
      "licence": "CC BY 4.0"
    },
    "delivery": {
      "name": "Pacific Gas & Electric Co.",
      "certainty": "LIKELY",
      "utility_type": "investor-owned utility",
      "n_utilities": 2,
      "basis": "the largest of the 2 utilities EIA-861 lists for this county, by distribution customers; no open territory map places the point",
      "source": "U.S. EIA Form EIA-861 service territories, via Catalyst Cooperative PUDL",
      "licence": "CC BY 4.0",
      "others": [
        {
          "name": "City & County of San Francisco"
        }
      ]
    },
    "supplier": {
      "choice": "utility",
      "certainty": "STATE",
      "state_status": "partial",
      "basis": "homes here buy supply from the utility (bundled service; no residential retail marketer sales in the state, EIA-861)",
      "source": "U.S. EIA Form EIA-861 sales, reliability and balancing authorities, via Catalyst Cooperative PUDL",
      "licence": "CC BY 4.0",
      "note": "Community choice aggregators serve many California cities in this utility's territory; the city's program, if any, is not held here."
    },
    "plants": [
      {
        "name": "SRI International Cogen Project",
        "distance_mi": 0.79,
        "fuel": "natural gas",
        "mw": 6.0,
        "status": "operating",
        "ident": "EIA 50537",
        "operator": "IPT SRI Cogeneration Inc",
        "role": "nearest",
        "source": "U.S. Energy Information Administration, Form EIA-860 2025",
        "licence": "public domain"
      }
    ],
    "wording": "That's the general setup for this location, not a record for this house; the owner's bill shows the actual supplier and plan."
  },
  "not_held": [
    {
      "category": "gas",
      "note": "No open natural gas service-territory map is held for this location; CA gas retail choice: partial."
    }
  ],
  "build": "p1-20261106",
  "version": "2026-11-10",
  "year": 2025,
  "census": false,
  "terms_url": "https://mcp.l3r.io/terms",
  "docs_url": "https://l3r.io/mcp"
}
```

</details>

## `site_screen_for_property`

Use this when someone asks whether a US lot can be built on: flood zones, wetlands, protected land, contamination, slope or sewer. A development site screen for one US property from federal open data: FEMA flood zones where FEMA's flood map is loaded (coverage_for_county says where; never 'outside a flood zone' where unloaded or unmapped), wetlands, protected areas, EPA contamination within 1 mi, slope, sewer and military sites.

Where held: oil, gas and injection wells (the operator where it is a company), BLM mining claims, BLM's other federal mineral cases and rights-of-way, state trust surface and mineral estate; Texas ERCOT power-for-land facts, never a score; never a person's, claimant's, lessee's or holder's name. mode adds a shipyard, logistics or drone screen. Status READ, PARTIAL, NOT_HELD, NO_POINT, AMBIGUOUS or UNMATCHED. A layer not shown never means the hazard is absent. Screening only: not a flood determination, wetland delineation, environmental site assessment or survey. Also a 'Freight access' line (BTS NTAD, USACE): nearest intermodal terminal, truck parking, freight road, rail station and lock.

Also NRC spill reports, EPA ECHO enforcement within 1 mi and ATSDR assessments for its city; contamination_for_county gives a county's totals. Area environment and health context: livability_for_place. Or give a point (lat and lon): the parcel holding it, else the nearest lot within 100 m (said as the nearest, with its distance: never an exact match), else the point's place. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Modes

Every call returns the base screen. `mode` adds one set of facts against stated thresholds, never a score or a recommendation.

| `mode` | Adds |
|---|---|
| none (default) | Flood zone, wetlands, protected areas, contamination, terrain, sewer, freight access, and wells, mining claims, federal leases and rights-of-way where held. |
| `shipyard` | Shipyard criteria (channel depth, waterfront, lot size, zoning, flood zone, wetlands, Superfund, rail, interstate, transmission line) and nearby shipyard docks, federal sites and workforce. Thresholds are set with `min_channel_depth_ft` and `min_acres`. |
| `logistics` | Logistics site facts: land-use class, distance to an interchange, airport and rail, flood zone, and distribution sites nearby. The lot size test is set with `min_acres`. |
| `drone` | A drone nest screen: lot size, zoning, nearest airports, the FAA UAS facility map ceiling, airspace class, heliports, schools and hospitals nearby, FAA drone delivery reviews, and city and state drone rules. |

For counts of lots passing the logistics tests across a county, use `list_reference_data` with `list` `logistics_sites`.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `city` | string | no |  |
| `county` | string | no | County (for a parcel number). |
| `detail` | string, one of `short`, `full` | no | `full` lists the contamination records (default `short`: counts). |
| `lat` | number, -90 to 90 | no | Latitude, WGS84 (with lon, instead of query). |
| `lon` | number, -180 to 180 | no | Longitude, WGS84. |
| `min_acres` | integer, 1 to 5000 | no | Mode `shipyard` or `logistics`: lot size test, acres (default 20). |
| `min_channel_depth_ft` | integer, 5 to 80 | no | Mode `shipyard`: channel depth test, ft (default 35). |
| `mode` | string | no | `shipyard` (channel depth, waterfront, rail, nearby yards), `logistics` (interchange, airport, rail, distribution sites) or `drone` (airspace, UAS ceiling, heliports, drone rules), facts only. |
| `property_key` | string | no | A PROP- key from lookup_property. |
| `query` | string | no | Or one address or parcel identifier. |
| `state` | string | no | Two-letter state (for a parcel number). |
| `zip` | string | no |  |

Give `property_key`, `query`, or `lat` with `lon`.

### Statuses

| Status | Meaning |
|---|---|
| `READ` | Every layer returned. |
| `PARTIAL` | Some layers returned. The others are in `not_held`. |
| `NOT_HELD` | No layer held for this place. |
| `NO_POINT` | The property has no public point to screen. |
| `AMBIGUOUS` | More than one property fits. Add detail. |
| `UNMATCHED` | Nothing found. |

### Response fields

- `site.basis` says what the layers were read against: the parcel outline where L3R has screened it, else the property's point. The card says which.
- `site.flood` (`zones[]`, `sfha`, `panel`), `site.wetlands`, `site.protected_areas[]`, `site.contamination`, `site.terrain` (`elevation_ft`, `slope_bands_pct[]`) and `site.sewer`. A layer that is not held is left out.
- `not_held[]`: each layer not held, with `what` and `why`. A layer not held never means the hazard is absent.
- `shipyard_screen` (with `mode` `shipyard`): `criteria[]` each met, not met or not held, `met`, `context` (nearby shipyard docks, federal sites, workforce), the thresholds used and `sources`.
- `sources[]` with each publisher, license and as-of date, `disclaimer` and `attribution`.

### Limits

Screening only. It is not a flood determination, a wetland delineation, a Phase I environmental site assessment or a survey. Not being in a mapped flood zone or wetland never means no flood or wetland. Confirm with the agencies before relying on it. Layers are loaded state by state and area by area. At the time of these examples the FEMA flood map and the terrain tiles were not held for the addresses below, and the answer said so.

### Examples

**Wetlands, parks, contamination and sewer**

Menlo Park, California. The flood and terrain layers are not held here yet, so the status is `PARTIAL` and both are listed in `not_held`.

Call:

```json
{"name": "site_screen_for_property", "arguments": {"query": "870 Santa Cruz Ave, Menlo Park, CA"}}
```

Card:

```markdown
### Site screen: 870 Santa Cruz Ave, Menlo Park, CA
_Read at the property's point (no screened parcel outline is held for it)._
- **Wetlands:** none mapped at the point [USFWS NWI]
- **Protected areas:** Fremont Park (local government-managed, GAP 4) 440 ft; Nealon Park (local government-managed, GAP 4) 0.28 mi; Jack W. Lyle Park (local government-managed, GAP 4) 0.38 mi [PAD-US]
- **Contamination within 1 mi:** 26 leaking underground tank release; nearest: Leaking underground storage tank (state list) 0.17 mi [EPA FRS, EPA RCRA, EPA UST Finder]
- **Sewer:** No open sewer service-area layer for this place; nearest wastewater plant Palo Alto Regional Water Quality Control Plant 4.2 mi [EPA ECHO]
- Not held: FEMA flood zone (FEMA's flood map (NFHL) is not held for this state yet, so no flood zone is given here).
- Not held: terrain (3DEP elevation and slope) (the 3DEP elevation tile for this point is not held or could not be read in time).

_Screening only: not a flood zone determination, wetland delineation, Phase I environmental site assessment or survey. Not being in a mapped flood zone or wetland never means no flood or wetland. Confirm with the agencies before relying on it._

From Athena by L3R (PROP-2B077424A725D5AEC0C). Sources: U.S. Fish and Wildlife Service, National Wetlands Inventory, USGS Protected Areas Database of the United States (PAD-US) 4.1, U.S. EPA Facility Registry Service: remediation sites (SEMS, ACRES, FFDOCKET, BRAC, LUST-ARRA), U.S. EPA RCRA corrective action areas, U.S. EPA UST Finder: leaking underground storage tank releases (national composite of state data, 2018-2021), U.S. EPA ECHO facility records.
```

<details><summary>Full JSON</summary>

```json
{
  "status": "PARTIAL",
  "query_kind": "ADDRESS",
  "property_key": "PROP-2B077424A725D5AEC0C",
  "match": {
    "confidence": 0.9,
    "method": "ADDRESS"
  },
  "athena_url": "https://3drights.com",
  "geography": {
    "state": "CA",
    "county": "San Mateo County, California",
    "place": "Menlo Park city, California",
    "county_fips": "06081"
  },
  "attribution": [
    "From Athena by L3R (l3r.io)",
    "U.S. EPA ECHO facility records (U.S. Government work)",
    "U.S. Fish and Wildlife Service, National Wetlands Inventory (U.S. Government work)",
    "USGS Protected Areas Database of the United States (PAD-US) 4.1 (public domain)",
    "U.S. EPA Facility Registry Service: remediation sites (SEMS, ACRES, FFDOCKET, BRAC, LUST-ARRA) (U.S. Government work)",
    "U.S. EPA RCRA corrective action areas (U.S. Government work)",
    "U.S. EPA UST Finder: leaking underground storage tank releases (national composite of state data, 2018-2021) (U.S. Government work)"
  ],
  "disclaimer": "Screening only: not a flood zone determination, wetland delineation, Phase I environmental site assessment or survey. Not being in a mapped flood zone or wetland never means no flood or wetland. Confirm with the agencies before relying on it.",
  "location": {
    "lat": 37.450466,
    "lon": -122.185926,
    "precision": "PARCEL_POINT"
  },
  "status_detail": "MATCHED",
  "site": {
    "basis": "POINT",
    "wetlands": {
      "inside": false,
      "types": []
    },
    "protected_areas": [
      {
        "name": "Fremont Park",
        "manager_type": "local government",
        "manager": "CITY",
        "gap_status": "GAP 4 (no known mandate for protection)",
        "designation": "Local Park",
        "category": "Fee",
        "distance_mi": 0.08,
        "distance_ft": 440
      },
      {
        "name": "Nealon Park",
        "manager_type": "local government",
        "manager": "CITY",
        "gap_status": "GAP 4 (no known mandate for protection)",
        "designation": "Local Park",
        "category": "Fee",
        "distance_mi": 0.28
      },
      {
        "name": "Jack W. Lyle Park",
        "manager_type": "local government",
        "manager": "CITY",
        "gap_status": "GAP 4 (no known mandate for protection)",
        "designation": "Local Park",
        "category": "Fee",
        "distance_mi": 0.38
      }
    ],
    "contamination": {
      "within_miles": 1.0,
      "counts": {
        "superfund_npl": 0,
        "superfund_other": 0,
        "brownfields": 0,
        "federal_facility": 0,
        "base_closure": 0,
        "lust": 26,
        "lust_open": 0,
        "rcra_corrective_action": 0
      },
      "sites": [
        {
          "program": "Leaking underground storage tank (state list)",
          "status": "No Further Action",
          "distance_mi": 0.17
        },
        {
          "program": "Leaking underground storage tank (state list)",
          "status": "No Further Action",
          "distance_mi": 0.28
        },
        {
          "program": "Leaking underground storage tank (state list)",
          "status": "No Further Action",
          "distance_mi": 0.29
        },
        {
          "program": "Leaking underground storage tank (state list)",
          "status": "No Further Action",
          "distance_mi": 0.32
        },
        {
          "program": "Leaking underground storage tank (state list)",
          "status": "No Further Action",
          "distance_mi": 0.33
        }
      ]
    },
    "sewer": {
      "note": "No open sewer service-area layer for this place.",
      "nearest_wastewater_plant": {
        "name": "Palo Alto Regional Water Quality Control Plant",
        "distance_mi": 4.2,
        "ident": "CA0037834",
        "source": "U.S. EPA ECHO facility records",
        "licence": "U.S. Government work"
      }
    }
  },
  "not_held": [
    {
      "what": "FEMA flood zone",
      "why": "FEMA's flood map (NFHL) is not held for this state yet, so no flood zone is given here"
    },
    {
      "what": "terrain (3DEP elevation and slope)",
      "why": "the 3DEP elevation tile for this point is not held or could not be read in time"
    }
  ],
  "build": "p1-20261106",
  "version": "v1",
  "sources": [
    {
      "ref": "us_fws_nwi_wetlands",
      "name": "U.S. Fish and Wildlife Service, National Wetlands Inventory",
      "licence": "U.S. Government work",
      "as_of": "2026-10-25"
    },
    {
      "ref": "us_padus_fee",
      "name": "USGS Protected Areas Database of the United States (PAD-US) 4.1",
      "licence": "public domain",
      "as_of": "2026-10-28"
    },
    {
      "ref": "us_epa_frs_remediation_sites",
      "name": "U.S. EPA Facility Registry Service: remediation sites (SEMS, ACRES, FFDOCKET, BRAC, LUST-ARRA)",
      "licence": "U.S. Government work",
      "as_of": "2026-10-18"
    },
    {
      "ref": "us_epa_rcra_corrective_action_areas",
      "name": "U.S. EPA RCRA corrective action areas",
      "licence": "U.S. Government work",
      "as_of": "2026-11-06"
    },
    {
      "ref": "us_epa_ust_finder_releases",
      "name": "U.S. EPA UST Finder: leaking underground storage tank releases (national composite of state data, 2018-2021)",
      "licence": "U.S. Government work",
      "as_of": "2018-2021 (tribal data to 2025-10)"
    }
  ],
  "terms_url": "https://mcp.l3r.io/terms",
  "docs_url": "https://l3r.io/mcp"
}
```

</details>

**Shipyard criteria**

Newport News, Virginia, with `mode` `shipyard`. The site screen lines above the criteria are trimmed here; the channel layer was not loaded, so channel depth and waterfront say not held.

Call:

```json
{"name": "site_screen_for_property", "arguments": {"query": "4101 Washington Ave, Newport News, VA", "mode": "shipyard"}}
```

Card:

```markdown
### Site screen: 4101 Washington Ave (listed as 85 33rd St), Newport News, VA 23607

**Shipyard criteria** (6 of 10 met)
- **Channel depth at the nearest federal channel reach:** not held (the USACE channel framework is not loaded)
- **Waterfront: next to a federal channel:** not held (the USACE channel framework is not loaded)
- **Lot size:** meets, 431.3 acres (screened lot) (test: 20 acres or more)
- **Zoning reads as industrial, maritime or port:** meets, M2 (M2) (test: the district's own code or name says industrial, manufacturing, maritime or port; read from the district's code and name only; not a use determination)
- **Outside FEMA's Special Flood Hazard Area:** not held (FEMA's flood map is not shown here yet)
- **No mapped wetland on the lot or point:** does not meet, Estuarine and Marine Deepwater
- **No Superfund NPL site within 1 mi:** meets, 0 NPL, 0 other Superfund, 3 brownfield, 2 RCRA corrective action within 1 mi
- **Rail line within 1 mi:** meets, Peninsula Subdivision 0.34 mi
- **Interstate within 5 mi:** meets, I-664 0.56 mi
- **Transmission line within 2 mi:** meets, nearest line 0.40 mi, 230 kV

**Shipyards, federal sites and workforce nearby**
- USACE shipyard dock records within 10 mi: 10: Northrop Grumman Newport News, Pier No. 6 0.20 mi; Northrop Grumman Newport News, Pier No. 5 0.26 mi; Northrop Grumman Newport News, Pier No. 4 0.32 mi
- DoD installation (BTS NTAD) at the point or within 1 mi: 0
- Federal real property (GSA FRPP) nearby: 1: Newport News Courthouse 0.89 mi
- EPA-listed base closure (BRAC) cleanup sites within 1 mi: 0
- Shipbuilding workforce (Census CBP, NAICS 336611): not held yet

_Factual criteria against the stated thresholds only: not a recommendation, survey, channel condition report or site assessment. Depths are as USACE records them for the reach._

From Athena by L3R (PROP-4E1C236162F4876059B). Sources: U.S. Fish and Wildlife Service, National Wetlands Inventory; USGS Protected Areas Database of the United States 4.1; U.S. EPA Facility Registry Service: remediation sites; U.S. EPA RCRA corrective action areas; U.S. EPA UST Finder: leaking underground storage tank releases; USGS 3D Elevation Program, 1/3 arc-second DEM; U.S. Bureau of Land Management, MLRS mining claims, leases, cases and rights-of-way; U.S. Coast Guard National Response Center, reports since 1990; U.S. EPA ECHO Exporter and ICIS FE&C case downloads; ATSDR public health assessments and health consultations; U.S. EPA ECHO facility records; USACE National Channel Framework, channel reaches; USACE Navigation Data Center, navigation facilities; U.S. Census Bureau; North American Rail Network via BTS NTAD; FAA airports via BTS NTAD; USACE principal ports via BTS NTAD; MARAD commercial strategic seaports via BTS NTAD; Intermodal rail terminals; U.S. Energy Information Administration, Form EIA-860 2025; HIFLD; U.S. General Services Administration, Federal Real Property Profile, FY2025.

_Screening only, not a flood, wetland or environmental determination or survey; outside a mapped zone never means no risk. Confirm with the agencies._
```

## `data_center_projects`

Use this when someone asks about data centers being built or proposed in a US place, or the permits, zoning cases and power requests behind them. US data center projects backed by official records only (permits, zoning cases, large-load filings, incentive approvals, air permits, interconnection lists); news, press releases and company blogs never count. Each project: an id (FACILITY-...), location, every evidence item, a status from the latest official record, MW and square feet only where a record states them, and the developer company as the record names it (never a person).

Give project_id; property_key or query for projects within 15 mi; or a county (with state, or fips) or a town as query for that county's, newest first. Status READ, NOT_HELD, AMBIGUOUS or UNMATCHED. No owners, values or person names. Or give a point (lat and lon): the parcel holding it, else the nearest lot within 100 m (said as the nearest, with its distance: never an exact match), else the point's place. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `city` | string | no |  |
| `county` | string | no | A county name with state and no query (e.g. Loudoun, VA): that county's projects, newest first; with query, the address's county. |
| `fips` | string | no | Or the 5-digit county FIPS: that county's projects. |
| `lat` | number, -90 to 90 | no | Latitude, WGS84 (with lon, instead of query). |
| `limit` | integer, 1 to 50 | no | County or town lists: 1 to 50 (default 20). |
| `lon` | number, -180 to 180 | no | Longitude, WGS84. |
| `page` | integer | no | County or town lists: the page, 1 first (the card says when there is more). |
| `project_id` | string | no | A FACILITY- project id. |
| `property_key` | string | no | Or an L3R PROP- key: the projects near it. |
| `query` | string | no | Or one street address or parcel identifier: the projects near it; or a town, city or county with its state (`Ashburn, VA`): that county's projects. |
| `state` | string | no | Two-letter state (for a parcel number). |
| `zip` | string | no |  |

Give `project_id`, or `property_key`, `query` or `lat` with `lon` for the projects within 15 miles (up to 3). Or give `county` with `state`, `fips`, or a town with its state as `query` for a county's projects, newest first.

### Statuses

| Status | Meaning |
|---|---|
| `READ` | Projects returned. With a property and none within 15 miles, `projects` is empty and the card says so. |
| `NOT_HELD` | The project data is not available right now. |
| `AMBIGUOUS` | More than one property fits. Add detail. |
| `UNMATCHED` | Nothing found. |

### Response fields

- `project`: `project_id`, `name`, `state`, `county`, `location_precision` (a point, or the county), `status`, `status_date`, `history[]` (each step with its date and the record that shows it), `evidence[]` and `n_evidence`. MW and square feet appear only where an official record states them. The developer or applicant company appears as the record prints it (a business, never a person), with its parent only where an SEC or state filing shows it.
- Each `evidence` item has `record_type`, `stage`, `date`, `agency`, `url` and `record_id`.
- `status` is the latest official record: proposed, zoning approved, building permit issued, permitted, under construction, energised, denied or withdrawn, or approval voided by court.
- `status_group` is the project's stage: proposed, permitted, under construction, operational, unknown or withdrawn. County and town lists add `status_counts`, the number of projects at each stage, and the card leads with them.
- With a property: `projects[]` with `distance_mi`, and `radius_mi`.
- `basis`, `not_held[]` and `attribution`.

### Limits

A project not listed here may still exist. Only official records count, so a project known only from news is not shown. Each evidence item links to its record. No owners, values or person names. Interconnection and large-load study lists count as evidence of a proposal only.

### Examples

**A project, by ID**

A rezoning in Prince William County, Virginia. The status comes from the latest official record, here a court ruling.

Call:

```json
{"name": "data_center_projects", "arguments": {"project_id": "FACILITY-45b796647b37"}}
```

Card:

```markdown
### Data center projects
**Prince William Digital Gateway** (FACILITY-45b796647b37) — Prince William County, VA
- Status: approval voided by court (2026-07-29, from the record below)
- Official records (3):
  - 2022-11-01: zoning or land-use case (rezoning, site plan, special use permit) REZ2022-00032/33/36, Prince William County, VA — https://www.pwcva.gov/department/planning-office/pw-digital-gateway
  - 2023-12: zoning or land-use case (rezoning, site plan, special use permit) REZ2022-00032/33/36, Prince William County, VA — https://www.pwcva.gov/department/planning-office/pw-digital-gateway
  - 2026-07-29: zoning or land-use case (rezoning, site plan, special use permit) REZ2022-00032/33/36, Prince William County, VA — https://www.pwcva.gov/department/planning-office/pw-digital-gateway

_Shown only from official records (permits, zoning and land-use cases, utility dockets, incentive approvals, environmental and air permits, EIS notices, interconnection or large-load lists), each dated and linked. News, press releases and company announcements never count. A project not listed here may still exist._

From Athena by L3R. Sources: Official public records, linked.
```

<details><summary>Full JSON</summary>

```json
{
  "query_kind": "PROJECT_ID",
  "attribution": [
    "From Athena by L3R (l3r.io)",
    "Official public records (permits, zoning cases, utility dockets, incentive approvals, environmental permits, interconnection lists), each linked (official public records)"
  ],
  "basis": "Shown only from official records (permits, zoning and land-use cases, utility dockets, incentive approvals, environmental and air permits, EIS notices, interconnection or large-load lists), each dated and linked. News, press releases and company announcements never count. A project not listed here may still exist.",
  "status": "READ",
  "project": {
    "project_id": "FACILITY-45b796647b37",
    "name": "Prince William Digital Gateway",
    "state": "VA",
    "county": "Prince William",
    "location_precision": "county",
    "status": "approval voided by court",
    "status_date": "2026-07-29",
    "status_record": 2,
    "history": [
      {
        "status": "proposed",
        "date": "2022-11-01",
        "record": 0
      },
      {
        "status": "zoning approved",
        "date": "2023-12",
        "record": 1
      },
      {
        "status": "approval voided by court",
        "date": "2026-07-29",
        "record": 2
      }
    ],
    "evidence": [
      {
        "record_type": "zoning or land-use case (rezoning, site plan, special use permit)",
        "stage": "proposed",
        "date": "2022-11-01",
        "agency": "Prince William County, VA",
        "url": "https://www.pwcva.gov/department/planning-office/pw-digital-gateway",
        "record_id": "REZ2022-00032/33/36"
      },
      {
        "record_type": "zoning or land-use case (rezoning, site plan, special use permit)",
        "stage": "zoning approved",
        "date": "2023-12",
        "agency": "Prince William County, VA",
        "url": "https://www.pwcva.gov/department/planning-office/pw-digital-gateway",
        "record_id": "REZ2022-00032/33/36"
      },
      {
        "record_type": "zoning or land-use case (rezoning, site plan, special use permit)",
        "stage": "approval voided by court",
        "date": "2026-07-29",
        "agency": "Prince William County, VA",
        "url": "https://www.pwcva.gov/department/planning-office/pw-digital-gateway",
        "record_id": "REZ2022-00032/33/36"
      }
    ],
    "n_evidence": 3
  },
  "build": "p1-20261106",
  "version": "v2",
  "terms_url": "https://mcp.l3r.io/terms",
  "docs_url": "https://l3r.io/mcp"
}
```

</details>

**An address with no project nearby**

The card says none is held within 15 miles. That does not mean none exists.

Call:

```json
{"name": "data_center_projects", "arguments": {"query": "21711 Filigree Ct, Ashburn, VA 20147"}}
```

Card:

```markdown
### Data center projects: 21711 Filigree Ct, Ashburn, VA 20147
No data center project with an official record is held within 15 mi.

_Shown only from official records (permits, zoning and land-use cases, utility dockets, incentive approvals, environmental and air permits, EIS notices, interconnection or large-load lists), each dated and linked. News, press releases and company announcements never count. A project not listed here may still exist._

From Athena by L3R (PROP-0141F3838A29AA9C3D4). Sources: Official public records, linked.
```

## `energy_plant_history`

Use this when someone asks how much electricity a US power plant generates, what fuel it burns, or how that changed over time. Monthly and annual net generation (MWh) and fuel consumed for one US power plant from EIA-923 (24 months, 6 years), with fuel mix, MW, balancing authority and operating company. Give plant_id ('EIA 3470' or 3470), or a property for the nearest operating plants (limit 1 to 3). Status READ, NOT_HELD, AMBIGUOUS or UNMATCHED. A month not shown is left out, never estimated. Public-domain EIA data. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `city` | string | no |  |
| `county` | string | no | County name (with query, for a parcel number). |
| `limit` | integer, 1 to 3 | no | With a property: the nearest 1 to 3 operating plants (default 1). |
| `plant_id` | integer | no | One EIA plant id, e.g. `EIA 3470` or 3470. |
| `property_key` | string | no | Or a PROP- key. |
| `query` | string | no | Or one address or parcel identifier. |
| `state` | string | no | Two-letter state (with query, for a parcel number). |
| `zip` | string | no |  |

Give `plant_id`, or `property_key` or `query` for the nearest operating plants.

### Statuses

| Status | Meaning |
|---|---|
| `READ` | Plants returned. |
| `NOT_HELD` | No data held. |
| `AMBIGUOUS` | More than one property fits. Add detail. |
| `UNMATCHED` | Nothing found. |

### Response fields

- `plants[]`: the plant's `plant_id`, `name`, `state`, `fuel`, `mw`, `balancing_authority` and `operator`, with `monthly[]` and `annual[]` generation, `fuel_mix` and `fuel_mix_basis`.
- `as_of[]`: each EIA dataset with its newest period.
- `attribution`.

### Limits

The last 24 months are held monthly where EIA surveys the plant monthly, and the last 6 years annually. A month not held is left out, never estimated. Public-domain EIA data, read from a daily index. The service does not call EIA per request.

### Examples

**A coal plant, by EIA ID**

W A Parish in Texas.

Call:

```json
{"name": "energy_plant_history", "arguments": {"plant_id": "EIA 3470"}}
```

Card:

```markdown
### Power plant generation
**W A Parish** (EIA 3470, TX)
- subbituminous coal; 4,008 MW; balancing authority ERCO; operated by NRG Texas Power LLC
- Net generation, 2025-09 to 2026-08: 13,652 GWh (prior 12 months 15,069 GWh)
- Newest month 2026-08: 1,307 GWh
- By year: 2025 15,579 GWh, 2024 12,166 GWh, 2023 10,743 GWh, 2022 13,122 GWh, 2021 14,817 GWh
- Fuel mix (2025-09 to 2026-08): Subbituminous Coal 82%, Natural Gas 18%

From Athena by L3R. Sources: U.S. Energy Information Administration (EIA): EIA-860M to 2026-08; EIA-923 monthly to 2026-08; EIA-923 annual to 2025.
```

<details><summary>Full JSON</summary>

```json
{
  "attribution": [
    "From Athena by L3R (l3r.io)",
    "U.S. Energy Information Administration (EIA), EIA-860M generator inventory, data to 2026-08 (public domain)",
    "U.S. Energy Information Administration (EIA), EIA-923 power plant operations (monthly), data to 2026-08 (public domain)",
    "U.S. Energy Information Administration (EIA), EIA-923 power plant operations (annual), data to 2025 (public domain)"
  ],
  "query_kind": "PLANT_ID",
  "status": "READ",
  "plants": [
    {
      "plant_id": "EIA 3470",
      "name": "W A Parish",
      "state": "TX",
      "balancing_authority": "ERCO",
      "operator": "NRG Texas Power LLC",
      "mw": 4008.4,
      "fuel": "Subbituminous Coal",
      "monthly": [
        {
          "period": "2026-08",
          "net_mwh": 1307188,
          "fuel_mmbtu": 14984865
        },
        {
          "period": "2026-07",
          "net_mwh": 1437669,
          "fuel_mmbtu": 16198900
        },
        {
          "period": "2026-06",
          "net_mwh": 1263580,
          "fuel_mmbtu": 14381139
        },
        {
          "period": "2026-05",
          "net_mwh": 768026,
          "fuel_mmbtu": 8842428
        },
        {
          "period": "2026-04",
          "net_mwh": 865262,
          "fuel_mmbtu": 9576968
        },
        {
          "period": "2026-03",
          "net_mwh": 785657,
          "fuel_mmbtu": 8863998
        },
        {
          "period": "2026-02",
          "net_mwh": 636410,
          "fuel_mmbtu": 7143632
        },
        {
          "period": "2026-01",
          "net_mwh": 1206495,
          "fuel_mmbtu": 13517572
        },
        {
          "period": "2025-12",
          "net_mwh": 1082392,
          "fuel_mmbtu": 12411772
        },
        {
          "period": "2025-11",
          "net_mwh": 1317843,
          "fuel_mmbtu": 14917938
        },
        {
          "period": "2025-10",
          "net_mwh": 1414804,
          "fuel_mmbtu": 15954341
        },
        {
          "period": "2025-09",
          "net_mwh": 1567057,
          "fuel_mmbtu": 17572321
        },
        {
          "period": "2025-08",
          "net_mwh": 1705697,
          "fuel_mmbtu": 19285562
        },
        {
          "period": "2025-07",
          "net_mwh": 1552663,
          "fuel_mmbtu": 17941491
        },
        {
          "period": "2025-06",
          "net_mwh": 1392040,
          "fuel_mmbtu": 15790163
        },
        {
          "period": "2025-05",
          "net_mwh": 1298658,
          "fuel_mmbtu": 14616297
        },
        {
          "period": "2025-04",
          "net_mwh": 921624,
          "fuel_mmbtu": 10391959
        },
        {
          "period": "2025-03",
          "net_mwh": 1096546,
          "fuel_mmbtu": 12168688
        },
        {
          "period": "2025-02",
          "net_mwh": 878771,
          "fuel_mmbtu": 10082563
        },
        {
          "period": "2025-01",
          "net_mwh": 1350590,
          "fuel_mmbtu": 15033983
        },
        {
          "period": "2024-12",
          "net_mwh": 1158192,
          "fuel_mmbtu": 13125122
        },
        {
          "period": "2024-11",
          "net_mwh": 1032907,
          "fuel_mmbtu": 11867495
        },
        {
          "period": "2024-10",
          "net_mwh": 1399201,
          "fuel_mmbtu": 16013555
        },
        {
          "period": "2024-09",
          "net_mwh": 1282333,
          "fuel_mmbtu": 15030091
        }
      ],
      "annual": [
        {
          "period": "2025",
          "net_mwh": 15578685,
          "fuel_mmbtu": 176167078
        },
        {
          "period": "2024",
          "net_mwh": 12165789,
          "fuel_mmbtu": 140788773
        },
        {
          "period": "2023",
          "net_mwh": 10743262,
          "fuel_mmbtu": 125498704
        },
        {
          "period": "2022",
          "net_mwh": 13122023,
          "fuel_mmbtu": 147336723
        },
        {
          "period": "2021",
          "net_mwh": 14816763,
          "fuel_mmbtu": 162698296
        },
        {
          "period": "2020",
          "net_mwh": 10810190,
          "fuel_mmbtu": 121651510
        }
      ],
      "fuel_mix": [
        {
          "fuel": "Subbituminous Coal",
          "net_mwh": 11212345,
          "share": 0.821
        },
        {
          "fuel": "Natural Gas",
          "net_mwh": 2440038,
          "share": 0.179
        }
      ],
      "fuel_mix_basis": "2025-09 to 2026-08"
    }
  ],
  "as_of": [
    {
      "category": "EIA-860M",
      "period": "2026-08"
    },
    {
      "category": "EIA-923 monthly",
      "period": "2026-08"
    },
    {
      "category": "EIA-923 annual",
      "period": "2025"
    }
  ],
  "build": "p1-20261106",
  "version": "2026-11-10",
  "terms_url": "https://mcp.l3r.io/terms",
  "docs_url": "https://l3r.io/mcp"
}
```

</details>

## `electricity_state_profile`

Use this when someone asks about electricity prices, power bills, energy use or power-sector emissions in a US state. Electricity in one US state (or US): retail price by sector, sales and customers for EIA's newest month with 24-month and 6-year history, CO2 from generation by fuel, State Energy Data System totals and rank, coal delivered, and EIA's Short-Term Energy Outlook. Give state or a property. mode 'fuel': where the state's crude and motor fuels come from, with weekly fuel prices. mode 'international': the U.S. beside ten countries (with country, that country). Status READ or NOT_HELD. Public-domain EIA data.

Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `city` | string | no |  |
| `country` | string | no | Mode international: one country, e.g. China, Germany, US. |
| `county` | string | no | County name (with query, for a parcel number). |
| `mode` | string, one of `electricity`, `fuel`, `international` | no | Electricity (default), fuel (the state's fuel supply chain) or international (electricity by country). |
| `property_key` | string | no | Or a PROP- key. |
| `query` | string | no | Or one address or parcel identifier. |
| `state` | string | no | One state: two letters (TX), its name, or US. |
| `zip` | string | no |  |

Give `state`, or `property_key` or `query`.

### Statuses

| Status | Meaning |
|---|---|
| `READ` | Profile returned. |
| `NOT_HELD` | No data held. |

### Response fields

- `retail`: `latest_month`, `sectors[]` (`price_cents_kwh`, `price_year_ago`, `sales_gwh` and `customers`), `monthly[]`, `annual[]` and `nation` for the US average.
- `emissions`: `latest_year`, `co2_kt`, `co2_lb_mwh`, `by_fuel[]` and `annual[]`.
- `as_of[]` and `attribution`.

### Limits

Public-domain EIA data, read from a daily index. The service does not call EIA per request. Sector codes are all, residential, commercial, industrial and transportation.

### Examples

**A state**

Texas.

Call:

```json
{"name": "electricity_state_profile", "arguments": {"state": "TX"}}
```

Card:

```markdown
### Electricity in TX
**Average retail price, 2026-08** (cents/kWh; a year earlier in brackets):
- all sectors 11.23 (10.42); residential 15.91 (15.40); commercial 8.96 (8.76); industrial 7.21 (6.42); transportation 6.56 (3.76)
- Sales 54,796 GWh to 14,919,749 customers
- U.S. average, all sectors: 14.87
- By year, all sectors: 2025 9.97, 2024 9.79, 2023 10.04, 2022 10.16, 2021 9.14
**CO2 from electricity, 2025:** 213.8 million metric tons (783 lb/MWh)
- By fuel: natural gas 138.5, coal 74.9, petroleum 0.3 million t

From Athena by L3R. Sources: U.S. Energy Information Administration (EIA): EIA-861M to 2026-08; EIA-861 to 2025; State Electricity Profiles to 2025.
```

<details><summary>Full JSON</summary>

```json
{
  "attribution": [
    "From Athena by L3R (l3r.io)",
    "U.S. Energy Information Administration (EIA), EIA electricity retail sales (EIA-861M), data to 2026-08 (public domain)",
    "U.S. Energy Information Administration (EIA), EIA electricity retail sales (EIA-861), data to 2025 (public domain)",
    "U.S. Energy Information Administration (EIA), EIA State Electricity Profiles, emissions by state and fuel, data to 2025 (public domain)"
  ],
  "query_kind": "STATE",
  "state": "TX",
  "retail": {
    "latest_month": "2026-08",
    "sectors": [
      {
        "sector": "all sectors",
        "price_cents_kwh": 11.23,
        "price_year_ago": 10.42,
        "sales_gwh": 54795.8,
        "customers": 14919749
      },
      {
        "sector": "residential",
        "price_cents_kwh": 15.91,
        "price_year_ago": 15.4,
        "sales_gwh": 21667.8,
        "customers": 12977001
      },
      {
        "sector": "commercial",
        "price_cents_kwh": 8.96,
        "price_year_ago": 8.76,
        "sales_gwh": 18258.3,
        "customers": 1529193
      },
      {
        "sector": "industrial",
        "price_cents_kwh": 7.21,
        "price_year_ago": 6.42,
        "sales_gwh": 14869.6,
        "customers": 413553
      },
      {
        "sector": "transportation",
        "price_cents_kwh": 6.56,
        "price_year_ago": 3.76,
        "sales_gwh": 0.0,
        "customers": 2
      },
      {
        "sector": "other",
        "price_cents_kwh": 0.0,
        "price_year_ago": 0.0,
        "sales_gwh": 0.0,
        "customers": 0
      }
    ],
    "monthly": [
      {
        "period": "2026-08",
        "price_cents_kwh": 11.23,
        "sales_gwh": 54795.8
      },
      {
        "period": "2026-07",
        "price_cents_kwh": 10.91,
        "sales_gwh": 53555.7
      },
      {
        "period": "2026-06",
        "price_cents_kwh": 10.55,
        "sales_gwh": 47880.8
      },
      {
        "period": "2026-05",
        "price_cents_kwh": 10.05,
        "sales_gwh": 43180.1
      },
      {
        "period": "2026-04",
        "price_cents_kwh": 9.99,
        "sales_gwh": 40084.1
      },
      {
        "period": "2026-03",
        "price_cents_kwh": 9.9,
        "sales_gwh": 38862.5
      },
      {
        "period": "2026-02",
        "price_cents_kwh": 10.35,
        "sales_gwh": 37731.6
      },
      {
        "period": "2026-01",
        "price_cents_kwh": 10.46,
        "sales_gwh": 42658.7
      },
      {
        "period": "2025-12",
        "price_cents_kwh": 9.94,
        "sales_gwh": 40782.3
      },
      {
        "period": "2025-11",
        "price_cents_kwh": 9.47,
        "sales_gwh": 39842.3
      },
      {
        "period": "2025-10",
        "price_cents_kwh": 10.09,
        "sales_gwh": 45744.8
      },
      {
        "period": "2025-09",
        "price_cents_kwh": 10.38,
        "sales_gwh": 49032.2
      },
      {
        "period": "2025-08",
        "price_cents_kwh": 10.42,
        "sales_gwh": 53361.9
      },
      {
        "period": "2025-07",
        "price_cents_kwh": 10.36,
        "sales_gwh": 52605.7
      },
      {
        "period": "2025-06",
        "price_cents_kwh": 9.95,
        "sales_gwh": 47955.6
      },
      {
        "period": "2025-05",
        "price_cents_kwh": 9.87,
        "sales_gwh": 42648.1
      },
      {
        "period": "2025-04",
        "price_cents_kwh": 9.58,
        "sales_gwh": 38954.2
      },
      {
        "period": "2025-03",
        "price_cents_kwh": 9.62,
        "sales_gwh": 38583.0
      },
      {
        "period": "2025-02",
        "price_cents_kwh": 9.68,
        "sales_gwh": 40116.1
      },
      {
        "period": "2025-01",
        "price_cents_kwh": 9.88,
        "sales_gwh": 43634.4
      },
      {
        "period": "2024-12",
        "price_cents_kwh": 9.62,
        "sales_gwh": 38123.0
      },
      {
        "period": "2024-11",
        "price_cents_kwh": 9.5,
        "sales_gwh": 38226.6
      },
      {
        "period": "2024-10",
        "price_cents_kwh": 9.72,
        "sales_gwh": 44332.7
      },
      {
        "period": "2024-09",
        "price_cents_kwh": 10.1,
        "sales_gwh": 46250.9
      }
    ],
    "nation": {
      "period": "2026-08",
      "price_cents_kwh": 14.87
    },
    "annual": [
      {
        "period": "2025",
        "price_cents_kwh": 9.97,
        "sales_gwh": 533260.5,
        "customers": 14723690
      },
      {
        "period": "2024",
        "price_cents_kwh": 9.79,
        "sales_gwh": 505431.3,
        "customers": 14481051
      },
      {
        "period": "2023",
        "price_cents_kwh": 10.04,
        "sales_gwh": 492820.4,
        "customers": 14191104
      },
      {
        "period": "2022",
        "price_cents_kwh": 10.16,
        "sales_gwh": 475401.2,
        "customers": 13960246
      },
      {
        "period": "2021",
        "price_cents_kwh": 9.14,
        "sales_gwh": 435627.9,
        "customers": 13660929
      },
      {
        "period": "2020",
        "price_cents_kwh": 8.36,
        "sales_gwh": 426863.3,
        "customers": 13319015
      }
    ]
  },
  "emissions": {
    "latest_year": "2025",
    "co2_kt": 213766,
    "co2_lb_mwh": 783,
    "by_fuel": [
      {
        "fuel": "Natural Gas",
        "co2_kt": 138542
      },
      {
        "fuel": "Coal",
        "co2_kt": 74923
      },
      {
        "fuel": "Petroleum",
        "co2_kt": 301
      }
    ],
    "annual": [
      {
        "period": "2025",
        "co2_kt": 213766
      },
      {
        "period": "2024",
        "co2_kt": 211902
      },
      {
        "period": "2023",
        "co2_kt": 212769
      },
      {
        "period": "2022",
        "co2_kt": 213621
      },
      {
        "period": "2021",
        "co2_kt": 206175
      },
      {
        "period": "2020",
        "co2_kt": 202444
      }
    ]
  },
  "status": "READ",
  "as_of": [
    {
      "category": "EIA-861M",
      "period": "2026-08"
    },
    {
      "category": "EIA-861",
      "period": "2025"
    },
    {
      "category": "State Electricity Profiles",
      "period": "2025"
    }
  ],
  "build": "p1-20261106",
  "version": "2026-11-10",
  "terms_url": "https://mcp.l3r.io/terms",
  "docs_url": "https://l3r.io/mcp"
}
```

</details>

## `grid_demand_mix`

Use this when someone asks how much electricity a US grid region is using right now, its peak demand, or how much comes from gas, wind, solar, nuclear or coal. Hourly demand, day-ahead forecast, net generation and interchange for one balancing authority or region (EIA-930: the last 48 hours, local time), 7 daily summaries and generation by fuel over the newest 24 hours. Give ba (ERCO, PJM, MISO, CISO, TVA; regions TEX, CAL, US48) or a property (its BA from the nearest EIA-860 plant, an approximation said on the card). As of the index's daily refresh, not live. Status READ or NOT_HELD. Public-domain EIA data.

Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `ba` | string | no | One balancing authority or region code as EIA-930 prints it. |
| `city` | string | no |  |
| `county` | string | no | County name (with query, for a parcel number). |
| `property_key` | string | no | Or a PROP- key. |
| `query` | string | no | Or one address or parcel identifier. |
| `state` | string | no | Two-letter state (with query, for a parcel number). |
| `zip` | string | no |  |

Give `ba`, or `property_key` or `query`. With a property, the balancing authority is taken from the nearest EIA-860 plant that names one. This is an approximation, and the card says so.

### Statuses

| Status | Meaning |
|---|---|
| `READ` | Demand and mix returned. |
| `NOT_HELD` | No data held. |

### Response fields

- `balancing_authority`: `code` and `name`.
- `latest`: the newest hour's `demand_mwh`, `forecast_mwh`, `net_generation_mwh` and `interchange_mwh`.
- `hourly[]`, `daily[]` and `fuel_mix` (`window`, `hours` and `fuels[]`).
- `as_of[]` and `attribution`.

### Limits

The data is as of the index's daily refresh, not live. EIA-930 is public-domain data from the U.S. Energy Information Administration. Fuel shares are of net generation for the window.

### Examples

**A balancing authority**

ERCOT. The full JSON is long (48 hourly rows), so only the card is shown.

Call:

```json
{"name": "grid_demand_mix", "arguments": {"ba": "ERCO"}}
```

Card:

```markdown
### Grid demand and fuel mix: Electric Reliability Council of Texas, Inc. (ERCO)
**Newest hour 2026-11-08 23:00 (UTC-6):** demand 47,818 MWh, forecast 48,225 MWh, net generation 46,933 MWh, interchange -881 MWh
- Last 48 hours: peak 53,531 MWh at 2026-11-09 19:00 (UTC-6), low 42,681 MWh at 2026-11-09 04:00 (UTC-6)
- Daily demand: 2026-11-09 1,171 GWh (peak 53,531 MWh 19:00); 2026-11-08 1,152 GWh (peak 51,677 MWh 19:00); 2026-11-07 1,181 GWh (peak 53,525 MWh 19:00); 2026-11-06 1,232 GWh (peak 57,133 MWh 16:00)
- Generation by fuel, 24 hours to 2026-11-08 23:00 (UTC-6): natural gas 58%, coal 18%, wind 10%, nuclear 8%, solar 7%, hydro 0%

From Athena by L3R. Sources: U.S. Energy Information Administration (EIA): EIA-930 demand to 2026-11-11 05:00 UTC; EIA-930 by fuel to 2026-11-09 07:00 UTC.
```

## `grid_interchange`

Use this when someone asks how much electricity a US grid region is importing from or exporting to its neighbors. Hourly net interchange between one balancing authority and each neighbor (EIA-930): the newest hour, 24 hours per neighbor and 48 hours of the total (or one neighbor). Positive is net flow out to the neighbor. Give ba (e.g. PJM) or a property, and optionally neighbor. As of the index's daily refresh, not live. Status READ or NOT_HELD. Public-domain EIA data. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `ba` | string | no | One balancing authority code, e.g. PJM. |
| `city` | string | no |  |
| `county` | string | no | County name (with query, for a parcel number). |
| `neighbor` | string | no | Only this neighboring balancing authority, e.g. MISO. |
| `property_key` | string | no | Or a PROP- key. |
| `query` | string | no | Or one address or parcel identifier. |
| `state` | string | no | Two-letter state (with query, for a parcel number). |
| `zip` | string | no |  |

Give `ba`, or `property_key` or `query`, and optionally `neighbor`.

### Statuses

| Status | Meaning |
|---|---|
| `READ` | Interchange returned. |
| `NOT_HELD` | No data held. |

### Response fields

- `balancing_authority`: `code` and `name`.
- `neighbors[]`: each neighbor with `latest_mwh` and `last_24h_mwh`.
- `latest` and `hourly[]` for the total, or for the one neighbor asked for.
- `sign` says which way is positive.
- `as_of[]` and `attribution`.

### Limits

The data is as of the index's daily refresh, not live. EIA-930 is public-domain data from the U.S. Energy Information Administration.

### Examples

**A balancing authority**

ERCOT and its neighbors.

Call:

```json
{"name": "grid_interchange", "arguments": {"ba": "ERCO"}}
```

Card:

```markdown
### Grid interchange: Electric Reliability Council of Texas, Inc. (ERCO)
**Newest hour 2026-11-08 00:00 (UTC-6):** net interchange -833 MWh (positive: out to neighbors)
- Last 24 hours by neighbor: SWPP -7,709 MWh; CEN 56 MWh

From Athena by L3R. Sources: U.S. Energy Information Administration (EIA): EIA-930 interchange to 2026-11-09 04:00 UTC.
```

<details><summary>Full JSON</summary>

```json
{
  "attribution": [
    "From Athena by L3R (l3r.io)",
    "U.S. Energy Information Administration (EIA), EIA-930 Hourly Electric Grid Monitor, data to 2026-11-09T04 UTC (public domain)"
  ],
  "query_kind": "BA",
  "balancing_authority": {
    "code": "ERCO",
    "name": "Electric Reliability Council of Texas, Inc."
  },
  "neighbors": [
    {
      "neighbor": "SWPP",
      "name": "Southwest Power Pool",
      "latest_mwh": -814,
      "last_24h_mwh": -7709
    },
    {
      "neighbor": "CEN",
      "name": "Centro Nacional de Control de Energia",
      "latest_mwh": -19,
      "last_24h_mwh": 56
    }
  ],
  "latest": {
    "period": "2026-11-08T00-06",
    "interchange_mwh": -833
  },
  "hourly": [
    {
      "period": "2026-11-08T00-06",
      "interchange_mwh": -833
    },
    {
      "period": "2026-11-07T23-06",
      "interchange_mwh": -809
    },
    {
      "period": "2026-11-07T22-06",
      "interchange_mwh": -805
    },
    {
      "period": "2026-11-07T21-06",
      "interchange_mwh": -816
    },
    {
      "period": "2026-11-07T20-06",
      "interchange_mwh": -780
    },
    {
      "period": "2026-11-07T19-06",
      "interchange_mwh": -760
    },
    {
      "period": "2026-11-07T18-06",
      "interchange_mwh": -677
    },
    {
      "period": "2026-11-07T17-06",
      "interchange_mwh": -363
    },
    {
      "period": "2026-11-07T16-06",
      "interchange_mwh": -117
    },
    {
      "period": "2026-11-07T15-06",
      "interchange_mwh": 8
    },
    {
      "period": "2026-11-07T14-06",
      "interchange_mwh": 8
    },
    {
      "period": "2026-11-07T13-06",
      "interchange_mwh": 7
    },
    {
      "period": "2026-11-07T12-06",
      "interchange_mwh": 5
    },
    {
      "period": "2026-11-07T11-06",
      "interchange_mwh": 5
    },
    {
      "period": "2026-11-07T10-06",
      "interchange_mwh": 5
    },
    {
      "period": "2026-11-07T09-06",
      "interchange_mwh": -45
    },
    {
      "period": "2026-11-07T08-06",
      "interchange_mwh": -149
    },
    {
      "period": "2026-11-07T07-06",
      "interchange_mwh": -201
    },
    {
      "period": "2026-11-07T06-06",
      "interchange_mwh": -241
    },
    {
      "period": "2026-11-07T05-06",
      "interchange_mwh": -218
    },
    {
      "period": "2026-11-07T04-06",
      "interchange_mwh": -218
    },
    {
      "period": "2026-11-07T03-06",
      "interchange_mwh": -218
    },
    {
      "period": "2026-11-07T02-06",
      "interchange_mwh": -217
    },
    {
      "period": "2026-11-07T01-06",
      "interchange_mwh": -224
    },
    {
      "period": "2026-11-07T00-06",
      "interchange_mwh": -473
    },
    {
      "period": "2026-11-06T23-06",
      "interchange_mwh": -529
    },
    {
      "period": "2026-11-06T22-06",
      "interchange_mwh": -237
    },
    {
      "period": "2026-11-06T21-06",
      "interchange_mwh": -159
    },
    {
      "period": "2026-11-06T20-06",
      "interchange_mwh": -135
    },
    {
      "period": "2026-11-06T19-06",
      "interchange_mwh": -67
    },
    {
      "period": "2026-11-06T18-06",
      "interchange_mwh": -76
    },
    {
      "period": "2026-11-06T17-06",
      "interchange_mwh": 181
    },
    {
      "period": "2026-11-06T16-06",
      "interchange_mwh": 335
    },
    {
      "period": "2026-11-06T15-06",
      "interchange_mwh": 605
    },
    {
      "period": "2026-11-06T14-06",
      "interchange_mwh": 609
    },
    {
      "period": "2026-11-06T13-06",
      "interchange_mwh": 587
    },
    {
      "period": "2026-11-06T12-06",
      "interchange_mwh": 0
    },
    {
      "period": "2026-11-06T11-06",
      "interchange_mwh": -1
    },
    {
      "period": "2026-11-06T10-06",
      "interchange_mwh": -17
    },
    {
      "period": "2026-11-06T09-06",
      "interchange_mwh": -68
    },
    {
      "period": "2026-11-06T08-06",
      "interchange_mwh": -94
    },
    {
      "period": "2026-11-06T07-06",
      "interchange_mwh": -95
    },
    {
      "period": "2026-11-06T06-06",
      "interchange_mwh": -76
    },
    {
      "period": "2026-11-06T05-06",
      "interchange_mwh": -75
    },
    {
      "period": "2026-11-06T04-06",
      "interchange_mwh": -76
    },
    {
      "period": "2026-11-06T03-06",
      "interchange_mwh": -82
    },
    {
      "period": "2026-11-06T02-06",
      "interchange_mwh": -314
    },
    {
      "period": "2026-11-06T01-06",
      "interchange_mwh": -464
    }
  ],
  "sign": "positive: net flow out of the balancing authority to the neighbor; negative: into it (EIA-930)",
  "status": "READ",
  "as_of": [
    {
      "category": "EIA-930 interchange",
      "period": "2026-11-09T04"
    }
  ],
  "build": "p1-20261106",
  "version": "2026-11-10",
  "terms_url": "https://mcp.l3r.io/terms",
  "docs_url": "https://l3r.io/mcp"
}
```

</details>

## `coal_shipments`

Use this when someone asks where a US power plant gets its coal, where a mine ships it, or what coal costs to deliver. Coal received at one US power plant by mine, or shipped from one mine to plants (EIA coal receipts, 3 years; the newest year's 10 largest flows): tons, rank, mode, contract or spot, supplier company, heat, sulfur and delivered price where EIA does not withhold it. Give plant_id ('EIA 3470') or mine_id ('MSHA 4800732'). Mines show by MSHA id, state, county and basin. By plant it adds the rail lines at the plant (a record of track, not who hauls the coal) and EIA's average transport cost per flow (not the plant's contract). Contract rates and routing are not public.

Status READ or NOT_HELD. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `mine_id` | string | no | Or one MSHA mine id, e.g. `MSHA 4800732`. |
| `plant_id` | integer | no | One EIA plant id, e.g. `EIA 3470` or 3470. |

Give exactly one of `plant_id` or `mine_id`.

### Statuses

| Status | Meaning |
|---|---|
| `READ` | Shipments returned. |
| `NOT_HELD` | No data held. |

### Response fields

- `plant` or `mine`: the plant's `plant_id`, `name` and `state`, or the mine's MSHA ID, state, county and basin.
- `years[]`: for each of the last 3 years, `period`, `tons`, `n_shipments` and the largest `shipments`.
- For a plant, the railroads and rail lines serving it, and EIA's average transport rate for each coal flow where EIA publishes one.
- `as_of[]` and `attribution`.

### Limits

Mines are shown by MSHA ID, state, county and basin. A mine's name is shown only where it is a company's. Supplier names are companies. Public-domain EIA data, read from a daily index. The service does not call EIA per request.

### Examples

**Coal received at a plant**

W A Parish in Texas.

Call:

```json
{"name": "coal_shipments", "arguments": {"plant_id": "EIA 3470"}}
```

Card:

```markdown
### Coal shipments
**W A Parish** (EIA 3470, TX)
- Tons by year: 2025 7,749,861, 2024 7,699,688, 2023 6,620,137
- Largest flows, 2025:
  - MSHA 4800993 (WY, Powder River Basin): 3,629,646 tons, Subbituminous, rail, supplier COALSALES LLC
  - MSHA 4801200 (WY, Powder River Basin): 2,056,327 tons, Subbituminous, rail, supplier BUCKSKIN
  - MSHA 4801078 (WY, Powder River Basin): 1,449,254 tons, Subbituminous, rail, supplier BLUEGRASS COMMODITIES LP
  - MSHA 4800992 (WY, Powder River Basin): 507,188 tons, Subbituminous, rail, supplier NAVAJO TRANSITIONAL ENERGY CO., LLC
  - MSHA 4800732 (WY, Powder River Basin): 75,581 tons, Subbituminous, rail, supplier BLUEGRASS COMMODITIES LP

From Athena by L3R. Sources: U.S. Energy Information Administration (EIA): EIA-923 coal receipts to 2025.
```

<details><summary>Full JSON</summary>

```json
{
  "attribution": [
    "From Athena by L3R (l3r.io)",
    "U.S. Energy Information Administration (EIA), EIA-923 coal receipts by mine (coal shipments), data to 2025 (public domain)"
  ],
  "query_kind": "PLANT_ID",
  "plant": {
    "plant_id": "EIA 3470",
    "name": "W A Parish",
    "state": "TX"
  },
  "status": "READ",
  "years": [
    {
      "period": "2025",
      "tons": 7749861,
      "n_shipments": 6,
      "shipments": [
        {
          "tons": 3629646,
          "rank": "Subbituminous",
          "transport": "Rail",
          "contract": "Contract Purchase",
          "supplier": "COALSALES LLC",
          "heat_btu_lb": 8325,
          "sulfur_pct": 0.34,
          "mine": {
            "msha_id": "MSHA 4800993",
            "state": "WY",
            "county": "Campbell",
            "basin": "Powder River Basin"
          }
        },
        {
          "tons": 2056327,
          "rank": "Subbituminous",
          "transport": "Rail",
          "contract": "Contract Purchase",
          "supplier": "BUCKSKIN",
          "heat_btu_lb": 8248,
          "sulfur_pct": 0.32,
          "mine": {
            "msha_id": "MSHA 4801200",
            "state": "WY",
            "county": "Campbell",
            "basin": "Powder River Basin"
          }
        },
        {
          "tons": 1449254,
          "rank": "Subbituminous",
          "transport": "Rail",
          "contract": "Contract Purchase",
          "supplier": "BLUEGRASS COMMODITIES LP",
          "heat_btu_lb": 8372,
          "sulfur_pct": 0.35,
          "mine": {
            "msha_id": "MSHA 4801078",
            "state": "WY",
            "county": "Campbell",
            "basin": "Powder River Basin"
          }
        },
        {
          "tons": 507188,
          "rank": "Subbituminous",
          "transport": "Rail",
          "contract": "Contract Purchase",
          "supplier": "NAVAJO TRANSITIONAL ENERGY CO., LLC",
          "heat_btu_lb": 8536,
          "sulfur_pct": 0.43,
          "mine": {
            "msha_id": "MSHA 4800992",
            "state": "WY",
            "county": "Campbell",
            "basin": "Powder River Basin"
          }
        },
        {
          "tons": 75581,
          "rank": "Subbituminous",
          "transport": "Rail",
          "contract": "Contract Purchase",
          "supplier": "BLUEGRASS COMMODITIES LP",
          "heat_btu_lb": 8572,
          "sulfur_pct": 0.34,
          "mine": {
            "msha_id": "MSHA 4800732",
            "state": "WY",
            "county": "Campbell",
            "basin": "Powder River Basin"
          }
        },
        {
          "tons": 31865,
          "rank": "Subbituminous",
          "transport": "Rail",
          "contract": "Contract Purchase",
          "supplier": "COALSALES LLC",
          "heat_btu_lb": 9070,
          "sulfur_pct": 0.18,
          "mine": {
            "msha_id": "MSHA 4801353",
            "state": "WY",
            "county": "Campbell",
            "basin": "Powder River Basin"
          }
        }
      ]
    },
    {
      "period": "2024",
      "tons": 7699688,
      "n_shipments": 5
    },
    {
      "period": "2023",
      "tons": 6620137,
      "n_shipments": 4
    }
  ],
  "as_of": [
    {
      "category": "EIA-923 coal receipts",
      "period": "2025"
    }
  ],
  "build": "p1-20261106",
  "version": "2026-11-10",
  "terms_url": "https://mcp.l3r.io/terms",
  "docs_url": "https://l3r.io/mcp"
}
```

</details>

## `lookup_facility`

Use this when someone asks about a specific US power plant, data center, warehouse or distribution center, airport, port, water system, hospital, mine, dam or other facility.

One facility card for a US site in L3R's open data: a power plant, data center (the same record as data_center_projects project_id), airport, port, water system, school, hospital, mine, dam, EPA TRI or GHGRP facility, nuclear or hydro plant, petroleum refinery, terminal, LNG terminal ('Sabine Pass LNG'), spaceport, museum or library (IMLS), warehouse ('Walmart DC 6020'; an OSHA filing record: history, not a statement that it operates today), offshore wind lease, strategic campus, park or landmark, mining project, or a heritage site abroad.

Give facility_id as a card prints it ('EIA 3470', 'NRC 05000313', 'FERC P-1494', 'TCN T-74-TX-2752', 'TRI 98248RCCHR4519G'), or name with state; mines are never named, so ask by type with city and state. One per call; up to 3 candidates; no search or list. A card names the industrial site its records belong to, its industry, companies and property key. No owners, values or person names. Status MATCHED, AMBIGUOUS or UNMATCHED. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `city` | string | no | City or county (with name, optional). |
| `facility_id` | string | no | One facility id as a card prints it, e.g. `EIA 3470`, `HOU`, `FACILITY-...`, `OCS-A 0501`, an NCES id or an EIN. |
| `name` | string | no | Or the facility's name as the publisher prints it. |
| `state` | string | no | Two-letter state (with name). |

Give `facility_id`, or `name` with `state`.

### Statuses

| Status | Meaning |
|---|---|
| `MATCHED` | One facility found. |
| `AMBIGUOUS` | The name fits several. Up to 3 `candidates` with their places and IDs. Ask again with one `facility_id`. |
| `UNMATCHED` | Nothing found. |

### Response fields

`facility` has `name`, `category`, `facility_id`, `place`, `state`, and the fields that apply to its kind, such as `fuel`,
`mw`, `status`, `as_of`, `source` and `licence`. `candidates[]` and `n_candidates` come with `AMBIGUOUS`.

### Limits

One facility per call. Federal open data and official public records only. No owners, values or person names.

### Examples

**A power plant, by name and state**

Call:

```json
{"name": "lookup_facility", "arguments": {"name": "Hoover Dam", "state": "NV"}}
```

Card:

```markdown
### Hoover Dam (NV)
Power plant (EIA 154), Clark County, NV
- fuel: hydroelectric; 1,039 MW; operating; operated by U S Bureau of Reclamation
- Location: 36.01551, -114.73801

From Athena by L3R. Sources: U.S. Energy Information Administration, Form EIA-860 2025.

Rights, permits or ownership questions? Ask Athena, L3R's assistant → https://3drights.com
```

<details><summary>Full JSON</summary>

```json
{
  "query_kind": "NAME",
  "attribution": [
    "From Athena by L3R (l3r.io)",
    "U.S. Energy Information Administration, Form EIA-860 2025 (public domain)"
  ],
  "status": "MATCHED",
  "facility": {
    "name": "Hoover Dam (NV)",
    "category": "Power plant",
    "facility_id": "EIA 154",
    "place": "Clark County",
    "state": "NV",
    "source": "U.S. Energy Information Administration, Form EIA-860 2025",
    "licence": "public domain",
    "fuel": "hydroelectric",
    "mw": 1039.4,
    "status": "operating",
    "operator": "U S Bureau of Reclamation",
    "lat": 36.01551,
    "lon": -114.73801
  },
  "terms_url": "https://l3r.io/mcp/terms",
  "docs_url": "https://l3r.io/mcp"
}
```

</details>

**An airport, by code**

Call:

```json
{"name": "lookup_facility", "arguments": {"facility_id": "HOU"}}
```

Card:

```markdown
### William P Hobby
Airport (HOU), Harris County, TX
- commercial service
- Location: 29.6458, -95.27723

From Athena by L3R. Sources: FAA/BTS NTAD airports.

Rights, permits or ownership questions? Ask Athena, L3R's assistant → https://3drights.com
```

**A power plant, by EIA ID**

Call:

```json
{"name": "lookup_facility", "arguments": {"facility_id": "EIA 3470"}}
```

Card:

```markdown
### W A Parish
Power plant (EIA 3470), Fort Bend County, TX
- fuel: coal; 4,008 MW; operating; operated by NRG Texas Power LLC
- Location: 29.4828, -95.6311

From Athena by L3R. Sources: U.S. Energy Information Administration, Form EIA-860 2025.

Rights, permits or ownership questions? Ask Athena, L3R's assistant → https://3drights.com
```
## `coverage_for_county`

Use this when someone asks what L3R covers: which counties, states or cities, how many properties, or what to ask about a place. What L3R shows and how much, for one US county (county with state, or fips), a state (state alone) or the US (nothing): e.g. 'how many cities have zoning?', 'what do you cover in Texas?', 'how many properties do you have?'.

Status READ, NOT_FOUND or NOT_READ. about 'capabilities': what L3R carries; with query, the lists and tools answering a plain question; query 'lists': every list list_reference_data takes. about 'density' with a place: how density moves in a place whose own code or program L3R holds; alone it lists the places (San Francisco, New York City, Los Angeles, King County, Seattle, Collier County, Montgomery County, District of Columbia, New Jersey Highlands, New Jersey Pinelands, Central Pine Barrens (Long Island), Philadelphia, Chicago, Austin, Dallas). about 'guide' with city answers 'what can I ask about Dallas', 'what do you know about Dallas' or 'what info do you have on Dallas'. about 'changes': what was added since.

Counts and layer names only: no parcel, property or owner. Not shown here doesn't mean it doesn't exist; L3R may not display it publicly yet. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### What L3R carries

**Matches for 'Amazon warehouses':**
- list_reference_data(list="warehouses", state="TX"): warehouse counts (lots, CBP 4931, industrial REITs) and the distribution networks in OSHA filings: Amazon, FedEx, UPS, Walmart ...; US, state or county
- list_reference_data(list="logistics_sites", county="Solano", state="CA"): industrial or flex lots passing each logistics site test (interchange, airport, rail, flood), counts only; needs county with state, or state; built counties
- list_reference_data(list="drone_delivery", state="TX"): approved drone delivery operations (FAA reviews); US, state, operator or city
- company_footprint: one company's SEC filings, insider totals and the industrial sites naming it
```

Other questions to try: `UK grid queue`, `stablecoin reserves`, `transformer lead times`, `tax increment districts`, `heritage sites in Ireland`.

### Plain-language search

With `about` `capabilities` and a `query`, the answer is the lists and tools that answer a plain question, best match first, each with its required arguments, its coverage and an example call.

```json
{"name": "coverage_for_county", "arguments": {"about": "capabilities", "query": "Amazon warehouses"}}
```

```markdown
### What L3R carries

**Matches for 'Amazon warehouses':**
- list_reference_data(list="warehouses", state="TX"): warehouse counts (lots, CBP 4931, industrial REITs) and the distribution networks in OSHA filings: Amazon, FedEx, UPS, Walmart ...; US, state or county
- list_reference_data(list="logistics_sites", county="Solano", state="CA"): industrial or flex lots passing each logistics site test (interchange, airport, rail, flood), counts only; needs county with state, or state; built counties
- list_reference_data(list="drone_delivery", state="TX"): approved drone delivery operations (FAA reviews); US, state, operator or city
- company_footprint: one company's SEC filings, insider totals and the industrial sites naming it
```

Other questions to try: `UK grid queue`, `stablecoin reserves`, `transformer lead times`, `tax increment districts in Ohio`, `heritage sites in Ireland`.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `about` | string, one of `coverage`, `capabilities`, `density`, `guide`, `changes` | no | `capabilities`, `density`, `guide` (with city) or `changes` (default `coverage`). |
| `city` | string | no | With about `guide` or `density`: a city with its state. |
| `county` | string | no | County name, with state. |
| `fips` | string | no | Or the 5-digit county FIPS. |
| `property_key` | string | no | With about `density`: a PROP- key, for its place. |
| `query` | string | no | With about `capabilities`: a plain question, or `lists`. |
| `since` | string | no | With about `changes`: a release (v1.37), definitions version, date or time (default the last 2 days). |
| `state` | string | no | Two-letter state: with county, or alone for the state (nothing for the US). |

Give `county` with `state`, or `fips`. With `about`, `state` alone is a state summary, and no input is the US.

### Statuses

| Status | Meaning |
|---|---|
| `READ` | Coverage returned. |
| `NOT_FOUND` | No US county matches. |

### Response fields

- `county_fips`, `county` and `state`.
- `coverage`: `parcels`, `zoning` (with `layers[]` and `properties_shown`), `rules`, `overlays`, `data_centers`, `flood`, `wells` and `site_lots`, each with `held` and a count where one applies.
- `attribution`.

### Limits

"Not held" means L3R does not hold it yet, never that it does not exist. Every county also has FEMA National Risk Index tract ratings, Census figures and nearby infrastructure.

### Examples

**A county by name**

Call:

```json
{"name": "coverage_for_county", "arguments": {"county": "Loudoun", "state": "VA"}}
```

Card:

```markdown
### Coverage: Loudoun County, Virginia
_County FIPS 51107._

- **Parcels:** 132,520 properties keyed, with a location point
- **Base zoning:** shown for 132,521 properties (County Of Loudoun zoning map; Loudoun County Unincorporated Area zoning map)
- **District rules:** none quoted for a city here yet
- **Zoning overlays:** none held
- **Data center projects (official records):** 20
- **FEMA flood map (NFHL):** not held yet
- **Recorded water wells:** not held for this state
- **Site screen lots:** screened (shares of each lot)

_Not held means L3R does not hold it yet, never that it does not exist. Every county also has FEMA National Risk Index tract ratings, Census figures and nearby infrastructure._

From Athena by L3R.
```

Structured content:

```json
{
 "query_kind": "COUNTY",
 "attribution": [
  "From Athena by L3R (l3r.io)"
 ],
 "athena_url": null,
 "status": "READ",
 "county_fips": "51107",
 "county": "Loudoun County, Virginia",
 "state": "VA",
 "coverage": {
  "parcels": {
   "held": true,
   "count": 132520
  },
  "zoning": {
   "held": true,
   "properties_shown": 132521,
   "layers": [
    {
     "name": "County Of Loudoun zoning map"
    },
    {
     "name": "Loudoun County Unincorporated Area zoning map"
    }
   ],
   "count": 2
  },
  "rules": {
   "held": false
  },
  "overlays": {
   "held": false
  },
  "data_centers": {
   "held": true,
   "count": 20
  },
  "flood": {
   "held": false
  },
  "wells": {
   "held": false
  },
  "site_lots": {
   "held": true
  }
 },
 "terms_url": "https://mcp.l3r.io/terms",
 "docs_url": "https://l3r.io/mcp"
}
```

**A county by FIPS code**

Call:

```json
{"name": "coverage_for_county", "arguments": {"fips": "48245"}}
```

Card:

```markdown
### Coverage: Jefferson County, Texas
_County FIPS 48245._

- **Parcels:** 122,071 properties keyed, with a location point
- **Base zoning:** shown for 81,994 properties (City of Beaumont, TX own ArcGIS Server gis.beaumonttexas.gov zoning map; City of Port Arthur zoning map)
- **District rules:** none quoted for a city here yet
- **Zoning overlays:** none held
- **Data center projects (official records):** 0
- **FEMA flood map (NFHL):** not held yet
- **Recorded water wells:** not held for this state
- **Site screen lots:** screened (shares of each lot)

_Not held means L3R does not hold it yet, never that it does not exist. Every county also has FEMA National Risk Index tract ratings, Census figures and nearby infrastructure._

From Athena by L3R.
```

## `list_reference_data`

Use this when someone asks for a list or count from public data: ports, power plants, grid queues and power waits, warehouses, minerals, tax increment zones, nonprofits or economic indicators. A short ranked list or count from US and world public reference data, one list per call, named in `list`. Covers ports, shipping, rail, air and freight; power plants, grid queues and prices, equipment lead times; minerals and their facilities; warehouses, self storage, data centers; tax increment zones, city programs, nonprofits; economic, energy and farm series; elections; stablecoins and digital asset rules.

Each list's line and required arguments: coverage_for_county about 'capabilities' query 'lists' (with a plain question: the list that answers it). Never a property, parcel or owner. Status READ or NOT_HELD; the true count comes with the capped list. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Lists

Every list the server answers, 147 in all, from the `list` argument's own catalogue. Arguments not marked required are optional filters; each is described under Input.

| List | What it lists | Required arguments |
|---|---|---|
| `strategic_seaports` | Commercial strategic seaports (BTS NTAD) | none |
| `nri_tracts` | Census tracts ranked by a FEMA National Risk Index rating, overall or one hazard | none |
| `power_plants` | Operating power plants by MW (EIA-860M) with generation and capacity factor | state, or county/counties/metro |
| `highway_p3` | Toll and concession highway projects FHWA profiles | none |
| `shipyard_sites` | Shipyard sites ranked by nearest federal channel depth | county/counties/metro |
| `us_flag_fleet` | MARAD US-flag fleet, largest first | none |
| `port_vessel_traffic` | USACE principal ports by vessel-days stopped (AIS) | none |
| `port_commodities` | One port's imports or exports by HS chapter and partner country | port |
| `commodity_ports` | The US ports handling most of one HS commodity | commodity |
| `port_routes` | One port's AIS calls by vessel type and next/previous ports | port |
| `renewables_by_country` | Renewables share of generation, US and ten countries (EIA) | none |
| `renewables_finance_by_country` | IRENA public renewables finance by recipient country | none |
| `offshore_wind_leases` | BOEM offshore wind leases with lessee, acres and COP notices | none |
| `private_schools` | A city's or county's private schools (NCES PSS) | city or county with state |
| `mining_projects` | The mining projects in the news: official NEPA and FAST-41 status | none |
| `fast41_mining_projects` | Permitting Council FAST-41 mining projects and milestones | none |
| `critical_minerals` | The USGS 2025 List of Critical Minerals | none |
| `housing_vs_grid` | Housing permits per 1,000 homes beside grid peak and planned supply | none |
| `curtailment_areas` | Negative-price hours and curtailment (ERCOT, NYISO, CAISO) | none |
| `planned_grid` | Planned additions and retirements by year, queues, new reactors (EIA-860M) | none |
| `strategic_campuses` | CHIPS fabs, AI campuses, defense plants, labs, shipyards; abroad with country | none |
| `upcoming_elections` | The next scheduled elections and seats on the ballot | none |
| `vessel` | One commercial ship's US port calls and routes | vessel |
| `data_center_density` | Data center MW per acre and watts per sq ft from records | none |
| `data_center_withdrawals` | Denied, withdrawn or voided data center projects by year | none |
| `border_crossing` | Inbound trucks, trains and people at one land port (BTS) | port |
| `rail_service` | One Class I railroad's weekly speed, dwell and cars (STB EP 724) | railroad |
| `port_teu` | One container port's TEUs, month against a year before | port |
| `air_routes` | One airport's passengers, freight and top routes (BTS T-100) | airport |
| `airline` | One US airline's quarterly finances and fleet (BTS Form 41) | carrier |
| `basis_spreads` | Node minus hub price spreads (ERCOT counties, other ISO zones) | none |
| `da_rt_spreads` | Day-ahead minus real-time prices at hubs and zones | none |
| `interchange_drops` | Unusual drops in power flows between balancing authorities (EIA-930) | none |
| `grid_tightness` | ERCOT reserve tightness, outages and demand forecast misses | none |
| `reactor_status` | NRC daily power reactor status, units below 100% first | none |
| `refinery_events` | Release reports at refineries, last N days | none |
| `plant_upsets` | Every TCEQ release report in Texas and NRC refinery reports | none |
| `petroleum_weekly` | EIA weekly crude, gasoline, distillate stocks and refinery runs | none |
| `gas_storage` | EIA weekly natural gas storage by region | none |
| `degree_days` | NOAA weekly heating and cooling degree days | none |
| `river_freight` | Mississippi and Ohio river levels and grain barge tons | none |
| `rail_carloads` | Weekly carloads by commodity, all six Class I railroads | none |
| `grid_disturbances` | DOE-417 grid outages and incidents | none |
| `nuclear_events` | Reactor trips, shutdowns and restarts (NRC) | none |
| `pipeline_incidents` | Pipeline release reports and PHMSA incidents | none |
| `water_levels` | River, Great Lakes, port and reservoir levels against normal | none |
| `disruptions` | This week's refinery, reactor, grid, pipeline, low water and FEMA reports | state or region |
| `choke_check` | One port corridor or the Panama Canal against a year ago | port |
| `rates_liquidity` | Treasury yields, spreads, TGA, reverse repo, reserves, auctions | none |
| `macro` | GDP, CPI, jobless claims, retail sales, housing starts | none |
| `commodities` | CFTC positioning, WASDE stocks, crop condition, drought | none |
| `fiscal` | Federal debt, deficit, interest expense, foreign holders | none |
| `company_signals` | One company's SEC filings, 8-K items and insider totals | company |
| `prices` | Fed funds, prime, TIPS breakevens, dollar indexes | none |
| `credit` | Corporate bond yields and spreads, Empire State survey | none |
| `people` | Population, unemployment claims, Medicaid, federal workers | none |
| `bls` | BLS jobs, unemployment, CPI items, average prices, PPI | none |
| `energy_outlook` | EIA Short-Term Energy Outlook headline series | none |
| `minerals` | US mineral production, imports, net import reliance (USGS MCS) | none |
| `ag_grain` | Cash grain bids, barge and rail freight, export inspections | none |
| `ag_livestock` | Slaughter, feeder cattle auctions, hogs | none |
| `ag_dairy_poultry` | Dairy, egg and poultry prices and stocks | none |
| `ag_specialty` | Cotton, tobacco, potato and onion prices | none |
| `ag_inputs_retail` | Ethanol, feed, fertilizer, hay, grocery feature prices | none |
| `industry` | BEA value added by industry; one industry's inputs | none |
| `global` | World Bank and EIA figures for the largest economies or one country | none |
| `debt` | Consumer credit, money stock, receipts and outlays, reserves | none |
| `canal` | Panama Canal lake level, drafts, transits, slots | none |
| `drug_establishments` | FDA-registered drug establishments | none |
| `import_refusals` | FDA import refusals by country and industry | none |
| `clean_energy_investments` | DOE announced clean energy investments: company, place, dollars, jobs | none |
| `place_pulse` | One city's or county's sectioned pulse | city or county |
| `mineral_imports` | Critical mineral imports by HS code, origin and port | none |
| `metals_monthly` | USGS monthly iron ore and aluminum | none |
| `material_flow` | One material's sites, mines, freight and imports | commodity |
| `metals_pulse` | Metals sectors: mine hours, carloads, releases, imports | none |
| `warn_notices` | State WARN layoff and closure notices | state or city |
| `great_lakes_cargo` | Great Lakes ore, coal, stone and grain; Soo Locks, Seaway | none |
| `dc_site_finder` | One county's lots passing each data center site test, counts only | county with state |
| `logistics_sites` | Industrial or flex lots passing each logistics site test (interchange, airport, rail, flood), counts only | county with state, or state |
| `power_wait` | How long large loads wait for utility power: stated waits, tariffs, stages, upgrade costs | none |
| `equipment_wait` | Transformer, turbine, switchgear lead times; makers' backlogs and plants | none |
| `ski_areas` | Ski areas with operator, Forest Service permits, Vail figures | none |
| `resort_towns` | Resort towns' lodging and sales tax, seasonal homes, STRs | none |
| `self_storage` | Self storage counts: lots, establishments, REIT tables | none |
| `warehouses` | Warehouse counts (lots, CBP 4931, industrial REITs) and the distribution networks in OSHA filings: Amazon, FedEx, UPS, Walmart ... | none |
| `water_freight` | US waterway tonnage by month | none |
| `air_cargo` | An airport's freight and mail by month | none |
| `vessel_entrances` | CBP weekly vessel entrances and clearances | none |
| `abandoned_rail` | STB abandonment filings and former rail lines | none |
| `drone_delivery` | Approved drone delivery operations (FAA reviews) | none |
| `city_programs` | City programs compared by type (TIF, facade grants, ADU ...) | none |
| `tax_increment_zones` | Tax increment (TIF) districts from each state's own list, with years and values | none |
| `reuse_incentives` | Adaptive reuse and historic incentives compared: federal, state, city | none |
| `drone_zoning` | Held zoning code sections on drone delivery hubs, vertiports and heliports, cited | state |
| `drone_laws` | State drone statutes (preemption, state rules) and local drone ordinances | state |
| `drone_networks` | Distribution centers, chain stores, pharmacies, hospitals and FAA drone reviews in a county | county with state |
| `vertiports` | FAA heliport and vertiport records, FAA vertiport guidance and state AAM plans | none |
| `drone_world` | Drone operator approvals from regulators' registers and official delivery volumes | none |
| `world_minerals` | World mine production and reserves by country (USGS, IEA) | none |
| `mineral_facilities` | Mines, refineries, smelters and plants worldwide with operators | none |
| `mineral_chain` | Lithium, graphite or battery supply chain in the US | commodity |
| `spruce_pine` | Spruce Pine high-purity quartz district: permits, mines, Helene | none |
| `grid_connections` | UK, Australia and Canada grid connection queues and pipelines | country |
| `national_power_stations` | Power stations from the UK, Australia or Canada national lists | country |
| `world_ports` | Ports ranked by official throughput (Eurostat, DfT, NGA WPI) | none |
| `nonprofits` | Tax-exempt organizations by revenue (IRS) | state (city or county optional) |
| `stablecoin_reserves` | Stablecoin issuers' reserves and token supply from filings and assured reports | none |
| `payment_systems` | FedACH volumes and the CPMI Red Book payment systems | none |
| `digital_asset_rules` | GENIUS Act, Federal Register rules, MiCA dates, FCA made rules and MAS papers | none |
| `digital_asset_licensees` | OCC trust banks, MiCA CASPs and e-money token issuers | none |
| `tokenized_treasuries` | Tokenized Treasury and money market funds: net assets, holdings, Form D amounts, tokens per chain (SEC filings) | none |
| `settlement_networks` | Institutional settlement networks: launch, named institutions, stated volumes (operators' and central banks' pages) | none |
| `tokenized_deposits` | Bank deposit tokens: bank, launch, ledger, currencies, stated volumes (banks' and central banks' pages) | none |
| `stablecoin_flows` | Stablecoin mint and burn by day and week, issuer-address flows, large transfers, read from the public chains | none |
| `trump_linked_crypto` | Crypto of World Liberty Financial (USD1, WLFI), Trump Media, American Bitcoin, AI Financial and $TRUMP/$MELANIA: filings, ledgers | none |
| `stablecoin_freezes` | Stablecoin freeze, blacklist and seizure events from the token contracts: token, chain, date, tx, address | none |
| `crypto_enforcement` | Enforcement actions on crypto firms: SEC, CFTC, FinCEN; firms, date, amount, link (persons not named) | none |
| `crypto_licences` | Crypto licenses by jurisdiction, entity, MiCA service or status, with GLEIF parents and linked stablecoins | none |
| `crypto_policy_timeline` | Dated crypto acts: executive orders, GENIUS Act, SEC dismissals, pardons, linked filings (kind, year) | none |
| `official_disclosures` | Officials' OGE 278e and 278-T financial disclosures (official, year, category, subset crypto) | none |
| `trump_family_stakes` | DJT and ABTC stakes of the President, his trust, sons and officials over time; crypto collateral, WLFI deals, insider moves | none |
| `market_infrastructure_tokenization` | DTCC tokenization records from SEC and Federal Register: relief, rule filings, pilots, comments (entity, type, year) | none |
| `heritage_sites` | Heritage register sites by country, region, town or type, highest protection first | country |
| `subdivisions` | One county's subdivisions and master-planned communities by parcels (appraisal roll) | county with state |
| `digital_bonds` | Blockchain bonds as bare facts: issuer, amount, dates, platform, term (World Bank) | none |
| `aml_lists` | FATF grey and black lists, EU AML and tax lists, FinCEN 311: members with dates added and removed | none |
| `development_groups` | World Bank income groups since FY1989, HIPC, FCV, IDA, OECD DAC ODA recipients, UN LDC, LLDC, SIDS | none |
| `air_cargo_lanes` | Air cargo by carrier, airport and airport pair (BTS T-100); a shipper's contracted airlines quoted from SEC filings | none |
| `freight_flows` | FAF5 freight tons and value by state or FAF zone: modes, commodities, top lanes, 2050 forecast | state or metro |
| `motor_carriers` | FMCSA motor carriers and private fleets by power units, drivers and cargo classes | none |
| `nuclear_projects` | Nuclear plants and projects in Russia and abroad as Rosatom's annual report names them, with stage, units and dated events | none |
| `dams` | US dams (USACE NID) with the total and NID date; by state, purpose or hazard, largest storage first | none |
| `reservoir_storage` | Reclamation reservoirs, or a state's: storage now against the storage the NID states | none |
| `hydro_generation` | Hydroelectric generation by year (EIA-923) for the US or a state, and the largest plants | none |
| `dam_removals` | Dam removals by state or year (American Rivers Dam Removal Database, CC BY 4.0) | none |
| `water_agreements` | Colorado River operating guidelines and shortage condition, as Reclamation states them | none |
| `desalination_plants` | Desalination plants from official records: capacity, technology, status, buyer | country |
| `institutions` | Advisers, private fund advisers by fund type, broker-dealers, primary dealers, 13F filers, by AUM (SEC Form ADV, NY Fed) | none |
| `fund_holdings_13f` | A 13F filer's holdings by quarter with changes, or an issuer's largest holders (SEC 13F) | entity or issuer |
| `private_offerings` | Form D private offerings: amount sold, investors, fund type (SEC) | none |
| `beneficial_owners` | An issuer's insiders and 5% holders from Forms 3, 4, 5 and Schedules 13D/G (SEC) | entity |
| `entity_profile` | One legal entity: LEI, CIK, CRD, GLEIF parents, ADV, 13F, Form D, licenses, owners | entity |
| `sanctions_screening` | Screen a name, LEI, IMO or crypto address against the UK, EU and OFAC sanctions lists | query |
| `financial_enforcement` | FinCEN and OFAC enforcement actions on firms: date, kind, amount | none |
| `jurisdiction_risk` | A country's FATF grey or black list status, FATF ratings and VASP licensing | country |
| `quantum_readiness` | Post-quantum TLS by bank, crypto firm, county, city and federal site (L3R's handshake test); coins with keys on chain; federal PQC dates | none |

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `list` | string, one of the names listed above | yes | One list name. See [Lists](#lists) for each list and its required arguments. |
| `agency` | string | no |  |
| `airport` | string | no |  |
| `as_of` | string | no |  |
| `balancing_authority` | string | no | Planned_grid, reactor_status: a balancing authority, e.g. ERCOT, PJM. |
| `campus_type` | string | no |  |
| `carrier` | string | no |  |
| `category` | string | no |  |
| `chain` | string | no |  |
| `city` | string | no |  |
| `commodity` | string | no |  |
| `company` | string | no |  |
| `counties` | array of strings, at most 25 | no | Power_plants, planned_grid: several counties, with state. |
| `country` | string | no |  |
| `county` | string | no |  |
| `days` | integer, 1 to 730 | no | Event lists: the last N days. |
| `entity` | string | no | A firm's name, LEI, CIK or CRD. |
| `equipment` | string | no |  |
| `facility_type` | string | no |  |
| `flow` | string | no |  |
| `fuel` | string | no |  |
| `hazard` | string | no |  |
| `issuer` | string | no | Fund_holdings_13f: an issuer's name or CUSIP. |
| `kind` | string | no |  |
| `limit` | integer, 1 to 50 | no | Rows (default 10). |
| `max_airport_mi` | number, 0 to 50 | no | Logistics_sites: miles to an airport. |
| `max_interchange_mi` | number, 0 to 25 | no | Logistics_sites: miles to an interchange. |
| `max_line_mi` | number, 0 to 25 | no | Dc_site_finder: miles to that line. |
| `max_rail_mi` | number, 0 to 10 | no | Logistics_sites: miles to rail. |
| `measure` | string, one of `goods`, `containers` | no | World_ports: rank by goods or containers. |
| `metro` | string | no |  |
| `min_acres` | number, 5 to 5000 | no | Dc_site_finder, logistics_sites: lot size test, acres. |
| `min_amount_usd` | number | no | Private_offerings: at least this sold. |
| `min_aum_usd` | number | no | Institutions: at least this AUM in USD. |
| `min_capacity_m3_day` | number | no | Desalination_plants: least m³ a day. |
| `min_channel_depth_ft` | integer, 5 to 80 | no | Shipyard_sites: channel depth test, ft. |
| `min_kv` | integer | no | Dc_site_finder: line voltage test, kV. |
| `month` | string | no |  |
| `ntee` | string | no |  |
| `operator` | string | no |  |
| `page` | integer, 1 to 20 | no | The page, 1 first. |
| `port` | string | no |  |
| `program_type` | string | no |  |
| `quarter` | string | no | Fund_holdings_13f: e.g. 2026Q2. |
| `query` | string | no | Heritage_sites: a site's name, e.g. `Versailles`; sanctions_screening: a name, LEI, IMO number or address. |
| `railroad` | string | no |  |
| `regime` | string | no |  |
| `region` | string | no |  |
| `service` | string | no | Crypto_licences: a MiCA service, e.g. `custody`. |
| `sort` | string | no |  |
| `state` | string | no |  |
| `status` | string | no |  |
| `subset` | string | no |  |
| `technology` | string | no |  |
| `token` | string | no |  |
| `type` | string | no |  |
| `utility` | string | no |  |
| `vessel` | string | no | One ship's exact name or IMO number, e.g. `IMO 9351062`. |
| `vessel_type` | string | no |  |
| `window_days` | integer | no | Basis_spreads, da_rt_spreads: the last 30 (default) or 90 days. |
| `year` | string | no |  |

### Statuses

| Status | Meaning |
|---|---|
| `READ` | List returned, with the true count beside the capped list. |
| `NOT_HELD` | No data held for this list. |

### Response fields

- `list`, `state`, and `hazard` or `fuel` as given.
- `items[]`, each with `rank` and the list's own fields (for power plants: `plant_id`, `name`, `county`, `fuel`, `mw` and `operator`).
- `total`, `limit`, `as_of`, `source` and `attribution`.

### Limits

Lists come only from public reference layers credited to their federal publisher. Parcels, properties and owners are never listed: property data stays one address per call.

### Examples

**Strategic seaports in a state**

Call:

```json
{"name": "list_reference_data", "arguments": {"list": "strategic_seaports", "state": "CA"}}
```

Card:

```markdown
### Commercial strategic seaports: CA
_3 listed (BTS National Transportation Atlas)._

1. Long Beach, CA
2. Oakland, CA
3. San Diego, CA

From Athena by L3R. Sources: BTS National Transportation Atlas (U.S. Government work).
```

**Power plants by fuel**

Call:

```json
{"name": "list_reference_data", "arguments": {"list": "power_plants", "state": "TX", "fuel": "nuclear"}}
```

Card:

```markdown
### Operating power plants (nuclear): TX
_2, largest first; EIA generator inventory 2026-08._

1. South Texas Project (EIA 6251): nuclear, 2,709 MW, Matagorda County, operated by STP Nuclear Operating Co
2. Comanche Peak (EIA 6145): nuclear, 2,430 MW, Somervell County, operated by Luminant Generation Company LLC

From Athena by L3R. Sources: U.S. Energy Information Administration (public domain).
```

Structured content:

```json
{
 "status": "READ",
 "list": "power_plants",
 "state": "TX",
 "fuel": "nuclear",
 "items": [
  {
   "rank": 1,
   "plant_id": "EIA 6251",
   "name": "South Texas Project",
   "county": "Matagorda",
   "fuel": "Nuclear",
   "mw": 2708.6,
   "operator": "STP Nuclear Operating Co"
  },
  {
   "rank": 2,
   "plant_id": "EIA 6145",
   "name": "Comanche Peak",
   "county": "Somervell",
   "fuel": "Nuclear",
   "mw": 2430.0,
   "operator": "Luminant Generation Company LLC"
  }
 ],
 "total": 2,
 "limit": 10,
 "as_of": "2026-08",
 "source": "U.S. Energy Information Administration (EIA), EIA-860M generator inventory (public domain)",
 "attribution": [
  "From Athena by L3R (l3r.io)",
  "U.S. Energy Information Administration (EIA), EIA-860M generator inventory (public domain)"
 ],
 "query_kind": "LIST",
 "athena_url": null,
 "terms_url": "https://mcp.l3r.io/terms",
 "docs_url": "https://l3r.io/mcp"
}
```

## `show_property_map`

Use this when someone asks to see a map of a US property. Only when the person explicitly asks to see a map: one property's map picture, its lot outlined among nearby lots, buildings and streets, with zoning, historic districts, landmarks, water and wells where shown. Never unprompted, and never because a card has a 'Map:' link. Give one PROP- key. Returns the image with its credit and link, or 'No map for this property' with the reason. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `property_key` | string | yes | One PROP- key. |

### Statuses

| Status | Meaning |
|---|---|
| `MAP` | An image block (PNG) and a text block with the map's source credit and link. |
| `NO_MAP` | Text only, with the reason (for example, too few open layers to draw). |
| `BUSY` | The map is still drawing; the text gives the map link to open later. |

### Response fields

- `status`, `property_key`, `map_url`, `credit` and `reason`. The image itself is in the content, never in the structured result.

### Limits

One property per call, under the same per-caller limits as every tool. Maps draw only layers whose publishers allow it, each credited on the image. No owner, address or person name is ever drawn.

---

## `city_hall_for_place`

Use this when someone asks what is happening at city hall: upcoming council or planning meetings, recent land-use decisions, who decides, or a city's budget and spending. What is happening at city hall for a US city or a property's city: council, planning and zoning board meetings in the next 30 days with their land-use items, decisions of the last 90 days with action and tally, who decides what (from the city's code or charter), and the budget.

Give city with state, or a property to flag hearings near it first. topic searches the city's land-use items back to 2010 and the wider council record (a file number finds its item), at most 10; member gives how a council member voted; ask answers one aggregate question (matter_history: one matter's path); when or from_date/to_date limit the span.

Covered: Austin, Chicago, Dallas, Houston, Los Angeles, New York City and San Francisco, and 301 smaller cities read from their own websites: West Lake Hills TX, Alamo Heights TX, Wimberley TX, Marble Falls TX, Horseshoe Bay TX, Highland Park TX, University Park TX, Grand Haven MI, Spring Lake Township MI, Spring Lake MI, Telluride CO, Philadelphia PA, Boston MA, Miami FL, Denver CO, Addison TX, Cedar Hill TX, Coppell TX, DeSoto TX, Farmers Branch TX, Glenn Heights TX, Grand Prairie TX, Grapevine TX, Ovilla TX, and 277 more in AL (1), AZ (2), CA (42), CT (65), FL (7), GA (3), IL (6), KY (1), MD (2), MN (1), MO (1), NC (2), NH (1), NJ (1), NM (1), NV (2), NY (1), OH (3), OK (1), OR (1), PA (1), TN (76), TX (47), VA (1), WA (4) and WI (4) (give the city with its state); any other city answers NOT_COVERED with the cities covered.

Budget section (totals, departments, actuals, capital projects) for Austin TX, Dallas TX, Houston TX, Los Angeles CA, New York City NY, San Francisco CA, Chicago IL, Seattle WA, West Lake Hills TX, Wimberley TX, Marble Falls TX, Alamo Heights TX, Highland Park TX, University Park TX, Horseshoe Bay TX, Addison TX, Alcoa TN, Anne Arundel County MD, Ansonia CT, Atlanta GA, Baltimore MD, Bartlett TN, Baton Rouge LA, Beacon Falls CT, and 120 more in CA (26), CO (2), CT (32), FL (1), GA (1), IA (1), IL (1), IN (1), KY (1), MA (3), MD (1), MI (3), NC (1), NV (1), OH (1), OK (1), OR (1), PA (1), TN (16), TX (24) and VA (1); ask budget (or topic 'police budget'), capital_projects or budget_compare, e.g. 'how much does Dallas spend on police?' (Anne Arundel County, Baton Rouge, Bloomington, Cambridge, Dedham, Fort Collins, Johnston, Macoupin County, Mesquite, Montgomery County, Norfolk: budget questions only).

The card says as of when. Each item links to the city's own page. Officials only: no applicant, owner, attorney or speaker is named. Parks spending beside park ratings and air: livability_for_place. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `ask` | string, one of `member_record`, `split_votes`, `top_vendors`, `totals`, `meeting_detail`, `matter_history`, `budget`, `capital_projects`, `budget_compare`, `city_owned`, `programs` | no | With city: member_record (with member), split_votes, top_vendors (ceilings, not payments), totals, meeting_detail (3 a day), matter_history (SF), budget, capital_projects, city_owned, programs (one not listed was not read, never `the city has none`) or budget_compare (fiscal years named, never averaged; crime beside, not cause and effect). |
| `body` | string | no | With ask meeting_detail and date: e.g. `City Council`. |
| `city` | string | no | A city with its state, e.g. `Austin, TX`. |
| `compare_city` | string | no | With ask budget_compare: the second city with its state. |
| `county` | string | no | County (for a parcel number). |
| `date` | string | no | With ask meeting_detail: YYYY-MM-DD. |
| `from_date` | string | no | First day, YYYY-MM-DD. |
| `meeting` | string | no | With ask meeting_detail: a meeting id from the card. |
| `member` | string | no | With city: a council member's name, for how that member voted (topic narrows it). |
| `part` | integer | no | The next part of a long answer the card says has more (default 1). |
| `property_key` | string | no | Or a PROP- key: its city, items near it flagged. |
| `query` | string | no | Or one address or parcel identifier. |
| `state` | string | no | Two-letter state. |
| `to_date` | string | no | Last day, YYYY-MM-DD. |
| `topic` | string | no | With city: one topic, e.g. `rezoning 2012-2015`, `short-term rentals`, `police contracts` or a file number. |
| `when` | string, one of `today`, `tomorrow`, `this week`, `next week`, `last week`, `this month`, `next month`, `last month` | no | Only that span (default: the next 30 days and the last 90). |
| `years` | string | no | With ask: a year or span, e.g. `2023-2025`. |
| `zip` | string | no |  |

`ask` is one of `member_record`, `split_votes`, `top_vendors`, `totals`, `meeting_detail`, `matter_history` (San Francisco), `budget` or `capital_projects`. At most 10 rows, each with its source and date range.

### Statuses

| Status | Meaning |
|---|---|
| `READ` | The card for the city. |
| `NOT_COVERED` | The city is not held. The answer lists the covered cities. |

### Limits

- Covered now: Austin, Chicago, Dallas, Houston, LA, NYC and SF, plus smaller cities read from their own websites: Alamo Heights, Highland Park, Horseshoe Bay, Marble Falls, University Park, West Lake Hills and Wimberley in Texas, and Spring Lake and Spring Lake Township in Michigan.
- Houston, Dallas, Charlotte and Harris County council records are read from the cities' own sites; El Paso gives meeting dates only. LA comes from council files held by L3R.
- Economic development is its own item class: Chapter 380, development and TIRZ agreements, term sheets and arenas, e.g. topic `Mavericks arena`. Texas TIRZ zones are listed with them.
- A file number as `topic`, e.g. `26-3648A`, finds that item.
- Budgets (`ask` `budget`, or `topic` `budget`): totals, General Fund spending by department and named capital projects by fiscal year, each cited to the city's own document, page or dataset. Held for Austin, Dallas, Houston, LA, NYC, SF, Chicago and Seattle, and for the smaller cities (West Lake Hills, Wimberley, Marble Falls, Horseshoe Bay, Highland Park, University Park, Alamo Heights, Spring Lake and Spring Lake Township). Other places say none is held. For San Antonio, the budget lines add what CPS Energy and SAWS pay the city.
- Dallas publishes no votes, so its vote questions say so.
- Each item links the city's own meeting or record page. The card says as of when, and notes when a city's record has not been read lately.
- Officials may be named. Applicants, owners, attorneys and speakers never are.

---

## `projects_for_property`

Use this when someone asks about permits, planning applications, variances or hearings for a US address, or what is proposed there. The planning and entitlement applications at a US property and where each is in review: case number, type, the city's own status word, dates, next hearing and the city's page; at most 5 active cases, then a count and recent decisions. Covered: San Francisco, New York City, Austin, Chicago and Dallas; elsewhere it says the city is not covered. In San Francisco, record gives a project's approval path. Applicants and owners are never named.

A park's lots also list its parks capital projects; parks alone gives a city's (NYC, Seattle, Dallas, Chicago, San Francisco, Austin). Budgets are not shown. A NYCHA lot also shows its development and NYCHA's plans naming it; nycha alone gives a borough's developments. Outside NYC a HUD public housing lot shows its development; public_housing alone gives a city's or housing authority's developments. Give area alone for a development area's projects with their specs (22 cities, e.g. 'Rainey Street, Austin'; New York City: Billionaires' Row (57th Street corridor), Hudson Yards, Flatiron Building); a town with a capital plan held lists its capital projects on the property's street.

Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `area` | string | no | Alone: one development area with its city, e.g. `Rainey Street, Austin`, `Brickell, Miami` or `Lady Bird Lake, Austin`. |
| `city` | string | no |  |
| `county` | string | no | County (for a parcel number). |
| `nycha` | string | no | Alone: an NYC borough, `New York City` or a NYCHA development's name. |
| `page` | integer | no | With area, parks, nycha or public_housing: the page. |
| `parks` | string | no | Alone: a city (NYC or a borough, Seattle, Dallas, Chicago, San Francisco, Austin): its active parks projects. |
| `property_key` | string | no | A PROP- key from lookup_property. |
| `public_housing` | string | no | Alone: a city with its state or a housing authority (name or code): its HUD public housing. |
| `query` | string | no | Or one address or parcel identifier. |
| `record` | string | no | San Francisco: a planning record number (e.g. 2025-011405PRJ) for its approval path. |
| `sort` | string, one of `recent`, `tallest` | no | With an area: `recent` (default) or `tallest`. |
| `state` | string | no | Two-letter state (for a parcel number). |
| `zip` | string | no |  |

Give a property, or one of `area`, `parks` or `nycha`.

### Statuses

| Status | Meaning |
|---|---|
| `MATCHED` | A property, with its cases. |
| `READ`, `OK` | An `area`, or a `parks` or `nycha` list. |
| `LOCATION_ONLY` | The address was not matched to a property. |

### Limits

- Cases: SF (Planning records, DBI permits in plan review), NYC (City Council land use applications), Austin (zoning, site plan and subdivision), Chicago (zoning reclassifications) and Dallas (cases on posted agendas). Other cities say so.
- At most 5 active cases, then a count and a short recently decided list.
- Development areas: Austin (the eight Lady Bird Lake areas, including Rainey Street) and NYC (Billionaires' Row, Hudson Yards, Flatiron Building).
- `parks`: NYC and its boroughs, Seattle, Dallas, Chicago, SF and Austin. Budgets are not shown.
- NYCHA: a NYCHA lot shows its development and the plans and reports naming it. `nycha` lists a borough's developments, ten a page, with borough income, Section 8 and repair totals.
- Highland Park and University Park, TX: the card lists the town's capital projects on the property's street.
- Applicants and owners are never shown. Each case links the city's own record or meeting page.

---

## `municipal_for_property`

Use this when someone asks which city or county governs an address, who represents it, which codes apply or which offices to contact. The city or county that governs one US property (property_key, or an address or parcel identifier): its form of government and governing body, the council district and its member where held (officials only), the zoning code with its date, base district and overlays (named only), the adopted building code edition, who decides land-use cases with code sections, the city's own planning, permit and meetings pages (never guessed), and the school and special districts Census counts. Not shown means L3R does not display it publicly yet, never that it does not exist.

Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `city` | string | no |  |
| `county` | string | no | County (for a parcel number). |
| `property_key` | string | no | A PROP- key from lookup_property. |
| `query` | string | no | Or one address or parcel identifier. |
| `state` | string | no | Two-letter state (for a parcel number). |
| `zip` | string | no |  |

### Statuses

| Status | Meaning |
|---|---|
| `MATCHED` | The governing city or county. |
| `UNMATCHED`, `AMBIGUOUS` | The address did not resolve. Add detail. |

### Limits

- The city, or the county outside any city. The school district, plus the county's fire, water, MUD and transit districts as Census counts them.
- Council or supervisor district and its member: SF and NYC for now. Officials only.
- Zoning code with its date, base district, overlays (named only), the building code edition where L3R holds the text, and each decider with its code section.
- Office links are only ones the city publishes, never guessed.
- Not shown means L3R does not display it yet, never that it does not exist.

---

## `affordable_for_place`

Use this when someone asks about affordable housing in a US city: income-restricted homes, tax-credit projects, public housing, who builds them or income limits. City-level affordable housing for one US city per call (San Francisco, Austin, New York City, Los Angeles, Chicago; Texas (TDHCA): Houston, Dallas, San Antonio, Fort Worth and 17 Dallas County towns). question: 'sponsors' (rank_by), 'funding', 'pipeline', 'programs', 'neighborhoods', 'income' (any California city or county, Housing Element reports), 'public housing' or 'lihtc' (any US city, HUD); none for an overview. At most 10 rows, each sourced and dated.

Developer and sponsor companies are named, never property managers or owner partnerships; no household, tenant or single-home data; supportive housing is said only as 'Supportive housing'. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `city` | string | yes | One city with its state, e.g. `San Francisco, CA`. |
| `page` | integer | no | With question `lihtc`: the page. |
| `question` | string | no | Sponsors, funding, pipeline, programs, neighborhoods, income, public housing or lihtc; none for an overview. |
| `rank_by` | string | no | With question `sponsors`: projects (default), units or funding. |
| `state` | string | no | Two-letter state. |
| `year` | string | no | With question `funding` or `income`: one year. |

### Statuses

| Status | Meaning |
|---|---|
| `READ` | The card for the city. |
| `NOT_COVERED` | The city is not held. The answer lists the held cities. |

### Limits

- SF, Austin, NYC, LA and Chicago.
- Texas from TDHCA's Housing Tax Credit inventory: Houston, Dallas, San Antonio, Fort Worth and 17 Dallas County towns. The overview adds awards by year and the county's Section 811 income limit.
- `income`: any California city or county. Units permitted by income level by year and the incentives used, from the Housing Element reports to HCD.
- NYCHA public housing is `projects_for_property` with `nycha`.
- At most 10 rows, each from a named public source with its date range.
- No household, tenant or single-home data. Developers and sponsors are named, never property managers or owner partnerships.

---

## `property_profile`

Use this when someone wants a full picture of a US home, building or lot: its facts, zoning, history and recent activity in one answer. For a photo, call show_property_photo. One US property in one call, one card and one footer: the property's facts, zoning, history, activity (permits, land use votes, benchmarking, city records, affordable housing, planning cases), an NYC lot's market (StreetEasy Data Dashboard) and a home's Census figures. Takes what lookup_property takes; compact true for the short card; detail 'full' adds investor facts and schools. Does not return assessed values, tax bills, tax payments or value estimates.

With detail 'full', a lot's card gives its taxing units' published rates where held (Texas with an illustrative $500,000 homestead example), never this home's value, bill or payments. A matched card may carry 'Street View (month)' and 'Satellite' links. Give the Street View and Satellite as links; never embed them as images. Only photos of this exact address; a map you draw uses the card's point. A Texas lot may also carry an inline aerial (Texas GIO StratMap) with a blue dot on the building. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

It takes what `lookup_property` takes.

| Field | Type | Required | Description |
|---|---|---|---|
| `query` | string | no | One address, parcel identifier or a tall building's name with its city. |
| `property_key` | string | no | Or a `PROP-` key from `lookup_property`. |
| `lat`, `lon` | number | no | Or one point. |
| `city`, `state`, `county`, `zip` | string | no | For an address or parcel number without them. |
| `compact` | boolean | no | The short card: header, Building and Zoning tables, one Activity line. |
| `census` | string | no | `summary` for the one Census line, `full` for the whole table. |
| `county` | string | no | County name, e.g. Travis (for a parcel number). |
| `detail` | string | no | 'full' adds investor facts (Opportunity Zone, LIHTC and NMTC, fair market rents, tax rates and exemptions, transit, county growth) and schools to the card (default 'short': the property's own facts). |
| `lon` | number | no | Longitude of the same point, WGS84 decimal degrees (e.g. -97.7404). |
| `state` | string | no | Two-letter state, e.g. TX (needed for a parcel number). |
| `zip` | string | no | Five-digit ZIP code. |

### Statuses

The same as `lookup_property`: `MATCHED`, `NEAREST`, `AMBIGUOUS`, `UNMATCHED`.

### Example

```json
{"name": "property_profile", "arguments": {"query": "401 Congress Ave, Austin, TX", "compact": true}}
```

```markdown
### Frost Bank Tower
401 Congress Ave, Austin, TX

**Building**
| Fact | Value |
|---|---|
| Type | Office building (commercial real property) |
| Property ID | 192833 |
| Lot area | ~1.3 acres (measured from the county's parcel outline, not the deed acreage) |
| Building area | ~546,000 sq ft |
| Floors | 33 |
| Buildings | 1 |
| Roof footprint | ~92,100 sq ft (from aerial mapping, not living area) |
| Built | 2002 |

**Zoning: CBD-CURE-DDB400 (98% of the lot), map as of Oct 31, 2026**
| Rule | Value |
|---|---|
| Height and bulk | 350 ft |
| FAR | Base 8; more on eligible sites with the downtown density bonus, see § 25-2-586 |
| Min lot | Area none required; width none required |
| Lot coverage | Max impervious cover 100%; building 100% |
| Setbacks | none required |
_Code: § 25-2-492(D)_
_CURE and DDB400 named, not applied; they can change these rules._

Activity: 729 building permits (newest May 18, 2026).

From Athena by L3R (PROP-BB7EE15E11E023427CB). Sources: Texas GIO, USA Structures (CC BY 4.0), Travis CAD, City of Austin Development Services, City of Austin zoning map, Austin City Code, Title 25.

_Not a zoning determination._
```

---

## `zoning_table_for_city`

Use this when someone asks how a city's zoning districts compare: heights, density, lot sizes and setbacks across districts. A city's compiled zoning district rules as one table, law text from the city's code (no property): one row per base district (height, FAR, density, minimum lot, coverage, setbacks), grouped by family with the code sections. Cities: those whose rules zoning_for_property quotes (New York City, Los Angeles, San Francisco, Chicago and 185 more places, 57 of them residential districts only). Give city with state; family keeps one family; page for the next (at most 40 districts a page). Overlay and special-district rules are named or summarized, not applied to a lot.

Not a zoning determination. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `city` | string | yes | One city with its state, e.g. `Chicago, IL`. |
| `family` | string, one of `residential`, `commercial`, `downtown`, `industrial`, `special` | no | Only this family of districts. |
| `page` | integer | no | The page, 1 first. |
| `state` | string | no | Two-letter state. |

### Statuses

| Status | Meaning |
|---|---|
| `READ` | The table, or one page of it. |
| `NOT_HELD` | The city's rules are not compiled, or it has none in that family. The answer says what is held. |
| `NO_ZONING` | The city has no zoning ordinance, for example Houston. The answer gives the basis and link. |

### Response fields

- `zoning_table`: `city`, `state`, `code_name`, `code_url`, `as_of`, `families[]` with counts, `page`, `pages`, `total` and `groups[]`.
- Each group has a `family` and `rows[]`. Each row has a `district`, `cells[]` (`rule` and `value`) and `sections[]`.
- `no_zoning`, `not_held[]`, `disclaimer` and `attribution`.

### Limits

- Cities: the 185 whose district rules `zoning_for_property` quotes, listed under Municipal code in the [README](../README.md#coverage--limits). In some, residential districts only.
- At most 40 districts a page. A page past the end or an unknown family is refused.
- Overlay and special-district rules are named or summarized, not applied to a lot. For one property use `zoning_for_property`.
- Not a zoning determination.

### Example

```json
{"name": "zoning_table_for_city", "arguments": {"city": "Austin, TX", "family": "residential"}}
```

```markdown
### Zoning district rules: Austin, TX
_7 residential districts._

**Residential**
| District | Height and bulk | Density | Min lot | Lot coverage | Setbacks |
|---|---|---|---|---|---|
| RR | 35 ft | 1 units per lot | Area 43,560 sq ft; width 100 ft | Max impervious cover 25%; building 20% | Front setback: 40 ft; side setback: 10 ft; street-side setback: 25 ft; rear setback: 20 ft |
| SF-1 | 35 ft | 3 units per lot | Area 10,000 sq ft (except a small lot single-family use, at least 1,800 sq ft, see § 25-2-779(F)(1)); width 60 ft | Max impervious cover 40%; building 35% | Front setback: 25 ft; side setback: 5 ft; street-side setback: 15 ft; rear setback: 10 ft |
_Code: § 25-2-492(D)_

_Base-district rules from compiled districts only: overlays and special-district rules are named or summarized, not applied to a lot, map suffixes are not read, and the city's map may have districts not listed._

From Athena by L3R. Sources: Austin City Code, Title 25.

_Not a zoning determination. Confirm with the city._
```

(Two of the seven rows are shown.)

---

## `show_property_photo`

Use this when someone asks to see a photo of a US property or what it looks like from the street. Shows the property's street photo. Call it after lookup_property or property_profile. Shows one photo per property. Give one PROP- key. Returns Google Street View aimed at the house (credited with its month and 'Google Maps'), else an aerial of the lot, or 'No photo for this property'. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `property_key` | string | yes | One PROP- key. |

### Limits

- Needs a `PROP-` key from `lookup_property`.
- Answers 'No photo for this property' when neither is held.

---

## `mineral_production`

Use this when someone asks what oil, gas, coal or other minerals are produced on federal or tribal land in a US county or state, and the revenue from them. What minerals are produced from federal and tribal lands in one US county, state or the US (ONRR): the newest full year by commodity beside the prior year, and revenue by type and commodity. Give county with state, fips, or state alone (US for the nation); optionally commodity, years and page. Private and state-land production is not included (ONRR covers federal and Native American leases only); locatable minerals such as lithium are generally not reported. No company or payor is named. Also BLM mining claims and MSHA mine counts.

Status READ, NOT_HELD or NOT_FOUND. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `commodity` | string | no | Only this mineral, e.g. oil, gas, coal, potash, trona, lithium. |
| `county` | string | no | County name, e.g. Eddy (with state), or `Eddy, NM`. |
| `fips` | string | no | Or the 5-digit county FIPS code, e.g. 35015. |
| `page` | integer | no | The commodity table's page, 1 first. |
| `state` | string | no | Two-letter state, e.g. NM: with county, or alone for the state (US for the nation). |
| `years` | string | no | A year (2024), a range (`2016-2025`) or a list; default the newest full year and the year before. |

### Limits

- Federal and tribal leases only; private and state-land production is not included.
- Tribal production is national only (state `US`).

### Example

```json
{"name": "mineral_production", "arguments": {"county": "Eddy", "state": "NM"}}
```

```markdown
### Mineral production: Eddy County, NM
_Federal and tribal lands only: ONRR reports production and revenue from federal (onshore and offshore) and Native American leases. Private and state-land production is not included._

| Commodity | 2025 | 2024 | Change |
|---|---|---|---|
| Oil (incl. mixed units) | 246,265,318 bbl | 210,413,342 bbl | +17% |
| Gas (incl. mixed units) | 1,285,147,451 mcf | 1,101,484,849 mcf | +17% |
| Langbeinite | 531,183 ton | 715,996 ton | -26% |
| Magnesium Chloride Brine | 55,585 ton | 44,240 ton | +26% |
| Muriate of Potash-Granular | 60,618 ton | 40,627 ton | +49% |
| Muriate of Potash-Standard | 55,965 ton | 77,215 ton | -28% |
| Salt | 694,695 ton | 656,428 ton | +6% |

**Federal and tribal revenue, 2025:** $2.55 billion (2024: $2.30 billion): royalties $2.43 billion, bonuses $63.1 million, other revenues $56.0 million, rents $354,168.
- Royalties by commodity, 2025: oil $1.94 billion, NGL $344.0 million, gas $138.7 million, potassium $11.9 million, sodium $1.5 million
- Includes mixed exploratory units (ONRR's class for federal exploratory units that also take in non-federal tracts), 2025: 31,441,165 bbl oil, 114,155,767 mcf gas
- ONRR prints Native American (tribal) production for the nation only (state US), not by state or county.

From Athena by L3R. Sources: Office of Natural Resources Revenue (ONRR): calendar-year production and revenue to 2025.
```

---

## `ordinances_for_place`

Use this when someone asks about local laws, recently passed ordinances or city legislation. A city's recent ordinances, newest first, read daily from the government's own records: San Francisco's Board of Supervisors, New York City Council local laws and NYC agency rules, and Seattle WA, Columbus OH, Boston MA, Dallas TX, Round Rock TX, Pittsburgh PA, Oakland CA, Denver CO, Cleveland OH, Corpus Christi TX, League City TX, El Paso TX and Plano TX (24 months): number, title, status, dates, the vote, code sections amended and the official link. Give place with state; kind, topic ('housing', or an agency like 'HPD'), status, code or section to narrow; number for one ordinance's full record.

Other cities are said as not covered yet. Not legal advice. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `place` | string | yes | One city with its state, e.g. `Denver, CO`. |
| `code` | string | no | Only ordinances amending this code, e.g. `planning`. |
| `kind` | string, one of `all`, `laws`, `rules` | no | All (default), laws or rules (NYC agency rules). |
| `number` | string | no | One ordinance or law by its number, e.g. `Ord. 278-26`. |
| `page` | integer | no | The page, 1 first. |
| `section` | string | no | Only ordinances amending this section, e.g. `503`. |
| `state` | string | no | Two-letter state. |
| `status` | string, one of `enacted`, `pending`, `all` | no | Enacted (default), pending or all. |
| `topic` | string | no | A subject, e.g. `housing`, or an agency such as `HPD`. |

### Limits

- San Francisco (Board of Supervisors), New York City (City Council, agency rules), and the City Councils of Seattle, Denver, Boston, Oakland, Pittsburgh, Columbus, Cleveland, Corpus Christi, Round Rock and League City (the last 24 months, from each city's Legistar record).
- Sponsors, votes, effective dates and "what it does" are shown for San Francisco and New York City; the other cities show number, title, the city's status and dates, and say "effective on the date the law sets".
- Titles that may name a private person (settlements, claims, honorary naming) are left out, and the card says so.

### Example

```json
{"name": "ordinances_for_place", "arguments": {"place": "New York, NY", "topic": "housing", "kind": "laws"}}
```

```markdown
### Recent local laws: New York, NY
_Enacted local laws of the City Council, on housing; 1–8 of 48 shown, newest first (page 1 of 6). Records as of Nov 25, 2026, read daily._

#### Local Law 171 of 2026 (Int 0978-2026): Increasing the maximum income level qualifying for exemption from rent increases granted to certain senior citizens and persons with disabilities and adjusting the income requirements related thereto.
Administrative Code § 26-405, 26-509, 26-601, 26-617

**In effect since Nov 21, 2026**, enacted Nov 21; Council vote 49–0 on Oct 22, 2026

What it does: This bill would increase the maximum income level for eligibility for the Senior Citizen Rent Increase Exemption program and the Disability Rent Increase Exemption program to $75,000 beginning July 1, 2026, and would align the definition of income used to determine eligibility for these programs with State law.

Sources: Council summary. Sponsored by Farah N. Louis and 35 others.

#### Local Law 164 of 2026 (Int 0905-2026): Giving qualified entities a first opportunity to submit a statement of interest and a first opportunity to purchase certain properties.
Administrative Code § 26-851, 26-852, 26-853, 26-854, 26-855, 26-856 and 11 more

**Enacted Nov 10, 2026, takes effect Nov 10, 2027**; Council vote 38–9 on Oct 22, 2026

What it does: This bill would give certain not-for-profits or joint ventures between not-for-profits and other entities, as certified by the Department of Housing Preservation and Development (“HPD”), a first opportunity to submit a statement of interest in purchasing and a first opportunity to purchase certain residential properties when offered for sale.

Sources: Council summary. Sponsored by Sandy Nurse and 32 others.

#### Local Law 160 of 2026 (Int 1015-2026): Abatement of taxation for alterations and improvements to certain multiple dwellings.
Administrative Code § 11-243.3

**Enacted Oct 24, 2026, takes effect Jan 1, 2027**; Council vote 46–0 on Sep 24, 2026

What it does: This bill would extend the J-51 tax abatement for certain alterations or improvements to include projects completed on or after June 30, 2026 and before June 30, 2036. Condos and coops where the average assessed valuation is under $60,000 per dwelling unit (adjusted annually for inflation) would be eligible for the abatement.

Sources: Council summary. Sponsored by Pierina Ana Sanchez and 31 others.

#### Local Law 151 of 2026 (Int 0804-2026): The maximum allowable illuminance of residential outdoor lighting fixtures.
Administrative Code § 28-508.1, 28-508.2, 28-508.3, 28-508.4

**Enacted Oct 10, 2026, takes effect Jul 7, 2027**; Council vote 46–3 on Sep 10, 2026

What it does: This bill would establish a maximum allowable illuminance of 1 footcandle (11 lux) for certain residential outdoor lighting fixtures. The illuminance limit would apply only to 1- and 2-family homes in low-density residential districts. Outdoor lighting fixtures that are government-operated, used to illuminate a parking lot or sidewalk shed, used for construction safety, part of lawful signs, or part of temporary ornamental displays would be exempt.

Sources: Council summary. Sponsored by Phil Wong and 4 others.

#### Local Law 138 of 2026 (Int 0839-2026): Making the certification of no harassment pilot program permanent and adding criteria for inclusion of certain buildings in the program.
Administrative Code § 27-2093.1

**Enacted Sep 12, 2026, takes effect Jun 9, 2027**; Council vote 36–5 on Aug 13, 2026

What it does: This bill would make the Certification of No Harassment (CONH) pilot program permanent, with a new program list published by the Department of Housing Preservation and Development (HPD) every 3 years beginning on April 15, 2027. This bill would require that the building qualification index, used as a criterion for buildings on the program list, be recalculated every 3 years.

Sources: Council summary. Sponsored by Pierina Ana Sanchez and 30 others.

#### Local Law 123 of 2026 (Int 0910-2026): Repeal section 28-103.22 of the administrative code of the city of New York relating to outreach on security grille visibility requirements, penalties for non-conforming security grilles and the retroactive application of security grille requirements.
Administrative Code § 28-103.22, 28-315.7.1, 28-201.2.2

**In effect since Jul 30, 2026**, enacted Jul 30; Council vote 51–0 on Jun 30, 2026

What it does: This bill would repeal the requirement originally set out in Local Law 75 of 2009, that as of July 1, 2026, all security grilles installed in Group B or M buildings permit visibility of at least 70 percent of the area covered by the grille.

Sources: Council summary. Sponsored by Althea V. Stevens and 34 others.

#### Local Law 80 of 2026 (Int 0421-2026): Occupancy of cellar ancillary dwelling units in newly constructed one- and two-family dwellings.
Administrative Code § 27-2087

**In effect since Apr 9, 2026**, enacted Apr 9; Council vote 41–8 on Mar 10, 2026

What it does: This bill would allow ancillary dwelling units in cellars of one- and two-family dwellings, created as part of new construction, to be utilized as a rental unit, to be consistent with exemptions for ancillary dwelling units in cellars created in existing one- and two-family dwellings.

Sources: Council summary. Sponsored by Pierina Ana Sanchez and 4 others.

#### Local Law 66 of 2026 (Int 1443-2025): Citywide percentage of rental units in projects receiving city financial assistance that must be affordable for extremely low-income and very low-income households.
Administrative Code § 26-3801

**Enacted Jan 29, 2026**, effective on the date the law sets; veto override 45–6 on Jan 29, 2026

What it does: This bill would require that a minimum percentage of rental housing financed by the City are affordable to households with the least means to afford housing. Of the new affordable housing financed by the Department of Housing and Preservation Development, known as HPD, 50% would have to be affordable to extremely and very low-income households, with at least 30% of the total affordable to extremely low-income households.

Sources: Council summary. Sponsored by Sandy Nurse and 7 others.

_40 more local laws: ask for page 2, or narrow with code, section or topic._

_Official list: [legistar.council.nyc.gov/Legislation.aspx](https://legistar.council.nyc.gov/Legislation.aspx)._

From Athena by L3R. Sources: NYC Council.

_Legislative records, not legal advice: the enacted ordinance governs; check the city's official record before relying on it._
```

---

## `municipal_code_for_place`

Use this when someone asks what a city's or county's code says on a topic, such as short-term rentals, fences, trees, noise or building rules. Search one place's held municipal code, law text only (no property), from the codes L3R holds for about 500 cities and counties. Give place with its state and either query (words, e.g. 'short-term rental') or section (e.g. '51A-4.209'); title keeps to one part; page for the next 5. Each section with its number, heading, a short quote, the code's name and edition date and a link to the official code page; the card says how many more match. A place not held is said as not held, with codes held nearby. Not legal advice: the official code governs.

One property's zoning: zoning_for_property. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `place` | string | yes | One city or county with its state, e.g. `Dallas, TX`. |
| `page` | integer | no | The page, 1 first. |
| `query` | string | no | Words to find, e.g. `short-term rental`, `fence height`. |
| `section` | string | no | Or a section number, e.g. `51A-4.209`. |
| `state` | string | no | Two-letter state. |
| `title` | string | no | Only this part of the code, e.g. charter, zoning, subdivision. |

### Limits

- Codes for about 500 cities and counties.
- 5 sections a page.
- Codifier editorial notes are left out. Not legal advice: the official code governs.

### Example

```json
{"name": "municipal_code_for_place", "arguments": {"place": "San Francisco, CA", "section": "503", "title": "housing"}}
```

```markdown
### Municipal code: San Francisco, CA
_section 503: 1 matching section in the housing part; 1–1 shown._

**§ 503 Room dimensions**
[SF Housing Code](https://codelibrary.amlegal.com/codes/san_francisco/latest/)

**Changing Dec 5, 2026** under [Ord. 234-26](https://media.api.sf.gov/documents/o0234-26.pdf), enacted Nov 4

| Ceiling height | Now | From Dec 5 |
|---|---|---|
| Habitable rooms | 7 ft 6 in | 7 ft (existing buildings) |
| Other rooms | 7 ft | 6 ft 8 in |

From Athena by L3R. Sources: [Ordinance PDF](https://media.api.sf.gov/documents/o0234-26.pdf), and code text via American Legal Publishing (city codifier). Checked against new ordinances Nov 24.

_Law text only, not legal advice: the official code governs; check the current code before relying on it._
```

---

## `developments_for_place`

Use this when someone asks what is being built, planned or approved in a US city or neighborhood. New developments across San Francisco or New York City from the cities' own open data, the main development areas of 21 more cities (permits and certificates of occupancy), and Texas master-planned communities by name ('Rough Hollow'). A summary by stage with total and affordable units, then projects 5 a page, newest first, each linked to its record, and who approved the first one (Step | Body | Outcome | Date). stage and min_units filter. No owners, applicants, developers, contacts or costs.

Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `place` | string | yes | `San Francisco`, `New York City`, an NYC borough, an SF neighborhood (`Mission, San Francisco`) or a held city or area (`South Lake Union, Seattle`). |
| `min_units` | integer | no | Only projects with at least this many units. |
| `page` | integer | no | The page, 1 first (5 a page). |
| `stage` | string | no | Only this stage: planning, approved, permit filed, permit approved, permit issued, construction or completed. |
| `state` | string | no | Two-letter state. |

### Limits

- San Francisco (citywide or one neighborhood) and New York City (citywide or one borough).
- 5 projects a page; projects are named only where the official record names them.
- Texas master-planned communities: districts, MUD tax rates and owners' associations as official records print them.

### Example

```json
{"name": "developments_for_place", "arguments": {"place": "San Francisco", "state": "CA"}}
```

```markdown
### New developments: San Francisco
1,920 projects, 93,785 housing units, 18,484 affordable (the city's records read Nov 25, 2026).

| Stage | Projects | Units | Affordable |
|---|---:|---:|---:|
| In planning review | 435 | 14,661 | 2,006 |
| Planning approved | 421 | 61,854 | 12,280 |
| Building permit filed | 379 | 8,039 | 781 |
| Building permit approved | 88 | 2,673 | 85 |
| Building permit issued | 120 | 1,831 | 1,146 |
| Under construction | 477 | 4,727 | 2,186 |

**Projects, newest status change first** (page 1 of 20; 1,920 in all)
| Project | Address | Stage | Units (affordable) | Updated |
|---|---|---|---|---|
| [Planning record 2026-003460PRJ](https://sfplanninggis.org/pim?search=2026-003460PRJ) | 572 CHESTNUT ST - Modified Project | Building permit approved | 6 | Nov 24, 2026 |
| Planning record 2026-001007PRL | 2595 Folsom St | Building permit filed | 1 | Nov 24, 2026 |
| [Planning record 2025-007341PRJ](https://sfplanninggis.org/pim?search=2025-007341PRJ) | 1658 Kirkwood Avenue | Under construction | 3 | Nov 24, 2026 |
| [Planning record 2025-007332PRJ](https://sfplanninggis.org/pim?search=2025-007332PRJ) | 1654 Kirkwood Avenue | Under construction | 3 | Nov 24, 2026 |
| [Planning record 2025-006531PRJ](https://sfplanninggis.org/pim?search=2025-006531PRJ) | 260 Chattanooga St | Building permit approved | 3 | Nov 24, 2026 |

**Approved by: 572 CHESTNUT ST - Modified Project**
| Step | Body | Outcome | Date |
|---|---|---|---|
| Planning application | SF Planning | filed | Apr 22, 2026 |
| Planning approval | SF Planning | project approved | Apr 29, 2026 |
| Building permit | Department of Building Inspection | filed | Sep 30, 2025 |
| Building permit | Department of Building Inspection | issued | Nov 24, 2026 |

**Approved by: 2595 Folsom St**
| Step | Body | Outcome | Date |
|---|---|---|---|
| Building permit | Department of Building Inspection | filed | Jan 30, 2026 |
| Building permit | Department of Building Inspection | issued | Nov 24, 2026 |

**Approved by: 1658 Kirkwood Avenue**
| Step | Body | Outcome | Date |
|---|---|---|---|
| Planning application | SF Planning | filed | Aug 11, 2025 |
| Planning approval | SF Planning | approved (pipeline report) | Dec 19, 2025 |
| Building permit | Department of Building Inspection | filed | Aug 5, 2025 |
| Building permit | Department of Building Inspection | issued | Mar 17, 2026 |
| Building permit | Department of Building Inspection | completed | Nov 24, 2026 |

**Approved by: 1654 Kirkwood Avenue**
| Step | Body | Outcome | Date |
|---|---|---|---|
| Planning application | SF Planning | filed | Aug 8, 2025 |
| Planning approval | SF Planning | approved (pipeline report) | Dec 19, 2025 |
| Building permit | Department of Building Inspection | filed | Aug 5, 2025 |
| Building permit | Department of Building Inspection | issued | Mar 17, 2026 |
| Building permit | Department of Building Inspection | completed | Nov 24, 2026 |

**Approved by: 260 Chattanooga St**
| Step | Body | Outcome | Date |
|---|---|---|---|
| Planning application | SF Planning | filed | Jul 17, 2025 |
| Planning approval | SF Planning | project approved | Aug 13, 2025 |
| Building permit | Department of Building Inspection | filed | Jan 29, 2026 |
| Building permit | Department of Building Inspection | issued | Nov 24, 2026 |
_95 more: page 2._

_Stages are the city's own status words on one scale. Units are proposed units; affordable units as the city's records count them. Owners, applicants, sponsors and contacts are not shown. DBI permits are cited by number._

From Athena by L3R. Sources: SF Planning Development Pipeline; SF Planning project records; SF DBI building permits; DataSF (PDDL).
```

**A Texas master-planned community**

```json
{"name": "developments_for_place", "arguments": {"place": "Rough Hollow", "state": "TX"}}
```

```markdown
### Master-planned community: Rough Hollow and Lakeway Highlands

**Rough Hollow and Lakeway Highlands** (Travis County; Lakeway), Building out.
- Jurisdiction: City of Lakeway (city limits and extraterritorial jurisdiction)
- Acreage: about 2,086 acres ([record](https://www.lakeway-tx.gov/DocumentCenter/View/39217/First-Amended-and-Restated-Rough-Hollow-Development-Agreement-Final))
- Developer: RH Lakeway Development, Ltd.; RH Lakeway Holdings, Ltd. (landowners under the City's development agreement) ([record](https://www.lakeway-tx.gov/DocumentCenter/View/39217/First-Amended-and-Restated-Rough-Hollow-Development-Agreement-Final))
- On the Travis CAD 2026 roll: 2,133 parcels, 1,928 with a building, 203 with none (lots not yet built on, and common areas)
- District: Travis County MUD No. 11 (MUD) ([record](https://interchange.puc.texas.gov/Documents/42866_70_820075.PDF)); 2025 tax rate $0.3025 per $100 (debt service $0.2300, operations $0.0725), taxable value $525,774,620 ([Texas Comptroller](https://comptroller.texas.gov/taxes/property-tax/docs/2025-special-district-rates-levies.xlsx))
...
```

---

## `land_use_changes_for_place`

Use this when someone asks about rezonings, landmark designations or land-use changes in a US city. Rezonings and landmark designations across San Francisco, New York City and 24 more cities and counties, newest first, from the cities' own records: what, where, its stage and dates, and who decided it (Step | Body | Outcome | Date with the vote where held). place: 'San Francisco', 'New York City', an NYC borough or a held city ('Denver, CO'); kind 'rezoning', 'landmark' or 'all'; status 'in review', 'approved' or one stage; page for the next 5. A property's own: zoning_for_property. No owners, applicants or other private persons; landmarks by their official names.

Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `place` | string | yes | `San Francisco`, `New York City`, an NYC borough or a held city (`Denver, CO`). |
| `kind` | string | no | `rezoning`, `landmark` or `all` (default). |
| `page` | integer | no | The page, 1 first (5 a page). |
| `state` | string | no | Two-letter state. |
| `status` | string | no | `in review`, `approved`, or one stage (proposed, certified, calendared, heard, approved, designated, denied, withdrawn). |

### Limits

- New York City: DCP's Zoning Application Portal, City Council land use votes and Landmarks Preservation Commission designations.
- San Francisco: Board of Supervisors legislative records and Historic Preservation Commission minutes.
- 5 items a page.

### Example

```json
{"name": "land_use_changes_for_place", "arguments": {"place": "Brooklyn", "state": "NY", "kind": "rezoning"}}
```

```markdown
### Rezonings: Brooklyn, New York City
_157 rezonings on record, 40 in review now. Records read Nov 25, 2026, weekly._

| Stage | Rezonings |
|---|---:|
| Proposed | 27 |
| In public review | 13 |
| Approved | 116 |
| Withdrawn | 1 |

_Newest first, 1–5 of 157 shown (page 1 of 20)._

#### ZAP project 2025K0284
Zoning map and text change, Brooklyn Community District 10, 1 lot

**Approved Oct 6, 2026**

| Step | Body | Outcome | Date |
|---|---|---|---|
| Application filed | Department of City Planning | filed | Jan 22, 2026 |
| Certified, public review began | Department of City Planning | certified and referred | Mar 16, 2026 |
| Community Board | Brooklyn Community Board 10 | recommendation not in NYC Open Data | — |
| Borough President | Brooklyn Borough President | recommendation not in NYC Open Data | — |
| City Planning Commission | City Planning Commission | vote not in NYC Open Data | — |
| City Council | City Council | vote not in L3R's held Council record | — |
| Approval | ZAP record | approved | Oct 6, 2026 |

Sources: ZAP project 2025K0284, ULURP 260238ZMK, 260239ZRK, NYC DCP Zoning Application Portal (NYC Open Data).

#### 289 Kent Avenue
Zoning map and text change, Brooklyn Community District 1, 7 lots

**Approved Oct 6, 2026**

| Step | Body | Outcome | Date |
|---|---|---|---|
| Application filed | Department of City Planning | filed | Oct 17, 2025 |
| Certified, public review began | Department of City Planning | certified and referred | Apr 13, 2026 |
| Community Board | Brooklyn Community Board 1 | recommendation not in NYC Open Data | — |
| Borough President | Brooklyn Borough President | recommendation not in NYC Open Data | — |
| City Planning Commission | City Planning Commission | vote not in NYC Open Data | — |
| City Council | City Council | vote not in L3R's held Council record | — |
| Approval | ZAP record | approved | Oct 6, 2026 |

Sources: ZAP project 2024K0240, ULURP 260087ZMK, 260088ZRK, NYC DCP Zoning Application Portal (NYC Open Data).

#### ZAP project 2022K0430
Zoning map and text change, Brooklyn Community District 3, 37 lots

**Approved Oct 6, 2026**

| Step | Body | Outcome | Date |
|---|---|---|---|
| Application filed | Department of City Planning | filed | Jan 8, 2024 |
| Certified, public review began | Department of City Planning | certified and referred | Mar 16, 2026 |
| Community Board | Brooklyn Community Board 3 | recommendation not in NYC Open Data | — |
| Borough President | Brooklyn Borough President | recommendation not in NYC Open Data | — |
| City Planning Commission | City Planning Commission | vote not in NYC Open Data | — |
| City Council | City Council | vote not in L3R's held Council record | — |
| Approval | ZAP record | approved | Oct 6, 2026 |

Sources: ZAP project 2022K0430, ULURP 240218ZMK, N240219ZRK, NYC DCP Zoning Application Portal (NYC Open Data).

#### 132 Melrose Street
Zoning map and text change, Brooklyn Community District 4, 5 lots

**Approved Sep 24, 2026**

| Step | Body | Outcome | Date |
|---|---|---|---|
| Application filed | Department of City Planning | filed | Oct 27, 2025 |
| Certified, public review began | Department of City Planning | certified and referred | Mar 16, 2026 |
| Community Board | Brooklyn Community Board 4 | recommendation not in NYC Open Data | — |
| Borough President | Brooklyn Borough President | recommendation not in NYC Open Data | — |
| City Planning Commission | City Planning Commission | vote not in NYC Open Data | — |
| City Council | City Council | vote not in L3R's held Council record | — |
| Approval | ZAP record | approved | Sep 24, 2026 |

Sources: ZAP project 2024K0196, ULURP 260135ZMK, 260136ZRK, NYC DCP Zoning Application Portal (NYC Open Data).

#### 862-868 Kent Avenue
Zoning map and text change, Brooklyn Community District 3, 15 lots

**Approved Sep 24, 2026**; City Council approved 46–0 (5 absent) on Sep 24, 2026

| Step | Body | Outcome | Date |
|---|---|---|---|
| Certified, public review began | Department of City Planning | certified and referred | Mar 2, 2026 |
| Community Board | Brooklyn Community Board 3 | recommendation not in NYC Open Data | — |
| Borough President | Brooklyn Borough President | recommendation not in NYC Open Data | — |
| City Planning Commission | City Planning Commission | vote not in NYC Open Data | — |
| City Council | City Council | approved 46–0 (5 absent) | Sep 24, 2026 |

Sources: ZAP project 2019K0190, ULURP 240283ZMK, N240284ZRK, NYC DCP Zoning Application Portal (NYC Open Data), New York City Council land use votes.

_95 more: ask for page 2, or narrow with kind, status or a borough._

_Stages are the city's own steps on one scale. Lots are those the record lists. Applicants and owners are not shown; landmarks by their official names. Community Board, Borough President and City Planning Commission recommendations are not in NYC Open Data._

From Athena by L3R. Sources: NYC Council land use votes; NYC DCP Zoning Application Portal (NYC Open Data); NYC Open Data, used under the NYC.gov Terms of Use (https://www.nyc.gov/main/terms-of-use) and the Open Data Law (Local Law 11 of 2012).
```

---

## `energy_benchmarking_for_property`

Use this when someone asks how much energy a building uses, its ENERGY STAR score or emissions, or whether it meets NYC Local Law 97. One building's energy benchmarking from the cities' own open data (NYC and San Francisco in full; 11 more cities' newest status and figures): NYC Local Law 97 coverage; the latest ENERGY STAR score, site EUI and GHG placed among the city's reports of the same type; the trend by year; for NYC the LL97 limits and about how far under or over (an estimate from reported benchmarking, not a DOB determination; no penalty figures); plain equivalents at EPA's factors (4.29 t CO2e per gasoline car, 7.45 t CO2 per home a year).

Give property_key or query (address, BBL or block/lot). No owner, manager or contact. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `city` | string | no |  |
| `county` | string | no | County (for a parcel number). |
| `property_key` | string | no | A PROP- key from lookup_property. |
| `query` | string | no | Or one address, NYC BBL or SF block/lot. |
| `state` | string | no | Two-letter state (for a parcel number). |
| `zip` | string | no |  |

### Limits

- New York City and San Francisco.
- The LL97 comparison is an estimate from reported benchmarking, not a DOB determination. No penalty figures.

### Example

```json
{"name": "energy_benchmarking_for_property", "arguments": {"query": "350 Fifth Avenue, New York, NY"}}
```

```markdown
### Energy benchmarking: 350 FIFTH AVENUE

**Covered by Local Law 97: yes, Article 320 from 2024 (CP0); latest report 2025 (calendar year).**

| Measure | 2025 | Compared with peers |
|---|---:|---|
| ENERGY STAR score | 79 | higher than 47% of 1,887 |
| Site EUI (kBtu/sq ft) | 59.9 | higher than 50% of 2,261 (lower is better) |
| GHG intensity (kg CO2e/sq ft) | 5.76 | higher than 55% of 2,265 (lower is better) |
| Total GHG (t CO2e) | 16,424 | — |
| LL97 limit 2024–2029 (t CO2e) | 21,736 | under |
| LL97 limit 2030–2034 (t CO2e) | 7,764 | over by about 8,700 t |

_Office, 2,852,257 sq ft; peers: NYC Office reports (2025)._
_Estimate from the building's reported benchmarking, not a DOB determination. Limits are the 1 RCNY 103-14 factors times each use's floor area; reported GHG uses Portfolio Manager's factors, not LL97's._

| Year | ENERGY STAR | Site EUI | GHG (t CO2e) |
|---|---:|---:|---:|
| 2019 | 80 | 80.6 | 17,711 |
| 2020 | 81 | 58.9 | 12,375 |
| 2021 | 79 | 56.0 | 11,308 |
| 2022 | 80 | 64.4 | 14,048 |
| 2023 | 79 | 59.4 | 15,470 |
| 2024 | 78 | 61.4 | 16,678 |
| 2025 | 79 | 59.9 | 16,424 |

_Site EUI down 26% since 2019 (80.6 to 59.9 in 2025). Years reported: 2019–2025._

16,424 t CO2e is about the yearly emissions of 3,800 gasoline cars, or the energy use of 2,200 US homes; its site energy is about 50,000 MWh (1,700,000 therms).

_ENERGY STAR runs 1 to 100 (50 is the national median; 75 or more can be certified). Site EUI is the energy a building uses per sq ft in a year (kBtu); GHG intensity is its emissions per sq ft (kg CO2e). Lower EUI and GHG are better._

From Athena by L3R (PROP-D168D2CBF662B6AB). Sources: NYC LL84 (NYC Open Data); DOB Covered Buildings List FY2026 (nyc.gov); 1 RCNY 103-14 emissions factors; EPA Greenhouse Gas Equivalencies; NYC Open Data and nyc.gov, used under the NYC.gov Terms of Use (https://www.nyc.gov/main/terms-of-use).
```

---

## `energy_benchmarking_for_place`

Use this when someone asks how a city's buildings use energy, building emissions rules such as NYC Local Law 97, or which buildings are covered.

Energy benchmarking across a city from its own open data (NYC or a borough, San Francisco, Los Angeles, Seattle, Chicago, DC, Philadelphia, Denver, Boston, Kansas City MO, Orlando, Berkeley, Montgomery County MD): for NYC the buildings on DOB's Local Law 97 list and the share of reports over the limits (an estimate, not a DOB determination); elsewhere the newest statuses; for all the median ENERGY STAR score, EUI and GHG by property type, the trend by year, the ten largest emitters (by lot number, never a name or owner) and the total in plain EPA equivalents. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `place` | string | yes | A held city or an NYC borough, e.g. `New York City`, `Brooklyn`, `Chicago` or `Montgomery County, MD`. |
| `state` | string | no | Two-letter state. |

### Limits

- New York City and San Francisco.
- Estimates from reported benchmarking, not a DOB determination.

### Example

```json
{"name": "energy_benchmarking_for_place", "arguments": {"place": "San Francisco", "state": "CA"}}
```

```markdown
### Energy benchmarking: San Francisco

**2,484 buildings in the 2025 benchmarking list: 1,770 Complied, 603 Violation - Did Not Report, 91 Exempt, 20 Violation - Insufficient Data.**

**Medians by property type (2025)**

| Property type | Reports | ENERGY STAR | Site EUI | GHG (kg/sq ft) |
|---|---:|---:|---:|---:|
| Office | 768 | 86 | 30.7 | 1.75 |
| Multifamily Housing | 584 | 96 | 31.6 | 1.71 |
| Hotel | 166 | 84 | 53.8 | 3.02 |
| Commercial | 132 | — | 43.5 | 2.40 |
| Mixed Residential | 121 | — | 17.3 | 0.99 |
| Retail Store | 104 | 86 | 35.0 | 1.99 |
| Mixed Use Property | 58 | 82 | 32.9 | 1.74 |

**Citywide by year (medians)**

| Year | Reports | ENERGY STAR | Site EUI | Total GHG (t CO2e) |
|---|---:|---:|---:|---:|
| 2018 | 1,360 | 79 | 46.1 | 618,906 |
| 2019 | 1,372 | 82 | 42.8 | 580,584 |
| 2020 | 1,520 | 89 | 35.3 | 513,718 |
| 2021 | 1,634 | 85 | 35.5 | 537,684 |
| 2022 | 1,759 | 88 | 36.5 | 645,009 |
| 2023 | 1,799 | 88 | 35.9 | 642,024 |
| 2024 | 1,878 | 90 | 33.1 | 657,434 |
| 2025 | 1,770 | 89 | 32.9 | 572,003 |

_Median site EUI down 29% since 2018 (46.1 to 32.9 in 2025). Totals add the reports filed each year, so they move with the number filed. Years reported: 2011–2025._

2025 reports together: 572,003 t CO2e is about the yearly emissions of 130,000 gasoline cars, or the energy use of 77,000 US homes.

_ENERGY STAR runs 1 to 100 (50 is the national median; 75 or more can be certified). Site EUI is the energy a building uses per sq ft in a year (kBtu); GHG intensity is its emissions per sq ft (kg CO2e). Lower EUI and GHG are better._

From Athena by L3R. Sources: SF EBO; EPA Greenhouse Gas Equivalencies; DataSF (PDDL).
```

---

## `housing_programs_for_place`

Use this when someone asks how housing tax breaks, incentives or inclusionary housing rules work in a city, or about office conversion, adaptive reuse or historic tax credit programs. How a city's housing, reuse and historic incentives work: New York City (421-a, 485-x, J-51, City of Yes) and San Francisco (HOME-SF, density bonus) in the law's own words, with program a dated timeline of the laws that changed it; any US city or state's conversion and adaptive reuse programs, historic tax credits, Mills Act, TIF and TDR, each with statute, benefit, eligibility and filing steps. No tax amounts or owners. Not legal advice; the program decides eligibility.

Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `place` | string | yes | One city with its state, e.g. `New York, NY`. |
| `page` | integer | no | With program: the timeline page. |
| `program` | string | no | One program, e.g. `421-a`, `HOME-SF`, `Mills Act`. |
| `state` | string | no | Two-letter state. |

### Limits

- New York City and San Francisco.
- No tax amounts, values or owners. Legislative records, not legal advice.

### Example call

```json
{"name": "housing_programs_for_place", "arguments": {"place": "New York, NY", "program": "421-a"}}
```

## `history_for_property`

Use this when someone asks what used to be on a US lot, how old a building is, or its history in old maps, surveys, landmark records and permits. What official records say was on one US lot over time, a dated timeline with each line cited: the earliest USGS topographic map of the point, Library of Congress Sanborn atlases of the city (the sheet showing the lot is not identified), HABS/HAER/HALS surveys, National Register and landmark designations, the year built, and demolition, new building, change of use and occupancy records where L3R shows permits. Gaps say 'not held'; nothing is inferred. Give property_key, query or lat and lon.

Or give a point (lat and lon): the parcel holding it, else the nearest lot within 100 m (said as the nearest, with its distance: never an exact match), else the point's place. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `city` | string | no |  |
| `county` | string | no | County (for a parcel number). |
| `lat` | number, -90 to 90 | no | Latitude, WGS84 (with lon, instead of query). |
| `lon` | number, -180 to 180 | no | Longitude, WGS84. |
| `property_key` | string | no | A PROP- key from lookup_property. |
| `query` | string | no | Or one address or parcel identifier. |
| `state` | string | no | Two-letter state (for a parcel number). |
| `zip` | string | no |  |

Give `property_key`, `query`, or `lat` with `lon`. A point inside a parcel reads that parcel; a point in no parcel reads the nearest held lot within 100 m, said as the nearest with its distance, else the point itself and its place.

### Statuses

| Status | Meaning |
|---|---|
| `READ` | Timeline returned in `history`. |
| `AMBIGUOUS` | More than one property fits. Add detail. |
| `UNMATCHED` | Nothing found. |

### Response fields

- `history.timeline[]`: the dated lines, oldest first, each with its source and link. `history.undated[]` holds records with no date.
- `history.not_held[]`: what is not held, such as a HABS survey of the lot.
- `history.sanborn_atlases`, `atlases_more`, `sanborn_city_link` and `sheet_identified`: the city's Sanborn atlases. The sheet that shows the lot is not identified.
- `history.topo_maps`, `habs_surveys` and `permit_records`: counts.
- `property_key`, `location` and `attribution`.

### Examples

**A lot in New York City**

Old maps, a landmark designation, permits and certificates of occupancy (trimmed).

Call:

```json
{"name": "history_for_property", "arguments": {"query": "175 5th Ave, New York, NY"}}
```

Card:

```markdown
### History: 175 5 AVENUE

**Timeline (oldest first; each line as its record states it)**
- **1889** — Earliest USGS topographic map covering this point: Brooklyn quadrangle (1:62,500); 37 USGS maps cover it, 1889–1995 ([USGS Historical Topographic Map Collection (public domain)](https://prd-tnm.s3.amazonaws.com/StagedProducts/Maps/HistoricalTopo/PDF/NY/62500/NY_Brooklyn_8033200_1889_62500_geo.pdf))
- **1890** — Sanborn fire insurance map, New York 1890, 40 sheets ([Library of Congress, Geography and Map Division, Sanborn Maps Collection (public domain)](https://www.loc.gov/item/sanborn06116_003/))
- **1903** — Year built, as the record prints it (NYC PLUTO)
- **1966** — Designated a landmark by the NYC Landmarks Preservation Commission (NYC Landmarks Preservation Commission, Designated and Calendared Buildings and Sites)
- **1970** — Sanborn fire insurance map, New York 1970, 83 sheets ([Library of Congress, Geography and Map Division, Sanborn Maps Collection (public domain)](https://www.loc.gov/item/sanborn06116_115/))
- **1989** — The Ladies' Mile Historic District designated (the lot lies in it) by the NYC Landmarks Preservation Commission (NYC Landmarks Preservation Commission, Designated and Calendared Buildings and Sites)
- **Oct 12, 1999** — Major alteration DOB job 102573056; status PLAN EXAM - APPROVED (approved) (NYC DOB job filings (NYC Open Data))
- **Sep 19, 2022** — Major alteration DOB job 123907521; status PERMIT ISSUED - ENTIRE JOB/WORK (permitted) (NYC DOB job filings (NYC Open Data))
- **Feb 12, 2025** — Change of use or occupancy DOB NOW job M01011711-I1; 0 → 36 dwelling units; status Permit Entire (permitted) (NYC DOB NOW job filings (NYC Open Data))
- **Aug 28, 2026** — Certificate of occupancy 1016278-0000001; 36 dwelling units; status Initial (issued) (NYC DOB NOW certificates of occupancy (NYC Open Data))
- **Nov 9, 2026** — Certificate of occupancy 1016278-0000002; 36 dwelling units; status Renewal With Change (issued) (NYC DOB NOW certificates of occupancy (NYC Open Data))

_Sanborn: 119 atlases of this city at the Library of Congress; 113 more not listed ([all for the city](https://www.loc.gov/collections/sanborn-maps/?fa=location_state:new%20york%7Clocation_city:new%20york)); LoC catalogs them by city, so the sheet that shows this lot is not identified, and an atlas may not reach it (the city's built-up area when it was drawn)._

Not held: a HABS/HAER/HALS survey of this lot.

From Athena by L3R (PROP-B36317DB9E3B0674). Sources: USGS Historical Topographic Map Collection; Library of Congress Sanborn Maps Collection; NYC PLUTO; NYC Landmarks Preservation Commission; NYC DOB job filings and certificates of occupancy (NYC Open Data).
```

## `contamination_for_county`

Use this when someone asks about pollution, spills, toxic releases or environmental enforcement in a US county. Official records of releases and enforcement for one US county: National Response Center spill reports since 1990 by year with the largest (initial notifications NRC does not verify), PHMSA pipeline incidents, EPA ECHO civil cases, penalties and most penalized facilities as EPA names them, and ATSDR health assessments with ATSDR's conclusion quoted. Give county with state, or the 5-digit FIPS. Facts only, as the agencies give them; no person is named. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `county` | string | no | County name, e.g. Jefferson (with state). |
| `fips` | string | no | Or the 5-digit county FIPS code, e.g. 48245. |
| `state` | string | no | Two-letter state, e.g. TX. |

Give `county` with `state`, or `fips`.

### Statuses

| Status | Meaning |
|---|---|
| `READ` | Records returned in `contamination_history`. |

### Response fields

- `contamination_history.totals`: report and case counts, with years.
- `contamination_history.largest`: the largest NRC reports and the most penalized ECHO facilities.
- `contamination_history.not_held[]`: what is not shown yet, such as PHMSA incidents or state cancer cluster investigations, with the reason.
- `contamination_history.note`, `sources` and `attribution`.
- NRC reports are initial notifications that NRC does not verify. An EPA action is not a finding of harm.

### Examples

**A Gulf Coast county**

NRC reports, EPA enforcement and what is not shown (trimmed).

Call:

```json
{"name": "contamination_for_county", "arguments": {"county": "Jefferson", "state": "TX"}}
```

Card:

```markdown
### Jefferson County, Texas: contamination and enforcement history
- National Response Center reports since 1990: 14,331. Newest years: 2017: 285, 2018: 263, 2019: 265, 2020: 181, 2021: 191, 2022: 253, 2023: 245, 2024: 236, 2025: 208, 2026: 187. _(NRC reports are initial notifications as callers gave them; the National Response Center does not verify them or investigate.)_
  - Reports stating deaths, injuries or damage, then the largest stated volumes:
    - Apr 8, 2018: GASOLINE: AUTOMOTIVE (UNLEADED) (2 gallon(s)), to water, cause as reported: vessel sinking, Port Arthur, deaths reported: 2 (NRC report 1208857)
    - Apr 24, 2020: STAR MARINE CONCECTRATE; AKALINE POT; METAL DE RUSTER (1,248 liter(s); 2,080 liter(s); 1,664 liter(s)), to water, Port Arthur, deaths reported: 1 (NRC report 1276002)
- EPA civil enforcement cases at facilities here: 289. Newest years: 2017: 9, 2018: 6, 2019: 8, 2020: 6, 2021: 6, 2022: 12, 2023: 9, 2024: 8, 2025: 12, 2026: 7.
  - Most penalized of 224 facilities with a record (ECHO, last five years):
    - HUNTSMAN PETROCHEMICAL CORP - C4 PLANT, Port Neches: 11 formal actions; penalties $13,995,518; status: [Significant Violation](https://echo.epa.gov/detailed-facility-report?fid=110000599567)
    - ENTERPRISE BEAUMONT TERMINAL, Nederland: 1 formal action; [penalties $7,000,000](https://echo.epa.gov/detailed-facility-report?fid=110072344859)
    - PORT ARTHUR PLANT, Port Arthur: 7 formal actions; penalties $3,676,125; status: [Significant Violation](https://echo.epa.gov/detailed-facility-report?fid=110020148008)
  _(EPA ECHO counts formal and informal actions and penalties over the last five years (federal and state); a violation or action is not a finding of harm.)_
- Not shown: PHMSA pipeline incidents (PHMSA's files are waiting on a hand download (its site refuses automated requests)).
- Not shown: state cancer cluster investigations (no state list is held as data yet).

From Athena by L3R. Sources: U.S. Coast Guard National Response Center, reports since 1990; U.S. EPA ECHO Exporter and ICIS FE&C case downloads.
```

## `public_lands_for_place`

Use this when someone asks what is proposed or happening on national forests, parks or other federal land near a US place: land sales, leases, mining, logging or plans. What official public records say is proposed or happening on federal public land near one US address, point, county or named unit ('Shoshone National Forest'): land sales and exchanges, withdrawals, leases, mining plans, timber projects, plans and environmental reviews, each with agency, stage, date, comment deadline and Federal Register link; bills in Congress conveying named land; tree cover lost nearby as context, never tied to a project.

A record shows only where it names a unit within 10 mi or the county; nothing placed by guess. Status READ, NONE_FOUND, NOT_HELD, AMBIGUOUS or UNMATCHED. Or give a point (lat and lon): the parcel holding it, else the nearest lot within 100 m (said as the nearest, with its distance: never an exact match), else the point's place. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `city` | string | no |  |
| `county` | string | no | County (for a parcel number). |
| `kind` | string, one of `land_exchange`, `land_sale`, `acquisition_or_conveyance`, `withdrawal_or_revocation`, `lease_sale`, `right_of_way`, `mining`, `timber_or_vegetation`, `management_plan`, `development`, `environmental_review`, `bill` | no | Only this kind of record. |
| `lat` | number, -90 to 90 | no | Latitude, WGS84 (with lon, instead of query). |
| `lon` | number, -180 to 180 | no | Longitude, WGS84. |
| `open` | boolean | no | True: only comment periods still open. |
| `property_key` | string | no | Or a PROP- key. |
| `query` | string | no | One address, a county with its state or a federal unit's name. |
| `state` | string | no | Two-letter state (for a parcel number). |
| `zip` | string | no |  |

Give `query`, `property_key`, or `lat` with `lon`.

### Statuses

| Status | Meaning |
|---|---|
| `READ` | Records returned in `public_lands.items`. |
| `NONE_FOUND` | No record names a unit within 10 mi or the county. |
| `NOT_HELD` | Not held for this place. |
| `AMBIGUOUS` | More than one place fits. Add detail. |
| `UNMATCHED` | Nothing found. |

### Response fields

- `public_lands.items[]`: the records, open comment periods first, then newest, each with agency, kind, stage, dates and link. `count`, `as_of` and `since` say how many and when.
- `public_lands.within_mi`: distance to the nearest federal unit (USGS PAD-US), where one is within 10 mi.
- `location`, `geography`, `sources`, `disclaimer` and `attribution`. Records are as the agencies publish them. A record not shown may still exist.

### Examples

**A town at a park gate**

Federal records for Gardiner, Montana (the card shows no record dates or links; they are in the full result).

Call:

```json
{"name": "public_lands_for_place", "arguments": {"query": "Gardiner, MT"}}
```

Card:

```markdown
### Public lands watch: Gardiner CDP, Montana

No federal unit in PAD-US within 10 mi.

**Records (4 of 4, open comment periods first, then newest)**
_Records as of Nov 30, 2026, published since Nov 28, 2023._
- **None** (Forest Service): Custer Gallatin National Forest; Montana; Stillwater Mine Complex Amendment 14. scoping (notice of intent).
- **None** (National Park Service): Notice of Intent To Prepare a Supplemental Environmental Impact Statement for a Bison Management Plan at Yellowstone National Park, WY, MT, ID. scoping (notice of intent).
- **None** (National Park Service): Notice of Intent To Extend Concession Contracts at Yellowstone National Park. scoping (notice of intent).
- **None** (National Park Service): Yellowstone National Park Bison Management Plan (Final EIS). final.

From Athena by L3R. Sources: Federal Register; Hansen/UMD/Google/USGS/NASA Global Forest Change 2000-2024 (v1.12) (CC BY 4.0); USGS Protected Areas Database of the United States 4.1.

_Records as published by the agencies and Congress; a record not shown may still exist (only records naming a unit within 10 mi or the county are placed). Not legal advice._
```

## `school_lookup`

Use this when someone asks about a specific US school or college by name: grades, enrollment, test scores, tuition or graduation rates. One US public or private school or college by name, from U.S. Department of Education sources: a public school's grades, enrollment, students per teacher and programs beside its district and state, with test results where held; a private school's grades, enrollment and affiliation (no test scores exist); a college's enrollment, admission rate, tuition, graduation rate, earnings, debt, endowment and research spending. Give name (state and city narrow it); up to 3 matches. Or district for its summary and schools 10 a page. Facts only: no rating or ranking.

Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `city` | string | no | The city. |
| `district` | string | no | Instead of name: a school district's name or NCES id. |
| `name` | string | no | The school's or college's name. |
| `page` | integer | no | With district: the schools page. |
| `state` | string | no | Two-letter state. |

Give `name`, or `district`. Add `state` and `city` to narrow a name.

### Statuses

This tool has no `status` field. A result with no match has an empty `school_lookup.matches` and says why in `school_lookup.notes`.

### Response fields

- `school_lookup.asked`: what was asked.
- `school_lookup.matches[]`: up to 3 schools or colleges, each with its facts and sources.
- `school_lookup.districts[]`: the district summary for a public school, or for `district`, with its schools.
- `school_lookup.notes[]` and `sources`, and `attribution`.
- Private schools have no test scores. Test results are the share at or above the state's proficiency level, as published; compare a school with its district and state, not across states.

### Examples

**A university by name**

The college and the public school that carries its name (trimmed).

Call:

```json
{"name": "school_lookup", "arguments": {"name": "University of Texas at Austin", "state": "TX"}}
```

Card:

```markdown
### University of Texas at Austin

- The University of Texas at Austin: Austin, TX; Public; 4-year; 42,855 undergraduates; admission rate 27%; tuition and fees $11,656 in-state, $44,816 out-of-state; average net price $18,554; graduation rate 89% within 6 years; median earnings $81,694 10 years after entry; median debt at graduation $19,000; endowment $6.18 billion (FY2024, IPEDS); research spending $1.37 billion, $847.3 million of it federal (FY2025, NSF HERD)
- UNIVERSITY OF TEXAS AT AUSTIN H S: AUSTIN, TX; grades 9-12; 1,056 students; 37.6 students per teacher (district 37.6; state 14.9); free or reduced-price lunch 29% (district 29%; state 62%); Title I: Not a Title I school (2021-22); full virtual

_Facts as the Department of Education and state education agencies publish them; L3R does not rate or rank schools._

Sources: NCES Common Core of Data 2024-25; U.S. Department of Education College Scorecard (IPEDS); NCES IPEDS Finance; NSF NCSES HERD survey; EDFacts assessment files (ED Data Express).
```

## `schools_for_property`

Use this when someone asks which schools serve a US address or what schools are nearby. Schools for a US address or point, from U.S. Department of Education and state sources only: the public schools zoned for it (NCES boundaries where the district took part, else 'not held'), the nearest of each level, nearby private schools and colleges; each public school's grades, enrollment, students per teacher, lunch share and programs beside its district and state, with test results and the state's rating where held. Each with its address and property_key where held. Facts only: no rating or ranking.

Or give a point (lat and lon): the parcel holding it, else the nearest lot within 100 m (said as the nearest, with its distance: never an exact match), else the point's place. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `city` | string | no |  |
| `county` | string | no | County (for a parcel number). |
| `lat` | number, -90 to 90 | no | Latitude, WGS84 (with lon, instead of query). |
| `lon` | number, -180 to 180 | no | Longitude, WGS84. |
| `property_key` | string | no | A PROP- key from lookup_property. |
| `query` | string | no | Or one address or parcel identifier. |
| `state` | string | no | Two-letter state (for a parcel number). |
| `zip` | string | no |  |

Give `property_key`, `query`, or `lat` with `lon`. A point inside a parcel reads that parcel; a point in no parcel reads the nearest held lot within 100 m, said as the nearest with its distance, else the point itself and its place.

### Statuses

| Status | Meaning |
|---|---|
| `MATCHED` | Schools returned in `schools`. |
| `AMBIGUOUS` | More than one property fits. Add detail. |
| `UNMATCHED` | Nothing found. |

### Response fields

- `schools.nearest_public[]`: the nearest public school of each level, with distance in miles and its facts. Zoned schools appear where held; `schools.not_held[]` says when they are not.
- `schools.private[]` and `schools.colleges[]`: nearby schools and colleges with distance.
- `schools.districts[]`: the district's and state's figures. `schools.notes[]` and `sources`.
- `property_key`, `location`, `geography`, `match` and `attribution`.

### Examples

**An address with no zone data**

Zoned schools not held; nearest public school, private school and college (trimmed to one of each level).

Call:

```json
{"name": "schools_for_property", "arguments": {"query": "401 Congress Ave, Austin, TX"}}
```

Card:

```markdown
401 Congress Ave (listed as 108 E 4th St), Austin, TX 78701

Zoned schools: not held for this address (its district is not in NCES's attendance zone survey).

**Nearest public schools**
- Elementary: SANCHEZ EL (0.74 mi): AUSTIN ISD; grades PK-6; 479 students; 13.7 students per teacher (district 14.0; state 14.9); free or reduced-price lunch 90% (district 51%; state 62%); Title I: Title I schoolwide school (2021-22)

**Tests 2020-21** (state assessment, proficient or above; all students, all grades), pandemic year: see the note

| | School | District | State |
|---|---|---|---|
| Reading/ELA | 10-14% | - | 41.8% |
| Math | ≤5% | 33% | 36.6% |

**AUSTIN ISD** (TX, NCES district 4808940)
- Schools: 1 other (open schools, CCD)
- Enrollment: 72,272 students; 14.0 students per teacher; free or reduced-price lunch 51%
- Graduation rate (four-year, 2020-21): 93% (state 90.0%)

**Tests 2021-22** (state assessment, proficient or above; all students, all grades)

| | District | State |
|---|---|---|
| Reading/ELA | 54% | 51.1% |

_Its schools: school_lookup with district "AUSTIN ISD"._

**Private schools nearby**
- CATHEDRAL SCHOOL OF ST MARY (0.38 mi): AUSTIN, TX; grades PK-8; 153 students; 12.8 students per teacher; religious affiliation: Roman Catholic; coed; 171 days a year, 8 h 30 min a day; community: City, large

**Colleges nearby**
- The University of Texas at Austin (1.17 mi): Austin, TX; Public; 4-year; 42,855 undergraduates; admission rate 27%; tuition and fees $11,656 in-state, $44,816 out-of-state; average net price $18,554; graduation rate 89% within 6 years; median earnings $81,694 10 years after entry; median debt at graduation $19,000; endowment $6.18 billion (FY2024, IPEDS); research spending $1.37 billion, $847.3 million of it federal (FY2025, NSF HERD)

_Test results: all students, all grades tested, the share at or above the state's proficiency level, as published; a range such as '<5%' or '≥90%' is the published figure (small groups are shown as ranges for privacy). Each state sets its own test and cut scores: compare a school with its district and state, not across states._
_Facts as the Department of Education and state education agencies publish them; L3R does not rate or rank schools._

Sources: NCES Common Core of Data 2024-25; NCES Private School Survey 2023-24; U.S. Department of Education College Scorecard (IPEDS); EDFacts assessment and graduation rate files (ED Data Express); NCES IPEDS Finance; NSF NCSES HERD survey.
```

## `elections_for_place`

Use this when someone asks who won an election, how a place voted, ballot measures or upcoming elections for a US address, city, county or state. Official election results for one place or address: winners and vote shares for federal, state, mayoral, council and local offices and ballot measures, general elections 2020 on and the 2026 races from each state's own results (certified or unofficial as of a date); by county everywhere held, by precinct where an official boundary is held. From the states' certified returns (MIT Election Data and Science Lab, CC0). Ballot measures show shares only; a race with no majority in a runoff or ranked-choice state names no winner.

Also upcoming election dates, seats and deadlines from official calendars, read weekly; a seat is never inferred. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `office` | string | no | Which races, e.g. `president`, `governor`, `measures`, `mayor`, `local` or `all` (default the top races). |
| `place` | string | no | A county or city with its state, e.g. `Travis County, TX`. |
| `property_key` | string | no | Or a PROP- key. |
| `query` | string | no | Or one street address (its precinct where held). |
| `state` | string | no | Two-letter state. |
| `year` | string | no | One election year from 2018. |

Give `place`, `query` or `property_key`.

### Statuses

| Status | Meaning |
|---|---|
| `READ` | Results returned in `contests`. |
| `NOT_HELD` | No results held for this place with these choices. |
| `UNMATCHED` | The place or address was not found. |

### Response fields

- `contests[]`: each race with `year`, `office`, `kind`, `district`, `area` and `area_kind` (county or precinct), `votes_cast` and `results[]` (`name`, `votes`, `share`).
- `levels`, `county`, `county_fips`, and `precinct` with its official id and name where the answer is by precinct; `basis_note` says which.
- `turnout`, `cycles`, `sources` and `attribution`.
- Ballot measures show shares only. A race with no majority in a runoff or ranked-choice state names no winner.

### Examples

**Ballot measures in a county**

Denver County, Colorado, 2024.

Call:

```json
{"name": "elections_for_place", "arguments": {"place": "Denver County, CO", "office": "measures", "year": "2024"}}
```

Card:

```markdown
**Election results — Denver County, CO**
- 2024 Amendment 79 (Constitutional), Denver County: Yes 80.8%, No 19.2%
- 2024 Amendment 80 (Constitutional), Denver County: No 60.1%, Yes 39.9%
- 2024 Amendment G (Constitutional), Denver County: Yes 78.2%, No 21.8%
- 2024 Amendment H (Constitutional), Denver County: Yes 79.5%, No 20.5%
- 2024 Amendment I (Constitutional), Denver County: Yes 67.8%, No 32.2%
- 2024 Amendment J (Constitutional), Denver County: Yes 81.6%, No 18.4%
- 2024 Amendment K (Constitutional), Denver County: Yes 58.5%, No 41.5%
- 2024 Proposition 127 (Statutory), Denver County: Yes 56.9%, No 43.1%
- 2024 Proposition 128 (Statutory), Denver County: Yes 51.0%, No 49.0%
- 2024 Proposition 129 (Statutory), Denver County: Yes 57.0%, No 43.0%
- 2024 Proposition 130 (Statutory), Denver County: No 56.2%, Yes 43.8%
- 2024 Proposition 131 (Statutory), Denver County: Yes 53.8%, No 46.2%
- 2024 Proposition Jj (Statutory), Denver County: Yes 86.9%, No 13.1%
- 2024 Proposition Kk (Statutory), Denver County: Yes 74.1%, No 25.9%
Source: Colorado's certified returns as standardized by the MIT Election Data and Science Lab (Harvard Dataverse, CC0 1.0).
```

---

## `disruptions`

Use this when someone asks about recent outages, plant or refinery incidents, pipeline accidents, low rivers or disaster declarations in a US state or region. Disruption reports for one state or region over the last N days (default 7, at most 30), each dated, credited and tied to the facility, gauge or county it touches: refinery and plant releases, reactor trips, grid disturbances (DOE-417), pipeline incidents, low water and FEMA disaster declarations. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `days` | integer, 1 to 30 | no | The last N days (default 7). |
| `region` | string | no | Instead of state: gulf_coast, west_coast, east_coast, great_lakes, mississippi or ohio_valley. |
| `state` | string | no | Two-letter state, e.g. TX. |

Each answer ends with its source line; full credits are in `attribution`.

---

## `company_footprint`

Use this when someone asks what a public company has filed, where its US sites are, or its federal contracts, layoff notices or pipeline incidents. One company by ticker, SEC CIK or exact SEC name: SEC filings of the last 90 days and newest 8-K items, insiders' open-market totals (no person named), its US sites counted by source (OSHA filing records of warehouses: history, kept apart; industrial sites federal records tie to it or its subsidiaries, by state with the basis of each match; 10-K Schedule III properties), PHMSA pipeline incidents, federal contracts, WARN layoff notices, DOE clean energy investments and an equipment maker's backlogs, where held. Facts, not advice.

Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `company` | string | yes | A ticker (UNP), an SEC CIK or the company's exact SEC name. |

Each answer ends with its source line; full credits are in `attribution`.

---

## `industry`

Use this when someone asks about an industry's size, inputs and sites in the US, or which industries drive a state's or county's economy. One industry (a NAICS code or words, e.g. 'semiconductor') or one place (state, county with state, or FIPS): Census employment by industry, BEA value added and top inputs, GDP by industry, counts of industrial sites in the L3R facility spine, FDA drug establishments and DOE clean energy investments, where held. Site counts are of sites federal records name, not of all businesses. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `county` | string | no | A county name with state, e.g. `San Joaquin` (instead of fips). |
| `fips` | string | no | A 5-digit county FIPS code, e.g. 48453. |
| `industry` | string | no | A NAICS code (2 to 6 digits) or words, e.g. `cement`. |
| `state` | string | no | Two-letter state, e.g. TX. |

Each answer ends with its source line; full credits are in `attribution`.

---

## `infrastructure_operators`

Use this when someone asks who provides power, gas or water at a US address, or who runs a place's transit, roads, airport, port or hospitals. Who runs the infrastructure serving one US address (grid and wires utility, gas utility where mapped, water system, nearest highways, rail, airport, port and hospital), or for a city or county the bodies behind its power, water, transit, toll roads, airport, port and hospitals with their ownership type, each sourced. Anything not held is said as not held. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `city` | string | no |  |
| `county` | string | no | County name (for a parcel number). |
| `place` | string | no | Or a city or county with its state, e.g. `Abilene, TX`. |
| `property_key` | string | no | Or a PROP- key. |
| `query` | string | no | One street address or parcel identifier. |
| `state` | string | no | Two-letter state, e.g. TX. |
| `zip` | string | no |  |

Each answer ends with its source line; full credits are in `attribution`.

---

## `market_signals`

Use this when someone asks about the US economy: GDP growth, inflation, interest rates, jobless claims, the dollar, commodities, corporate bond yields, drought or farm markets. Public economic series on one topic, each figure with its date, the reading before and a year earlier, credited to its government publisher: rates_liquidity (Treasury yields, Fed balance sheet), macro (GDP, CPI, jobs, claims), commodities (CFTC, WASDE), fiscal, prices, credit (corporate bond yields), people, drought (a state or county), agriculture or global (with country). Facts as of each latest reporting period, not real time, forecasts or advice.

Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `topic` | string, one of `rates_liquidity`, `macro`, `commodities`, `fiscal`, `prices`, `credit`, `people`, `drought`, `agriculture`, `global` | yes | One topic. |
| `country` | string | no | Global: one country, e.g. Germany. |
| `fips` | string | no | Drought: a 5-digit county FIPS instead of state. |
| `limit` | integer, 1 to 50 | no | Rows, 1 to 50 (default 10). |
| `region` | string | no | A region or district where the topic's list takes one. |
| `state` | string | no | Two-letter state, e.g. TX. |

Each answer ends with its source line; full credits are in `attribution`.

---

## `debt_clock`

Use this when someone asks about US national debt, deficits, borrowing costs, tax revenue or debt per person. US federal debt and the figures around it, each the newest its publisher printed, with its date, the reading before, a year earlier and its source; no ticking estimates; projections only CBO's published ones. section: summary (default), debt, oil, revenue, spending, budget, security, money, reserves, people, prices, unfunded, tariffs, ratios (each divisor named), place (a government's debt and budget) or country (beside the US). Figures not held are named. Facts, not advice.

Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `country` | string | no | A country name or ISO3 code, e.g. Japan or JPN. |
| `place` | string | no | A city with its state (`Austin, TX`), a county or a GEOID. |
| `section` | string, one of `summary`, `debt`, `oil`, `revenue`, `spending`, `budget`, `security`, `money`, `reserves`, `people`, `prices`, `unfunded`, `tariffs`, `ratios`, `place`, `country` | no | One section (default summary). |

Each answer ends with its source line; full credits are in `attribution`.

---

## `world_for_country`

Use this when someone asks about a country outside the US: its strategic sites, minerals, mining licenses, energy, ports, trade, heritage, government, treaties, sanctions, or how G7 or BRICS compare. A country's strategic sites by kind from official records (labs, chip fabs, space sites, central bank, sovereign funds, megaprojects ...), and sections: minerals, subsurface, energy, grid queues (UK, AU, CA), ports, trade, government, treaties and US sanctions, economy, cern, research_funding, money, settlement, heritage, lists, drone. group compares G7, BRICS, NATO and others. 25 a page. One site, plant, port or castle: lookup_facility.

Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Sections

Give `section` for one section; leave it out for every section held for the country. With `group` instead of `country`, the members are compared side by side.

| Section | What it shows |
|---|---|
| `sites` | A country's strategic sites by kind |
| `us_military` | US military sites in the country |
| `own_defence` | The country's own defense sites |
| `french_forces` | French forces abroad |
| `foreign_bases` | Foreign bases in the country |
| `minerals` | A country's mine and refinery output and reserves |
| `energy` | A country's electricity, power plants and hydrogen |
| `ports` | A country's ports and throughput |
| `trade` | A country's trade partners and goods (CEPII BACI) |
| `drone` | A country's drone operator approvals and official delivery volumes |
| `research_funding` | EU grants, ITER, fusion funding |
| `cern` | CERN contribution, return, collaborations |
| `grid_connections` | UK, Australia, Canada grid queues and large loads |
| `energy_assets` | Power stations, interconnectors, pipelines (GB, AU, CA) |
| `power_wait` | Europe grid connection queues and large-load waits, as TSOs state them |
| `economy` | Oil and non-oil GDP |
| `subsurface` | EITI, mining licenses, geology |
| `heritage` | A country's heritage registers by type and protection, World Heritage |
| `government` | Form of government, offices, legislature |
| `treaties` | Treaties and US sanctions |
| `lists` | AML lists, income group, governance and corruption indices with dates |
| `money` | Policy rates, reserves, central bank, debt |
| `settlement` | Stablecoins, tokenized funds, settlement networks, payment systems, digital asset rules and licenses |
| `nuclear` | Rosatom's nuclear plants, overseas orders and uranium, as its report states |

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `country` | string | no | A country name or ISO code, e.g. Japan, JP or JPN. |
| `group` | string | no | Instead of country: G7, G20, BRICS, NATO, EU, OPEC, ASEAN ... (`World` with section money). |
| `kind` | string, one of `supercomputer`, `ai_factory`, `chip_fab`, `fusion_device`, `fusion_private`, `research_facility`, `accelerator`, `accelerator_study`, `experiment`, `research_computing`, `gov_lab`, `space_site`, `central_bank`, `polar_station`, `sovereign_fund`, `economic_zone`, `megaproject`, `desalination_plant`, `nuclear_plant` | no | One kind of site (default every kind). |
| `page` | integer, 1 to 40 | no | The page of sites (default 1). |
| `section` | string, one of `sites`, `us_military`, `own_defence`, `french_forces`, `foreign_bases`, `minerals`, `energy`, `ports`, `trade`, `drone`, `research_funding`, `cern`, `grid_connections`, `energy_assets`, `power_wait`, `economy`, `subsurface`, `heritage`, `government`, `treaties`, `lists`, `money`, `settlement`, `nuclear` | no | One section (default every section held). |

Each answer ends with its source line; full credits are in `attribution`.

### Example

```json
{"name": "world_for_country", "arguments": {"country": "Japan", "section": "money"}}
```

```markdown
### Japan
#### Money and central bank
- **Policy rate (BIS):** 1.25% (1 Dec 2026; Bank of Japan), up 0.75 points from 0.5% a year before; 5 years before -0.1%; 10 years before -0.1%; last moved 24 Sep 2026
- **Central bank total assets (BIS):** JPY 626.19 trillion (Oct 2026); $3.98 trillion (Oct 2026); 91.3% of GDP (2026-Q3)
- **Total reserves including gold (World Bank WDI):** $1.37 trillion (2025) (1 year before $1.23 trillion; 5 years before $1.39 trillion; 10 years before $1.23 trillion); excluding gold $1.25 trillion
- **Gold held (Ministry of Finance Japan):** 846.0 metric tons (27.200 million fine troy ounces, metric tons converted by L3R; Nov 2026)
...
```

---

## `supply_chain`

Use this when someone asks about US trade and freight: ports, shipping containers, rail, air cargo, river barges or border crossings. Freight and trade figures for one part of the US supply chain from federal and port sources, each dated and credited. mode: port (TEUs, trade by commodity), route (trade partners), rail (a Class I railroad's service, carloads), air (an airport's routes), river (barges, levels), lakes (Great Lakes cargo, Soo, Seaway), border (crossings at a land port), choke (a corridor against a year ago; 'Panama Canal' too), material (ports for an HS commodity), canal (Panama Canal), fda (drug establishments, import refusals) or clean_energy (DOE investments by state).

Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `mode` | string, one of `port`, `route`, `rail`, `air`, `river`, `lakes`, `border`, `choke`, `material`, `canal`, `fda`, `clean_energy` | yes | One mode. |
| `airport` | string | no | Air: a US airport code, e.g. `ATL`. |
| `city` | string | no | Rail: a city's yards; fda: a city. |
| `commodity` | string | no | Material: an HS code or lithium, graphite, battery; lakes: iron ore, coal, stone or grain. |
| `flow` | string | no | Imports (default) or exports. |
| `limit` | integer, 1 to 50 | no | Rows, 1 to 50 (default 10). |
| `port` | string | no | One port, e.g. `Long Beach, CA`. |
| `railroad` | string | no | Rail: one Class I railroad, e.g. `BNSF`. |
| `river` | string | no | A river, e.g. Mississippi. |
| `state` | string | no | Two-letter state, e.g. TX. |
| `year` | string | no | A full year held (default the newest) or `ytd`. |

Each answer ends with its source line; full credits are in `attribution`.

---

## `place_pulse`

Use this when someone wants to understand a US city or county: its economy, government spending, infrastructure or development. One US city or county in sections, each line dated and sourced: fiscal health, people, livability, economy now, industry and transport, infrastructure operators, housing and plans. A section with nothing held says so. Facts, not a score or advice. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `place` | string | yes | A city or county with its state, or a Census GEOID. |
| `state` | string | no | Two-letter state, when place does not carry it. |

Each answer ends with its source line; full credits are in `attribution`.

---

## `livability_for_place`

Use this when someone asks what it is like to live in a US city, county or neighborhood: parks, health, air quality, housing growth or public spending. Official figures for one US county or city, an address (its county and tract) or a named project with its year and point (homes permitted before and after; Seattle so far), each dated and sourced, side by side and never as cause and effect: parks (acres per 1,000 residents, ratings where surveyed), health (CDC PLACES beside state and US), air (EPA AirData), industry (TRI releases, AirToxScreen risk), contamination (spills, enforcement, ATSDR), housing growth (Census permits) and spending (SF Rec and Park). topics keeps to some.

Status READ, NOT_HELD or UNMATCHED. Facts only; no person is named. Give the lines asked (the whole card only when asked for everything) with its source line, legal notices and credits.

### Input

| Field | Type | Required | Description |
|---|---|---|---|
| `lat` | number, -90 to 90 | no | The project's latitude. |
| `lon` | number, -180 to 180 | no | The project's longitude. |
| `place` | string | no | A county or city with its state, or a county or place GEOID. |
| `project` | string | no | A named project for before and after (with year, and lat and lon or query). |
| `query` | string | no | Or one street address. |
| `radius_mi` | number, 0.1 to 3 | no | The project's radius, mi (default 0.5). |
| `topics` | array of strings, at most 7 | no | Only these sections. |
| `year` | integer, 1990 to 2100 | no | The project's year. |

Each answer ends with its source line; full credits are in `attribution`.

---

## Errors and refusals

| Case | What the client sees |
|---|---|
| More than one address or identifier, a list, or a semicolon, vertical bar, tab or newline in the input | A tool result with `isError: true` and a message, for example `one address or identifier per call; lists are not accepted`. |
| An input over 200 characters | `isError: true`: `at most 200 characters: one address or identifier per call`. |
| `census_for_area` with none or several of its inputs | `isError: true`: `give exactly one of address, property_key or geoid`. |
| `zoning_for_property`, `hazards_for_property`, `nearby_for_property`, `site_screen_for_property`, `energy_service_for_property` or `districts_for_property`, with none or both of `property_key` and `query` (and no `lat` and `lon`) | `isError: true`: `give exactly one of property_key (a PROP- key from lookup_property) or query (one address or parcel identifier)`. |
| `zoning_for_property` with `district` but no `city` | `isError: true`: `with district, give city (e.g. 'Tulsa, OK')`. |
| `districts_for_property` with `lat` and `lon` and also a property | `isError: true`: `give either a property (property_key or query) or lat and lon, not both`. |
| `lookup_facility` with `name` but no `state` | `isError: true`: `with name, give state (and city if known)`. |
| `nearby_for_property` with `limit` over 3 | `isError: true`, an input validation message that `limit` must be at most 3. |
| A malformed GEOID | `isError: true`: `a GEOID is 5 (county), 7 (place) or 11 (tract) digits`. |
| A JSON-RPC batch (an array body) | HTTP 400, JSON-RPC error `-32600`, `batches are not accepted`. |
| A request body over 16 KB | HTTP 413. |
| Over a rate limit | HTTP 429 with a `Retry-After` header and JSON-RPC error `-32029`. |
| A lookup that runs past 8 seconds | `status: UNMATCHED`, `reason: TIMEOUT`. Try again in a moment. |
| An internal failure | `isError: true`: `the lookup could not be completed; try again later`. |

Refused calls, for example:

```json
{"name": "lookup_property", "arguments": {"query": "1 Main St; 2 Main St"}}
```

```text
one address or identifier per call; lists are not accepted
```

```json
{"name": "zoning_for_property", "arguments": {"district": "RS-3"}}
```

```text
with district, give city (e.g. 'Tulsa, OK')
```
