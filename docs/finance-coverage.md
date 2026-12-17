# Finance coverage

The finance lists behind the Finance row in the [README](../README.md#coverage--limits). Each count is read from what `list_reference_data` serves, **as of December 16, 2026**; each figure carries the date its source gives. Lists grow as sources are added.

## Banks

| Topic | Coverage |
|---|---|
| Bank health | A US bank or holding company by exact legal name, RSSD, FDIC cert, LEI or SEC CIK: assets, deposits, uninsured deposits, capital, CET1 and leverage ratios, loans by type, net interest margin, return on assets, CRE concentration, unrealized securities losses, derivatives notional, family tree, mergers and branches. Call Reports and UBPR as of September 30, 2026, with the quarter and year before |
| Screens | 157 banks with at least $10B in assets, ranked by CRE concentration, net interest margin or unrealized securities losses as a share of tier 1 capital (September 30, 2026) |
| Holding companies | 144 large holding companies with assets, CET1 and leverage (FR Y-9C, September 30, 2026) |
| Deposit market share | Every bank's deposits, share and branches by state or metro, 2008 to 2026, with the five largest and HHI (FDIC Summary of Deposits, June 30 of each year) |
| Stress tests | 32 firms in the Federal Reserve's 2026 stress test, severely adverse scenario, beside the 2025 exercise |
| OCC reports | Derivatives and mortgage metrics (40 quarters to Q2 2026), shared national credits (1999 to 2025), interest rate risk, minority depository institutions and more |
| Card networks | Card networks and issuers with their identifiers and dated program changes from SEC filings |
| European banks | 57 banks: 31 universal banks, 13 neobanks and 13 US investment banks' EU and UK arms, with EBA capital figures (June 2025) and ECB size bands |
| Cross-border claims | US banks' claims on European countries and European banking systems' claims on the US (BIS, 2026-Q2); US banks' country risk claims (FFIEC E.16, March 31, 2026) |

## Licenses

639 crypto licenses and charters from regulators' registers, plus four payment and money services registers. 72 parent groups tie licensed entities to their group, from registers and GLEIF.

| Country or region | Register | Entries |
|---|---|---|
| EU and EEA | ESMA MiCA crypto-asset service providers | 423 |
| EU and EEA | ESMA MiCA e-money token issuers | 26 |
| EU and EEA | EBA payment and e-money institutions (PSD2) | 4,482 |
| Australia | ASIC financial services licensees | 6,490 |
| Australia | ASIC credit licensees | 3,907 |
| Canada | FINTRAC money services businesses | 8,306 |
| United States | OCC national trust banks (November 30, 2026) | 69 |
| United States | NYDFS virtual currency licenses | 12 |
| United States | NYDFS virtual currency and money transmitter licenses | 14 |
| United States | NYDFS limited purpose trust charters | 13 |
| Hong Kong | SFC virtual asset trading platforms | 19 |
| Dubai | VARA virtual asset service providers | 63 |

`licence_types` explains 59 license types, from MiCA and NYDFS licenses to OCC charters, state money transmitter licenses, Federal Reserve master accounts and GENIUS Act issuer paths: what each lets a firm do, what it does not, and its legal basis.

## Stablecoins and crypto

| Topic | Coverage |
|---|---|
| Reserves | USDC, USDT, PYUSD, USDP, RLUSD, USD1, GUSD and FDUSD, plus 31 coins from one issuer's own page, from issuers' filings and attested reports dated September 30 to November 30, 2026 |
| On-chain supply | Each coin's supply on the chains L3R reads, from the token contracts (December 16, 2026) |
| Redemption terms | As each issuer's published terms state them |
| Grades | Published grades such as S&P Global Ratings' stablecoin assessments, shown as given; L3R gives no grade |
| Issuer paths | 30 issuer companies and their GENIUS Act path, with the evidence held |
| License trees | Each issuer group's licenses and charters by country |
| Freezes | 14,041 freeze and seizure events from the token contracts since January 1, 2025 |
| Flows | Mints, burns and large transfers on the public chains, by day |
| Tokenized deposits and funds | 3 deposit tokens and pilots; 8 tokenized Treasury and money market funds from SEC filings |
| Agent payments | 13 AI agent payment protocols and products |

## Payments and settlement

| Topic | Coverage |
|---|---|
| Payment systems | 15 US payment systems with yearly volumes (Federal Reserve, BIS CPMI) |
| Payment rails | 10 rails, from ACH, FedNow, RTP, Fedwire and CHIPS to SEPA, SPEI, Pix and Faster Payments: operator, speed, hours, fees and volumes (December 12, 2026) |
| Remittance costs | The average cost of sending $200 to and from a country (World Bank), and by corridor with banks, money transfer operators and digital services side by side |
| Swift | Currency shares of payments on Swift, Swift's services and ISO 20022 adoption |
| Settlement networks | 3 institutional settlement networks and 36 central bank projects and CBDCs |

By country: [settlement and payment systems](global-coverage.md#settlement-and-payment-systems-216).

## Not covered yet

- UK FCA Financial Services Register
- Singapore MAS Financial Institutions Directory
- Hong Kong SFC public register of licensed persons
- FFIEC country exposure by bank (FFIEC 009a); only the E.16 totals above

## How to ask

| Question | Tool and arguments |
|---|---|
| One bank's health | `list_reference_data` list `bank_system_reports`, topic `bank`, entity `BANK OF HAWAII` |
| Banks by CRE concentration | `list_reference_data` list `bank_system_reports`, topic `cre_concentration` |
| Deposit share in a metro | `list_reference_data` list `bank_system_reports`, topic `deposit_market_share`, metro `Chicago` |
| Stress test results | `list_reference_data` list `bank_system_reports`, topic `stress_tests` |
| European neobanks | `list_reference_data` list `banks_europe`, kind `neobank` |
| Cross-border claims | `list_reference_data` list `banks_europe`, kind `claims` |
| Licenses in a country | `list_reference_data` list `crypto_licences`, country `Australia` |
| What a license allows | `list_reference_data` list `licence_types` |
| A stablecoin's reserves | `list_reference_data` list `stablecoin_reserves`, token `USDC` |
| Freezes for a coin | `list_reference_data` list `stablecoin_freezes`, token `USDT` |
| Sending money abroad | `list_reference_data` list `payment_rails`, kind `corridor`, country `US`, query `Mexico` |
| A country's payments | `world_for_country` with the country |
