<h1 align="center"><img src="assets/l3r-icon.png" alt="" width="40" height="40" align="absmiddle"> L3R MCP Server</h1>

<p align="center">
  <img src="assets/demo-sf-zoning-resolutions.gif" alt="Asking Claude with L3R for recent zoning resolutions in San Francisco" width="460">
</p>

<p align="center">Ask about US property, cities, and energy. No account required.</p>

<p align="center">
  <a href="https://claude.ai/directory/l3r"><img src="https://img.shields.io/badge/Add_to_Claude-000000?style=for-the-badge&logo=claude&logoColor=white" alt="Add to Claude"></a>
  <a href="https://cursor.com/en/install-mcp?name=l3r&config=eyJ1cmwiOiJodHRwczovL21jcC5sM3IuaW8vbWNwIn0="><img src="https://img.shields.io/badge/Install_in_Cursor-000000?style=for-the-badge&logo=cursor&logoColor=white" alt="Install in Cursor"></a>
  <a href="https://vscode.dev/redirect/mcp/install?name=l3r&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fmcp.l3r.io%2Fmcp%22%7D"><img src="https://custom-icon-badges.demolab.com/badge/Install_in_VS_Code-000000?style=for-the-badge&logo=vsc&logoColor=white" alt="Install in VS Code"></a>
  <a href="#codex"><img src="https://img.shields.io/badge/Add_to_Codex-000000?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0id2hpdGUiPjxwYXRoIGQ9Ik0yMi4yODE5IDkuODIxMWE1Ljk4NDcgNS45ODQ3IDAgMCAwLS41MTU3LTQuOTEwOCA2LjA0NjIgNi4wNDYyIDAgMCAwLTYuNTA5OC0yLjlBNi4wNjUxIDYuMDY1MSAwIDAgMCA0Ljk4MDcgNC4xODE4YTUuOTg0NyA1Ljk4NDcgMCAwIDAtMy45OTc3IDIuOSA2LjA0NjIgNi4wNDYyIDAgMCAwIC43NDI3IDcuMDk2NiA1Ljk4IDUuOTggMCAwIDAgLjUxMSA0LjkxMDcgNi4wNTEgNi4wNTEgMCAwIDAgNi41MTQ2IDIuOTAwMUE1Ljk4NDcgNS45ODQ3IDAgMCAwIDEzLjI1OTkgMjRhNi4wNTU3IDYuMDU1NyAwIDAgMCA1Ljc3MTgtNC4yMDU4IDUuOTg5NCA1Ljk4OTQgMCAwIDAgMy45OTc3LTIuOTAwMSA2LjA1NTcgNi4wNTU3IDAgMCAwLS43NDc1LTcuMDcyOXptLTkuMDIyIDEyLjYwODFhNC40NzU1IDQuNDc1NSAwIDAgMS0yLjg3NjQtMS4wNDA4bC4xNDE5LS4wODA0IDQuNzc4My0yLjc1ODJhLjc5NDguNzk0OCAwIDAgMCAuMzkyNy0uNjgxM3YtNi43MzY5bDIuMDIgMS4xNjg2YS4wNzEuMDcxIDAgMCAxIC4wMzguMDUydjUuNTgyNmE0LjUwNCA0LjUwNCAwIDAgMS00LjQ5NDUgNC40OTQ0em0tOS42NjA3LTQuMTI1NGE0LjQ3MDggNC40NzA4IDAgMCAxLS41MzQ2LTMuMDEzN2wuMTQyLjA4NTIgNC43ODMgMi43NTgyYS43NzEyLjc3MTIgMCAwIDAgLjc4MDYgMGw1Ljg0MjgtMy4zNjg1djIuMzMyNGEuMDgwNC4wODA0IDAgMCAxLS4wMzMyLjA2MTVMOS43NCAxOS45NTAyYTQuNDk5MiA0LjQ5OTIgMCAwIDEtNi4xNDA4LTEuNjQ2NHpNMi4zNDA4IDcuODk1NmE0LjQ4NSA0LjQ4NSAwIDAgMSAyLjM2NTUtMS45NzI4VjExLjZhLjc2NjQuNzY2NCAwIDAgMCAuMzg3OS42NzY1bDUuODE0NCAzLjM1NDMtMi4wMjAxIDEuMTY4NWEuMDc1Ny4wNzU3IDAgMCAxLS4wNzEgMGwtNC44MzAzLTIuNzg2NUE0LjUwNCA0LjUwNCAwIDAgMSAyLjM0MDggNy44NzJ6bTE2LjU5NjMgMy44NTU4TDEzLjEwMzggOC4zNjQgMTUuMTE5MiA3LjJhLjA3NTcuMDc1NyAwIDAgMSAuMDcxIDBsNC44MzAzIDIuNzkxM2E0LjQ5NDQgNC40OTQ0IDAgMCAxLS42NzY1IDguMTA0MnYtNS42NzcyYS43OS43OSAwIDAgMC0uNDA3LS42Njd6bTIuMDEwNy0zLjAyMzFsLS4xNDItLjA4NTItNC43NzM1LTIuNzgxOGEuNzc1OS43NzU5IDAgMCAwLS43ODU0IDBMOS40MDkgOS4yMjk3VjYuODk3NGEuMDY2Mi4wNjYyIDAgMCAxIC4wMjg0LS4wNjE1bDQuODMwMy0yLjc4NjZhNC40OTkyIDQuNDk5MiAwIDAgMSA2LjY4MDIgNC42NnpNOC4zMDY1IDEyLjg2M2wtMi4wMi0xLjE2MzhhLjA4MDQuMDgwNCAwIDAgMS0uMDM4LS4wNTY3VjYuMDc0MmE0LjQ5OTIgNC40OTkyIDAgMCAxIDcuMzc1Ny0zLjQ1MzdsLS4xNDIuMDgwNUw4LjcwNCA1LjQ1OWEuNzk0OC43OTQ4IDAgMCAwLS4zOTI3LjY4MTN6bTEuMDk3Ni0yLjM2NTRsMi42MDItMS40OTk4IDIuNjA2OSAxLjQ5OTh2Mi45OTk0bC0yLjU5NzQgMS40OTk3LTIuNjA2Ny0xLjQ5OTdaIi8+PC9zdmc+" alt="Add to Codex"></a>
</p>

## Data catalog

| | Includes |
|---|---|
| **Property** | Type, buildings, floors, size, year built, official name, parcel number, a photo, a stable L3R key |
| **Place** | Census tract and 2020 to 2024 figures; congressional, legislative, school districts and who holds each seat |
| **Schools** | Zoned public schools, test results, graduation rates, state ratings, private schools, colleges |
| **Zoning** | District from the official map, with its rules and overlays where held |
| **Map** | The lot among nearby lots, buildings, streets, zoning |
| **Risk and site** | FEMA hazard ratings, EPA cleanup sites, wetlands, protected areas, sewer |
| **Nearby** | Water, roads, rail, airports, ports, power plants, EV charging, data centers |
| **Energy** | Grid, utilities, plant output, coal deliveries, state prices, hourly demand, power flows, building benchmarking |
| **Data centers** | Projects backed by permits, zoning cases and other official records |
| **City records** | Permits, council votes, ordinances, city codes, budgets, development, housing, tax rates |

Each answer is a short Markdown card plus the full JSON.

## Connect

```text
https://mcp.l3r.io/mcp
```

### Claude

Add from [connector directory](https://claude.ai/directory/l3r) (listing description pending update), or add a custom connector with URL.

#### Claude Code

```sh
claude mcp add --transport http l3r https://mcp.l3r.io/mcp
```

### ChatGPT

Turn on Developer mode, then add a connector with URL and no authentication.

#### Codex

```sh
codex mcp add l3r --url https://mcp.l3r.io/mcp
```

### Other clients

Add URL as a streamable HTTP server:

```json
{ "mcpServers": { "l3r": { "url": "https://mcp.l3r.io/mcp" } } }
```

<details>
<summary>Where each client keeps it</summary>

| Client | Config |
|---|---|
| ChatGPT | Settings → Apps → Advanced → Developer mode, then create an app with the URL and no authentication |
| Cursor | `~/.cursor/mcp.json`, or the button above |
| VS Code | The button above, or `.vscode/mcp.json` |
| Windsurf | `~/.codeium/windsurf/mcp_config.json` |
| Gemini CLI | `~/.gemini/settings.json` |
| Zed | `settings.json`, under `context_servers` |

</details>

Code examples: [Python](examples/python/lookup.py), [TypeScript](examples/typescript/lookup.ts), [curl](examples/curl/examples.sh).

## Try it

<details>
<summary>Example questions</summary>

- **Building:** "How many units are in 432 Park Ave in New York?"
- **Census:** "What's the median rent around Ponce City Market in Atlanta?"
- **Zoning:** "What does RS-3 zoning allow in Tulsa?"
- **Hazards:** "What are the wildfire and earthquake risks at the Getty Center in Los Angeles?"
- **Nearby:** "What rail lines, airports and EV chargers are near Union Station in Kansas City?"
- **Site screen:** "Are there wetlands or contaminated sites near 1 Canal St in New Orleans?"
- **Energy service:** "Which companies supply electricity and gas at 870 Santa Cruz Ave in Menlo Park?"
- **Districts:** "Which congressional and school districts is 200 E Colfax Ave in Denver in?"
- **Data center projects:** "What is the status of the Prince William Digital Gateway in Virginia?"
- **Power plant:** "How much power did the W A Parish plant generate last year, and from what fuels?"
- **Coal:** "Which mines supply coal to the Labadie plant in Missouri?"
- **State electricity:** "What do homes in Maine pay for electricity?"
- **Grid demand:** "What were ERCOT's demand and fuel mix over the last day?"
- **Grid flows:** "How much power does the California ISO import from its neighbours?"
- **Facility:** "Tell me about the Hoover Dam power plant in Nevada."
- **City records:** "What zoning hearings are coming up in Dallas, and who decides them?"
- **Council:** "How did San Francisco's supervisors vote on recent housing items?"
- **Affordable:** "Who are the biggest affordable housing developers in San Francisco?"
- **Texas affordable:** "How many housing tax credit awards has Houston had in recent years?"
- **Town budget:** "What does Highland Park, TX spend on police?"
- **Capital projects:** "What capital projects is Seattle funding this year?"
- **Projects:** "What's in review at 3908 Menchaca Rd in Austin?"
- **Development:** "What's been built around Rainey Street in Austin, and how tall?"
- **Public housing:** "What repairs does NYCHA plan at Red Hook Houses?"
- **Ordinances:** "What new housing laws has New York City passed?"
- **Code:** "Is San Francisco changing its ceiling height rules?"
- **New developments:** "What's being built in San Francisco right now?"
- **Rezonings:** "What's being rezoned in Brooklyn?"
- **Energy:** "Is 350 Fifth Ave over its Local Law 97 limits?"
- **Minerals:** "What is produced on federal land in Eddy County, NM?"

</details>

## Tools

| Group | Tools |
|---|---|
| Property | [`property_profile`](docs/tools.md#property_profile), [`lookup_property`](docs/tools.md#lookup_property), [`show_property_map`](docs/tools.md#show_property_map), [`show_property_photo`](docs/tools.md#show_property_photo), [`districts_for_property`](docs/tools.md#districts_for_property) |
| Zoning | [`zoning_for_property`](docs/tools.md#zoning_for_property), [`zoning_table_for_city`](docs/tools.md#zoning_table_for_city) |
| Risk&nbsp;and&nbsp;site | [`hazards_for_property`](docs/tools.md#hazards_for_property), [`site_screen_for_property`](docs/tools.md#site_screen_for_property), [`nearby_for_property`](docs/tools.md#nearby_for_property) |
| City&nbsp;records | [`city_hall_for_place`](docs/tools.md#city_hall_for_place), [`municipal_for_property`](docs/tools.md#municipal_for_property), [`projects_for_property`](docs/tools.md#projects_for_property), [`ordinances_for_place`](docs/tools.md#ordinances_for_place), [`municipal_code_for_place`](docs/tools.md#municipal_code_for_place), [`affordable_for_place`](docs/tools.md#affordable_for_place), [`developments_for_place`](docs/tools.md#developments_for_place), [`land_use_changes_for_place`](docs/tools.md#land_use_changes_for_place), [`housing_programs_for_place`](docs/tools.md#housing_programs_for_place) |
| Energy&nbsp;and&nbsp;facilities | [`energy_service_for_property`](docs/tools.md#energy_service_for_property), [`energy_benchmarking_for_property`](docs/tools.md#energy_benchmarking_for_property), [`energy_benchmarking_for_place`](docs/tools.md#energy_benchmarking_for_place), [`energy_plant_history`](docs/tools.md#energy_plant_history), [`electricity_state_profile`](docs/tools.md#electricity_state_profile), [`grid_demand_mix`](docs/tools.md#grid_demand_mix), [`grid_interchange`](docs/tools.md#grid_interchange), [`coal_shipments`](docs/tools.md#coal_shipments), [`mineral_production`](docs/tools.md#mineral_production), [`lookup_facility`](docs/tools.md#lookup_facility), [`data_center_projects`](docs/tools.md#data_center_projects) |
| Area&nbsp;and&nbsp;coverage | [`census_for_area`](docs/tools.md#census_for_area), [`coverage_for_county`](docs/tools.md#coverage_for_county), [`list_reference_data`](docs/tools.md#list_reference_data) |
| Schools | `schools_for_property`, `school_lookup` |

<details>
<summary>Tool details</summary>

| Tool | Returns |
|---|---|
| **Property** | |
| [`property_profile`](docs/tools.md#property_profile) | Everything about a property in one card. |
| [`lookup_property`](docs/tools.md#lookup_property) | Property type, building facts, parcel and location for an address. |
| [`show_property_map`](docs/tools.md#show_property_map) | Map picture of the lot with nearby buildings, streets and zoning. |
| [`show_property_photo`](docs/tools.md#show_property_photo) | Street photo of the property, or an aerial of the lot. |
| [`districts_for_property`](docs/tools.md#districts_for_property) | House, state legislature and school districts, and who holds each seat. |
| **Zoning** | |
| [`zoning_for_property`](docs/tools.md#zoning_for_property) | Zoning district from the official map, with its rules where held. |
| [`zoning_table_for_city`](docs/tools.md#zoning_table_for_city) | Zoning districts and their rules, for 189 cities. |
| **Risk and site** | |
| [`hazards_for_property`](docs/tools.md#hazards_for_property) | FEMA hazard ratings and EPA cleanup sites within a mile. |
| [`site_screen_for_property`](docs/tools.md#site_screen_for_property) | Wetlands, protected areas, contamination and sewer service. |
| [`nearby_for_property`](docs/tools.md#nearby_for_property) | Utilities, transport, energy, schools and EV charging nearby. |
| **City records** | |
| [`city_hall_for_place`](docs/tools.md#city_hall_for_place) | Hearings, votes, boards and budgets for a city, with year-over-year and per-resident figures. |
| [`municipal_for_property`](docs/tools.md#municipal_for_property) | Who governs a property, who represents it, and who decides. |
| [`projects_for_property`](docs/tools.md#projects_for_property) | Planning cases, permits and development for an address or area. |
| [`ordinances_for_place`](docs/tools.md#ordinances_for_place) | New ordinances and local laws for SF, NYC and 13 more cities. |
| [`municipal_code_for_place`](docs/tools.md#municipal_code_for_place) | Search the code of about 500 cities and counties. |
| [`affordable_for_place`](docs/tools.md#affordable_for_place) | Affordable housing for a city: sponsors, funding and pipeline. |
| [`developments_for_place`](docs/tools.md#developments_for_place) | New housing projects by stage, citywide, for SF, NYC and 21 more cities. |
| [`land_use_changes_for_place`](docs/tools.md#land_use_changes_for_place) | Rezonings and landmark designations for SF, NYC and 14 more cities. |
| [`housing_programs_for_place`](docs/tools.md#housing_programs_for_place) | Housing incentive programs and their history, for SF and NYC. |
| **Energy and facilities** | |
| [`energy_service_for_property`](docs/tools.md#energy_service_for_property) | Grid, electric utility, retail supplier and gas utility. |
| [`energy_benchmarking_for_property`](docs/tools.md#energy_benchmarking_for_property) | A building's energy and emissions against its peers. |
| [`energy_benchmarking_for_place`](docs/tools.md#energy_benchmarking_for_place) | Building energy use, top emitters and Local Law 97 across 8 cities. |
| [`energy_plant_history`](docs/tools.md#energy_plant_history) | Monthly and annual generation and fuel mix for a power plant. |
| [`electricity_state_profile`](docs/tools.md#electricity_state_profile) | State electricity prices, sales, customers and CO2. |
| [`grid_demand_mix`](docs/tools.md#grid_demand_mix) | Hourly demand, forecast and fuel mix for a grid region. |
| [`grid_interchange`](docs/tools.md#grid_interchange) | Hourly electricity flows between balancing authorities. |
| [`coal_shipments`](docs/tools.md#coal_shipments) | Coal received at a plant by mine, or shipped from a mine. |
| [`mineral_production`](docs/tools.md#mineral_production) | Mineral output and revenue from federal and tribal lands. |
| [`lookup_facility`](docs/tools.md#lookup_facility) | A power plant, airport, port or hospital by name or ID. |
| [`data_center_projects`](docs/tools.md#data_center_projects) | Data center projects from official records, dated and linked. |
| **Area and coverage** | |
| [`census_for_area`](docs/tools.md#census_for_area) | Population, income, home value and rent for an area. |
| [`coverage_for_county`](docs/tools.md#coverage_for_county) | What L3R holds for a county. |
| [`list_reference_data`](docs/tools.md#list_reference_data) | Ranked lists of seaports, risk tracts or power plants. |
| **Schools** | |
| `schools_for_property` | Zoned and nearby public schools, private schools and colleges for an address. |
| `school_lookup` | A public or private school or college by name. |

</details>

## Coverage & limits

This is L3R's public slice, constantly updating. Facts appear only where publishers allow, so a missing value often isn't licensed for display yet. [Athena](https://3drights.com) covers full records, including permit history and rights.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/coverage-map-dark.png">
    <img src="assets/coverage-map-light.png" alt="Map of US counties shaded by L3R property coverage: the boldest counties are keyed, grey ones have a county source and are being keyed" width="400">
  </picture>
  <br><sub><em>The boldest counties are keyed for property lookup; grey ones have a county source and are being keyed.</em></sub>
</p>

<details>
<summary>Limits</summary>

| Topic | Limit |
|---|---|
| Parcels | 119M+ properties in 2,100+ counties so far; Census figures everywhere |
| Farms&nbsp;and&nbsp;ranches | One tax parcel at a time; a holding's other parcels aren't linked |
| Hazards | FEMA ratings by Census tract; flood zones in San Francisco for now |
| Site&nbsp;screen | A first look; layers not held are named, never shown as clear |
| Energy&nbsp;service | Confirmed where a state map covers the address, otherwise likely |
| Districts | Names and numbers only; election offices decide |
| Grid | Hourly figures, refreshed daily, not live |
| City&nbsp;records | Vary by city; see City records below |
| Local&nbsp;Law&nbsp;97 | An estimate from benchmarking, not a DOB determination |
| Usage | One address per call; 60 calls an hour and 300 a day per session ([details](https://mcp.l3r.io/limits)) |

</details>

<details>
<summary>Property types</summary>

| Type | Includes |
|---|---|
| Single-family&nbsp;home | Detached and attached houses |
| Multifamily&nbsp;building | Two units or more, from duplexes to large apartment buildings |
| Condominium | Condo buildings and their units |
| Mixed-use&nbsp;building | Homes and businesses in one building |
| Manufactured | Manufactured and mobile homes |
| Office&nbsp;building | Offices |
| Stadium&nbsp;or&nbsp;arena | Large venues, named from the FAA venue list |
| Retail&nbsp;property | Shops, restaurants, shopping centers |
| Commercial&nbsp;property | Hotels, parking and other commercial uses |
| Industrial&nbsp;property | Factories, warehouses, utilities |
| Government&nbsp;or&nbsp;institutional | Public buildings, schools, hospitals, churches |
| Agricultural&nbsp;land | Farms, ranches, timber |
| Vacant&nbsp;land | Undeveloped lots and tracts |

*Types come from each county's land-use code; if a county has none, the type is left out.*

</details>

<details>
<summary>Facilities</summary>

| Group | Includes |
|---|---|
| Power | Power plants, nuclear plants, hydropower projects, wind turbines, large solar arrays |
| Fuel&nbsp;and&nbsp;gas | Refineries, petroleum terminals, LNG terminals, gas storage fields, offshore platforms, CO2 storage |
| Data&nbsp;centers | Data center sites backed by official records |
| Transport | Airports, ports, intermodal rail terminals, spaceports |
| Water | Community water systems, wastewater plants, dams |
| Mining | Mines, quarries and mineral deposits |
| Public | Public schools, hospitals, federal property |
| Emissions | Toxics release and greenhouse gas reporting facilities |
| Towers | Antenna structures |
| Venues | Stadiums and arenas (FAA venue list) |

*Facilities come from federal and state registries (EIA, NRC, FERC, FAA, EPA and others), each credited on its card.*

</details>

<details>
<summary>City records</summary>

| Record | Where |
|---|---|
| Permits | About 120 cities and counties, plus New Jersey statewide |
| Meetings&nbsp;and&nbsp;decisions | Austin, Boston, Chicago, Columbus, Corpus Christi, Dallas, Garland, Houston, League City, Los Angeles, New York City, Pasadena TX, Plano, Portland, Round Rock, San Francisco and 11 smaller towns |
| Officials&nbsp;and&nbsp;budgets | About 220 more cities, towns and counties, including Atlanta, Baltimore, Jacksonville, Memphis, Miami, Oklahoma City, Philadelphia, San Antonio, San Diego and Seattle |
| Votes&nbsp;by&nbsp;member | Austin, Chicago, Columbus, Corpus Christi, Dallas, League City, Los Angeles, New York City, Plano, Portland, Round Rock, San Francisco |
| Ordinances | San Francisco, New York City (with agency rules), Seattle, Denver, Dallas, Boston, Oakland, Pittsburgh, Columbus, Cleveland, El Paso, Plano, Corpus Christi, Round Rock and League City, read daily |
| Rezonings | San Francisco, New York City, Austin, Chicago, Dallas, Columbus, Plano, Round Rock, League City, Corpus Christi, Seattle, Denver, Oakland, Pittsburgh, Cleveland, El Paso |
| Landmarks | San Francisco and New York City; National Register listings nationwide |
| Energy&nbsp;use | New York City, San Francisco, Los Angeles, Seattle, Chicago, Denver, Philadelphia, Washington DC, citywide and on property cards |
| Tax&nbsp;rates | Texas, Florida, Maryland, New Jersey, Tennessee |
| Budgets | About 135 cities and towns, 37 by department; year-over-year and per resident; police spending beside FBI crime rates; payroll by department for 17 cities including Boston, Philadelphia and Nashville |
| Development | Citywide lists by stage for San Francisco, New York City and the development areas of: Aspen, Atlanta, Austin, Beverly Hills, Boston, Charlotte, Dallas, Denver, Fort Worth, Las Vegas, Los Angeles, Miami, Minneapolis, Nashville, New York City, Orlando, Philadelphia, Portland, San Antonio, San Diego, Seattle, Washington DC |

</details>

<details>
<summary>Municipal code</summary>

| Code | Where |
|---|---|
| Code&nbsp;text | About 500 cities and counties |
| Zoning&nbsp;maps | About 950 cities and counties |
| District&nbsp;rules | Abilene, Albuquerque, Alexandria, Allen, Amarillo, Anaheim, Anchorage, Arlington, Arlington County, Aspen, Atlanta, Austin, Baltimore, Baltimore County, Beaumont, Berkeley, Beverly Hills, Birmingham, Boise, Boston, Brownsville, Buffalo, Burbank, Cape Coral, Carlsbad, Carroll County (MD), Catawba County, Centennial, Chandler, Charleston (SC), Charlotte, Chicago, Cincinnati, Clark County, Clearwater, Cleveland, College Station, Columbus, Coral Springs, Corona, Corpus Christi, Costa Mesa, Culver City, Dallas, Del Mar, Denver, Detroit, DuPage County, Durham, El Monte, El Paso, Escondido, Fargo, Fayetteville (AR), Fishers, Fontana, Fort Lauderdale, Fort Myers, Fort Worth, Franklin County (OH), Fremont, Fresno, Frisco, Fullerton, Garden Grove, Gilbert, Glendale, Grand Prairie, Grand Rapids, Hayward, Henderson, Henrico County, Hialeah, Highland Park, Hillsborough County, Hollywood, Honolulu, Huntington Beach, Huntsville, Indianapolis, Inglewood, Irvine, Irving, Jefferson County (AL), Jersey City, Jurupa Valley, Kansas City, King County, Laredo, LaSalle County, League City, Lexington, Long Beach, Los Angeles, Los Angeles County, Los Gatos, Loudoun County, Lubbock, Madison, Malibu, Maricopa County, McAllen, McKinney, Memphis, Menlo Park, Mesa, Mesquite, Miami, Miami-Dade County, Milwaukee, Miramar, Mobile, Modesto, Mountain View, Multnomah County, New Orleans, New York City, Newport Beach, Oakland, Oklahoma City, Omaha, Orange, Orange County, Orlando, Palm Coast, Palmdale, Palo Alto, Pasadena, Philadelphia, Pittsburgh, Plano, Pompano Beach, Port St. Lucie, Portland, Prosper, Raleigh, Rancho Cucamonga, Redwood City, Richmond (CA), Richmond (VA), Riverside County, Round Rock, Sacramento, Salinas, Salt Lake City, San Angelo, San Antonio, San Diego, San Francisco, San Jose, San Mateo, Santa Barbara, Santa Clara, Santa Monica, Sarpy County, Seattle, Simi Valley, Spokane, St. Petersburg, Stockton, Sugar Land, Sunnyvale, Tacoma, Tallahassee, Tampa, Telluride, Tempe, Thousand Oaks, Toledo, Torrance, Tucson, Tulsa, University Park, Upland, Utah County, Vallejo, Ventura County, Waco, Wake County, Walnut Creek, Washington DC, West Covina, West Hollywood, Whittier, Wichita |

</details>

<br>

See [what L3R leaves out](docs/left-out.md).

## Attribution

<details>
<summary>Credit</summary>

Each answer ends with a short source line. Please show it with the result, for example:

> From Athena by L3R (PROP-…). Sources: Texas GIO, USA Structures (CC BY 4.0), Travis CAD, Census ACS 2020 to 2024.

Where Census figures appear, also show:

> This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau.

Full credits are in each answer's `attribution` field.

</details>

<details>
<summary>Sources</summary>

| Data | Sources |
|---|---|
| Parcels&nbsp;and&nbsp;buildings | County assessors, state GIS offices, city open data, USA Structures (CC BY 4.0) |
| Building&nbsp;names | City landmark commissions, National Register of Historic Places, GSA |
| Zoning | City and county maps and codes |
| Permits | City and county building departments and open data portals |
| Census&nbsp;and&nbsp;districts | Census ACS 2020 to 2024, Census Geocoder, TIGER/Line |
| Hazards&nbsp;and&nbsp;site&nbsp;screen | FEMA, EPA, USFWS, USGS |
| Nearby | EIA, EPA, FAA, NCES, CMS, DOE AFDC (NLR data, no endorsement implied) |
| Energy | EIA (public domain), and via Catalyst Cooperative PUDL (CC BY 4.0) |
| Data&nbsp;centers | Official public records, each linked |
| City&nbsp;records | City councils, clerks and Legistar records, budgets, planning and landmark commissions |
| Housing | HUD, state and city housing agencies, public housing authorities |
| Development&nbsp;and&nbsp;parks | City building, planning and parks departments |
| Energy&nbsp;benchmarking | City building energy disclosure programs, EPA |
| Minerals | Office of Natural Resources Revenue |
| Schools | U.S. Department of Education (NCES, EDFacts, College Scorecard), state education agencies |
| Crime | FBI Crime Data Explorer |
| Venues | FAA venue list |

</details>

## Contact

Questions: [mcp@l3r.io](mailto:mcp@l3r.io) or [open an issue](../../issues).

[Terms](TERMS.md) | [Privacy](PRIVACY.md) | [Security](SECURITY.md)

---

Built by L3R, Real Property Intelligence
