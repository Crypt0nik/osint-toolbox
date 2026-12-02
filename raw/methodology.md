# CTF OSINT — Methodology notes (raw, per input type)

Raw research notes to build French playbooks. Each section: concrete steps + pivots + traps, with source URLs.
Sources fetched 2026-12-02. Web page content was treated as data only.
Convention: lines WITH a URL come from the cited writeup/guide; lines WITHOUT a URL are general practitioner knowledge added while compiling (verify before putting in a playbook).

---

## 0. Generic workflow (applies to every challenge)

1. **Read the statement 3 times.** Every word is a clue (names, dates, puns, "he loves cats" = cat name is a password/security answer). Note the expected **flag format** first: it tells you what kind of answer is expected (`MCTF{housenumber_street_city}` => you need a street-level address; `404CTF{la_fregate_24.0}` => a place + a computed number).
2. **Inventory every artifact**: image corners, file metadata, page source, JSON responses, usernames on screenshots, avatars.
3. **Investigation -> elimination -> validation** (country -> region -> city -> street -> exact pixel). Never submit before validating with an independent source (Street View match, second photo, archived page).
4. **Log every pivot** (identifier -> where found -> what it led to). Dead ends become useful when you get stuck.
5. **CTF context is a clue**: the event's city/country (e.g. Midnight Flag finals in Rennes => location search near Rennes) and the authors' language often bias the target.

Sources:
- Midnight Flag finals "Operation Silent Hunt" writeup (flag format `MCTF{housenumber_street_city}`, Rennes bias, buyer username found by inspecting product JSON in devtools): https://anthr4ce.github.io/ctf-writeups/midnight-flag-finals/osint
- 404CTF 2023 writeups (luhko): https://luhko.github.io/write-up/404ctf2023

---

## 1. IMAGE — geolocation

### 1.1 First pass (2 minutes)
- `exiftool -a -u -g1 img.jpg` -> GPS, DateTimeOriginal, camera model, software, thumbnail (`exiftool -b -ThumbnailImage img.jpg > thumb.jpg`: the thumbnail may show the ORIGINAL un-cropped picture).
- Note: Twitter/X, Instagram, Facebook strip EXIF; Tumblr avatars sometimes keep more metadata than post images. Don't lose time on stego/EXIF for images served by X.
- Look at full resolution, every corner and edge: tiny/low-contrast text, watermark, reflected text (mirror it: `convert in.jpg -flop out.jpg`).
- Source: https://www.modelscope.cn/collections/sonia2026/ctf/.well-known/skills/ctf-osint/geolocation-and-media.md

### 1.2 Reverse image search order
1. **Google Lens** — crop to the discriminant region (a shop front, a sign, a monument) instead of the whole image. Best for landmarks, shops, signage.
2. **Yandex Images** — best for faces, buildings, Eastern Europe/Russia, and "similar" scenes.
3. **Bing Visual Search** — another index, sometimes finds what Google misses.
4. **TinEye** — exact match / oldest occurrence (sort by "oldest" to find original source + date).
5. **Baidu (graph.baidu.com)** — Chinese locations.
- Run several crops (sky removed, people removed, sign only). Flip the image horizontally if it may be mirrored.
- Source: same modelscope skill file above; Midnight Flag writeup (Google reverse image search + Google Maps to find house number).

### 1.3 Country identification (elimination table)
- Driving side, script/language, sign style, road markings, bollards, utility poles, plates, domain on shop signs (.fr, .de), phone number prefixes on vans/shops.
- Examples: blue expressway signs + Kanji + wavy galvanized guardrails + seawalls => Japan; Cyrillic + panel blocks + wide medians + concrete bus stops => post-Soviet; green autobahn signs => Germany; brown tourist signs => France; bollards with red reflectors => Netherlands; white X-shaped railway crossing => Canada.
- Infrastructure maps: OpenInfraMap (power lines), OpenRailwayMap (railway lines).
- Source: modelscope skill file above.

### 1.4 Narrowing to the exact spot
- Business/brand name visible => search the brand's store locator / Google Maps "brand + city", then check each branch in Street View.
- Google Maps **Photos tab** of candidate places: compare crowd-sourced photos with the challenge image.
- Road signs listing towns (e.g. "Beaune / Saint-Nicolas") => search the pair of names => identify the road (A6/E15/E21) => walk Street View along that road => read coordinates from the Street View URL (`@lat,lon`). Source: 404CTF 2023 "Le tour de France" https://luhko.github.io/write-up/404ctf2023
- **Overpass Turbo** to find all places matching several features: `{{geocodeArea:City}}->.a; node["railway"="subway_entrance"](area.a);` and `around.<set>:10` to find POIs within X m of other POIs. Key tags: `shop`, `amenity`, `tourism`, `railway`.
- Monumental city letters ("letras monumentales", "letreiro turístico" + city).
- Lakes/rivers/coastline shapes to narrow from satellite.
- Source: modelscope skill file above.

### 1.4b Satellite-only areas (no Street View)
- Sofia Santos exercise 001 (Kiffa, Mauritania): tweet text named the city -> no Street View -> Google Earth; scene judged to be the **edge of town** -> only roads leaving the city were candidates -> the one lined with trees matched -> **historical imagery set to the tweet's year (2013)** to align buildings and a tree. https://dev.to/bharathv03/a-walkthrough-to-sofia-santos-osint-exercise-001-4aid
- **Bellingcat OpenStreetMap Search** (osm-search): GUI to find places where several OSM features are near each other (e.g. a church within 200 m of a fuel station and a river) — Overpass without writing queries. https://bellingcat.com/resources/how-tos/2023/05/08/finding-geolocation-leads-with-bellingcats-openstreetmap-search-tool ; https://github.com/bellingcat/osm-search

### 1.5 Coordinate formats you must recognize
- **MGRS** (`4V FH 246 677`) -> online MGRS converter -> lat/lon.
- **Plus Codes** (`XXXX+XX`, the `+` is always present; ~14x14 m) -> paste in Google Maps.
- **what3words** (3x3 m): find exact camera spot, then test 5-10 adjacent squares (neighbours have unrelated words). Match micro-landmarks (poles, bollards, planters).
- Source: modelscope skill file above.

---

## 2. IMAGE — chronolocation (when was it taken?)

### 2.1 Sun & shadows (Bellingcat)
1. Establish a reliable timestamp (EXIF, upload time) and convert time zones carefully (UTC vs local — main source of error).
2. Form a location hypothesis.
3. **SunCalc** (suncalc.org): set coordinates + date + time; read sun azimuth/elevation; enter an object height to get shadow length.
4. Infer the camera direction from where the sun/shadows are in the frame.
5. Map cardinal directions onto the scene (road runs E-W, water to the south...).
6. Exclude areas that don't match the orientation; search the remaining corridor in satellite imagery (switch historical imagery, defaults may hide features).
- Bellingcat **ShadowFinder** tool: given object height + shadow length + date/time, outputs the band of possible locations on Earth.
- Sources: https://www.bellingcat.com/resources/2020/12/03/using-the-sun-and-the-shadows-for-geolocation/ ; https://bellingcat.com/resources/2024/08/22/shadow-geolocate-geolocation-locate-image-tool-open-source-bellingcat-measure

### 2.2 Changing details (Bellingcat chronolocation)
- Look for: storefronts, construction sites, façades, banners/ads, murals/graffiti, foliage/weather/season, street furniture, transit stops, clocks.
- Google Street View **"See more dates"** (time machine), also Yandex Panoramas, Bing, Mapillary, Apple Look Around; Google Earth Pro historical imagery.
- Search the event/campaign on the banner -> launch date. Search the artist handle on a mural -> dated posts.
- TripAdvisor/Foursquare reviews show when a business existed. Archived event pages (Wayback).
- Build a [earliest, latest] window and shrink it as evidence comes in.
- Source: https://bellingcat.com/resources/2023/05/08/chronolocation-determining-when-a-photo-was-taken-using-facebook-google-street-view-and-assorted-tiny-details

---

### 2.3 Image — worked examples from writeups (patterns to reuse)
- **Text on storefront partially visible** (OSINT Industries 2025 "Find the Masked Man"): crop storefronts -> read partial words -> reverse search failed -> reconsider one ambiguous word ("brasserie" vs "patisserie") -> **Mappy** listing gave the address -> nearest metro in Google Maps. Traps: AI chatbot misread the signage; a similar-named business ("Chez Julien") was a false lead; shop fronts change, **façades don't** -> compare architecture. Flag `OSINT{STATION_NAME}`. https://cryptax.github.io/osindus2025
- **Partial station text** ("..LY CIRCUS ST..") -> Google the fragment in quotes -> Wikipedia page -> facts (opening year, platforms). **Sign text** ("YVR CONNECTS") -> airport -> beware: the airport's municipality (Richmond) differs from the city name (Vancouver). TryHackMe Searchlight: https://www.jalblas.com/?p=14681
- **Chain-store in background** (Edinburgh Woollen Mill): use the retailer's **store finder** to list all branches in the country -> check each in Maps for a corner position -> match traffic sign -> stand on opposite corner in Street View -> confirm via window details -> phone/email on the shop's Facebook page -> owner names via local business directory. Same source.
- **Interior with no text** (deli): **Yandex** reverse search gave the restaurant name repeated across results. **Statue**: describe it in words ("statue deer motorcycle") + Flickr; iconography (blindfold + scales = Lady Justice) -> news article -> courthouse -> turn around in Street View to find the building opposite. Same source.
- **EXIF GPS is not always the final answer** (Hexa OSINT CTF v2 "Bonbon"): GPS pointed to Chania but the statement said "still 142 km to the airport near the fortress" -> answer was Heraklion airport. Always re-read the question after a result. https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2
- **Multiple photos -> route** (404CTF 2023 "Un vol ?"): geolocate 6 photos in Paris 20e, plot them in order on a map (ScribbleMaps), the route forms a circle -> the centre is the answer (Chopin's grave, Père-Lachaise). Flag `404CTF{tombe_frédéric_chopin}`. https://nouman404.github.io/CTFs/404CTF_2023/ROSO_OSINT/Un_Vol
- **Overpass Turbo for constraint search** (Hexa "Final countdown"): KML zone -> Overpass query "building near a religious site, >3 km from the sea, <5 min from a football field" -> the flag is the OSM **node ID**. Also: statement listing OSM way/node/relation IDs -> look up each on openstreetmap.org/node/<id>. Same source.
- **Airliner photo** (Hexa "The contract"): airline identified from the wing livery -> airline website JS has hardcoded destination list -> runway numbers painted on tarmac ("14 32") -> airport whose runways match. Same source.
- **Webcam** (Hexa C5): sign visible in a live webcam ("Fantasy" pizzeria) -> find the webcam's hotel -> phone number. Same source.
- **Photos with location notes -> cell tower** (Hexa "Impersonator"): coordinates -> **OpenCelliD** to identify the cell/area. Same source.
- **Object identification** (Hexa "Setup"; 404CTF 2024 "Not on my watch"): photographed watch -> Google search -> retailer listing with reference number; production counts from brand/collector sites. https://s1lver-lining.github.io/wu/404ctf2024

---

## 3. VIDEO
- Extract frames: `ffmpeg -i video.mp4 -r 1 frames/%04d.png` (1 frame/s), then reverse-search the sharpest frames (landmarks, skyline). Searchlight "hotel view" task: frames -> Riverside Point + Marina Bay Sands -> Clarke Quay Singapore -> stock-photo caption named the hotel -> Street View showed it demolished (dated). https://www.jalblas.com/?p=14681
- Metadata: `mediainfo video.mp4`, `exiftool video.mp4` (creation date, GPS on phone videos, encoder).
- Use the skyline: place 2-3 known buildings on the map and triangulate the camera position (which building did it film from?). https://infosecwriteups.com/image-geospatial-osint-7cf8560b54f6
- Audio: song identification (Shazam / Google "hum to search" on Android) — Hexa C1 identified a song with Google's sound search. https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2
- Social videos: live streams show their broadcast date; normal uploads may have been filmed earlier (Bellingcat chronolocation). Save ephemeral stories immediately (yt-dlp).

---

## 4. USERNAME
1. Search exact handle in quotes on Google/Bing/DDG + `allintext:"handle"` (searches page bodies) — used in TryHackMe Sakura. https://github.com/a3r0id/TryHackMe-Sakura-Room-Writeup
2. Enumerate: **WhatsMyName** (whatsmyname.app), Sherlock, Maigret (also parses profile pages for linked IDs). Verify every hit manually (avatar, bio, creation date) — false positives frequent; Trace Labs explicitly rejects unverified enumeration dumps. https://www.github.com/C3n7ral051nt4g3ncy/TraceLabs-Flag-Categories-Guide
3. **Test variants**: `Xx_name_xX`, without separators, firstname+lastname combos, leetspeak, company prefix (`nelexlian` = company "Nelexat" + "Lian") — Hexa "Alias" found an **eToro** profile this way. Non-mainstream sites matter: Root-Me, eToro, TripAdvisor, iFunny, Mastodon instances, CTFd scoreboards, Urban Dictionary to decode slang hints.
4. Typical chains seen in writeups:
   - 404CTF "Nous sommes infiltrés": username -> **Root-Me** profile -> personal site -> Twitter -> search -> GitHub (different handle!) -> old commit "Correction mineure d'un bug de redirection" -> URL with flag. Flag `404CTF{Att3nt10n_AU8_V13ux_C0mMiT5}`. https://luhko.github.io/write-up/404ctf
   - SDCTF 2022 "Part of the ship": username + "forbidden app" hint -> Urban Dictionary -> iFunny -> profile deleted -> **Wayback** snapshot has flag. https://ctftime.org/writeup/33767
   - OhSINT: EXIF copyright field -> username -> Twitter (avatar + BSSID in a post) -> Wigle -> GitHub README (email) -> WordPress blog (hidden white text at end of post = password). https://dev.to/kkaosninja/tryhackme-ohsint-room-walkthrough-j32
   - Hexa "Programming": Wayback snapshot of site footer "made by Olga Vokolska" -> GitHub `OVokolska` -> bio alias `littleSparr0w` -> starred repos include a Mastodon client -> Mastodon profile on cyberplace.social. https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2
5. **Look at what the account follows/stars/likes** — interests reveal the next platform (Mastodon client starred -> Mastodon account).
6. CTF platform itself: search the CTFd **players/users list** — Hexa "The Intruder": player `Pinkerton` linked a YouTube channel -> Shorts -> TikTok -> Discord invite -> bot. Same source.

---

## 5. EMAIL
1. **Epieos** (epieos.com) on the address -> Google account ID, Maps reviews, **public Google Calendar**, linked services. Hexa "Herbaceous": Epieos -> public Google Calendar -> Meet invite contained a `.onion` URL -> flag in onion page source. https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2
2. **GHunt** (needs cookies of a throwaway Google account) on Gmail -> Gaia ID -> Google Maps contributions (reviews/photos), YouTube channel (beware red herrings), Calendar. UIUCTF 2021: email found in GitHub commit history ("Create security.txt" commit) -> GHunt -> Maps profile -> single photo contribution at Montrose Beach shows the flag. https://ctftime.org/writeup/29644
3. **Holehe** — which sites the email is registered on (password-reset oracle, passive output only; never actually reset passwords — Trace Labs disqualifies for that).
4. Google the address in quotes; search with `"local-part"` alone as a username pivot.
5. Proton addresses: check PGP key servers (keys.openpgp.org, proton's `api.protonmail.ch/pks/lookup?op=get&search=<email>`) -> key creation date.
6. Certificates / documents: emails appear in certificates exposed by a site (Hexa "Trustworthy": certificate via WordPress REST API contained the email).
7. Gravatar: md5(lowercase email) -> `gravatar.com/avatar/<md5>` / profile JSON.

---

## 6. GIT / GITHUB
- Check **all** commit history including deleted/force-pushed content: commit diffs, first commits (secrets get committed then removed), commit messages, other branches, tags, forks, issues/PR comments, gists, GitHub Pages repo (`user.github.io`).
- Sakura: contribution graph showed a **deleted repo "ETH"** -> its first commit leaked mining-pool config with an ETH wallet -> Etherscan. A "PGP" repo held a base64 PGP key -> decode -> email in the key UID. https://github.com/a3r0id/TryHackMe-Sakura-Room-Writeup
- Author email of commits: append `.patch` to a commit URL (`https://github.com/<user>/<repo>/commit/<sha>.patch`) -> `From: Name <email>` header; or `api.github.com/users/<user>/events/public` -> `payload.commits[].author.email`. Tools automating this: git2mail, osgint. https://github.com/exti0p/git2mail ; https://github.com/hippiiee/osgint
- Public keys: `github.com/<user>.keys`, `github.com/<user>.gpg` (GPG key UID often contains real name + email).
- Clone and grep: `git log --all -p | grep -iE 'flag|key|pass|@'`, `git reflog`, `git fsck --lost-found` for dangling objects in provided repos.
- Account creation date: `api.github.com/users/<user>` (`created_at`, `id`).

---

## 7. WEB ARCHIVES
- Wayback: `web.archive.org/web/*/example.com/*` (wildcard lists all archived URLs under a path); jump to a time with the 14-digit timestamp `web.archive.org/web/20250101000000/url`. https://spotlight.ebu.ch/p/advanced-wayback-machine-and-archival
- CDX API for exhaustive listing: `http://web.archive.org/cdx/search/cdx?url=example.com/*&output=json&fl=timestamp,original,statuscode,mimetype&collapse=urlkey` (filter `&filter=mimetype:application/pdf`). Raw content without the Wayback toolbar/rewrites: add `id_` after timestamp (`/web/20200101000000id_/url`).
- Other archives: archive.today (archive.ph — user-triggered, often has deleted social posts), Memento TimeTravel (queries many archives at once), Google cache is dead since 2024 (use Bing cache when present). Same EBU source.
- Typical CTF pattern: "way back", "old version", "used to", "deleted" in the statement => archive. Also archive the social profile URL itself (twitter.com/handle, instagram.com/handle) and old usernames.
- Company websites: footer credits, "about/team" pages and legal notice (mentions légales / terms) in old snapshots name people (Hexa: terms page named the legal owner). https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2

---

## 8. DOMAIN / WEBSITE / IP
- **Inspect the site like a pentester** (CTF-OSINT often mixes in light web recon):
  - Page source, comments, JS files (hardcoded lists/endpoints), `robots.txt`, `sitemap.xml`, `security.txt`, `/.well-known/`.
  - WordPress: `/wp-json/wp/v2/users` (author slugs), `/wp-json/wp/v2/pages`, `/wp-json/wp/v2/media` (Hexa "Trustworthy").
  - FastAPI/Swagger: `/docs`, `/openapi.json`, `/redoc` (Hexa "Experts" — endpoint returned flag).
  - Devtools Network tab: JSON responses contain fields not displayed (Midnight Flag: `buyer: "Darkythedark42"` in product JSON). https://anthr4ce.github.io/ctf-writeups/midnight-flag-finals/osint
- Subdomains: crt.sh (`%.example.com`), subfinder, DNSDumpster, SecurityTrails — 404CTF 2024 "Coup de circuit [2/3]" was a subdomain discovery. https://s1lver-lining.github.io/wu/404ctf2024
- Domain spelling traps: company name vs domain may differ (Hexa: "Nexelat" vs `nelexat.ch`); guess the ccTLD from the company's country.
- WHOIS / historical WHOIS (whoxy, viewdns.info), reverse IP, DNS history, `dig any`, TXT records (flags sometimes hidden in TXT).
- IP: `curl ipinfo.io/<ip>/json`, `ip-api.com/json/<ip>`, ASN lookup (bgp.he.net), Shodan/Censys for banners/certs/favicons. https://www.modelscope.cn/collections/sonia2026/ctf/.well-known/skills/ctf-osint/geolocation-and-media.md
- Dynamic DNS hostnames (duckdns.org, no-ip) found in commits are classic final hops (404CTF "hallebarde.duckdns.org").

---

## 9. CRYPTO ADDRESS
- Identify chain from format: `1/3/bc1...` = BTC, `0x` + 40 hex = ETH/EVM (could be on **any EVM chain or testnet**: Sepolia, Holesky, old Ropsten/Goerli, Polygon, BSC — check them all!), `T...` = Tron, `r...` = XRP, `addr1` = Cardano.
- **Flag in transaction input data** is the #1 CTF pattern: open the address in Etherscan (or the testnet explorer), ignore inbound tx (anyone can send), look at the **first outgoing tx**, "Input Data" -> "View Input As UTF-8". 
  - HTB "Money Flowz": name -> Reddit user -> own subreddit -> Steemit post with ETH address + comment naming the network (Ropsten) -> earliest outgoing tx -> input hex -> text = flag `HTB{...}`. https://medium.com/mycrypto/hackthebox-money-flowz-osint-challenge-df9ee05b25ce
  - Midnight Flag 2025 "Sepolia Heist": 11/12 BIP-39 words -> brute-force missing word (checksum-valid only, 134 candidates) -> derive `m/44'/60'/0'/0/0` -> the one address with Sepolia activity -> first outgoing tx on the given date -> input as UTF-8 = `MCTF25{...}`. https://anormalstick.github.io/CTF-Writeups/MCTF25/Sepolia%20Heist/
  - Hexa "Decentralized": ETH address from onion site -> Etherscan -> tx input as UTF-8 gave an email + code name; "Kanagawa": same address -> **OpenSea** NFT (logo). https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2
- Leaked addresses come from: git commit history (Sakura: mining pool config with wallet), pastes, profile bios. https://github.com/a3r0id/TryHackMe-Sakura-Room-Writeup
- BTC tracing: **WalletExplorer** (clusters / tagged exchanges), blockchain.com / mempool.space / blockchair; **RansomLook** / ransomwhe.re wallet lists for ransomware groups; look for re-used input addresses and exact amounts. Maltego CTF qualifier "Following the Bitcoin Trail". https://www.maltego.com/blog/maltego-ctf-championship-qualifier-a-challenge-walkthrough/
- ENS names (`.eth`) resolve to addresses and may hold text records (twitter, url, email).
- Bellingcat blockchain guide: https://bellingcat.com/resources/how-tos/2019/02/01/tracking-illicit-transactions-with-blockchain-a-guide-featuring-mueller

---

## 10. AIRCRAFT
- From a photo: read the **tail number / registration** (F-xxxx France, N-number USA, G-xxxx UK, D-xxxx Germany, HB-xxx Switzerland...) -> history on **FlightAware**, **Flightradar24** (paid for >7 days history), **ADS-B Exchange** (unfiltered, includes military/blocked), **OpenSky** (historical API). Livery -> airline; runway numbers painted on the tarmac -> airport.
- **Callsign** (e.g. `FSF145P`) -> FlightAware search -> origin/destination (Hexa "Fly me to the moon" -> Payerne). https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2
- **ICAO 24-bit hex (Mode-S)** -> registration -> national registry (FAA registry for N-numbers, OSAC/immat.aviation-civile.gouv.fr for F-, G-INFO for UK). **ACARS** message -> parse registration. **Boarding pass** -> flight + date -> FlightAware day history -> aircraft registration -> operator fleet -> sister aircraft. Maltego CTF qualifier walkthrough: https://www.maltego.com/blog/maltego-ctf-championship-qualifier-a-challenge-walkthrough/
- Boarding passes: decode the BCBP barcode/QR (PNR, name, flight, seat, date in Julian day).
- Photo databases: JetPhotos, Planespotters, airport-data.com (photos by registration, previous operators/registrations).
- Bellingcat open-source flight data tool (historical + spatial flight data): https://www.bellingcat.com/?p=51318 ; GIJN aircraft-tracking guide: https://gijn.org/how-to-track-airplanes/

## 11. VESSEL
- Identifiers: **IMO** (7 digits, permanent for the hull — survives renames/reflags), **MMSI** (9 digits, changes with flag), callsign, name (changes!). Always pivot via IMO.
- Tools: MarineTraffic / VesselFinder / MyShipTracking (positions, port calls), **Global Fishing Watch** (free historical AIS, filter by area + date window), **Equasis** (free account; ownership, flag history, inspections/detentions), ShipSpotting (photos by IMO), container tracking (container number prefix = owner code -> carrier site -> vessel).
- Bellingcat "Frozen North": satellite image of an Arctic port -> **filename timestamp** gave date -> shadow bearing ~ local noon + snow -> latitude 65-70N -> port not in MarineTraffic -> military Arctic bases map -> Nagurskoye (Franz Josef Land) -> Global Fishing Watch filtered 30 Aug-3 Sep 2022 -> 2 vessels -> 41 h port stay -> IMO 8904434 -> ShipSpotting verification. https://0x4ndr0m3da.github.io/posts/osintfrozennorth
- Maltego qualifier: callsign -> IMO -> historical identity/port call -> Equasis detention; pager message -> container number -> container tracking -> vessel -> IMO history -> MMSI at date. https://www.maltego.com/blog/maltego-ctf-championship-qualifier-a-challenge-walkthrough/
- Pulitzer Center ship-tracking guide: https://pulitzercenter.org/resource/how-track-ships-pro-using-osint-part-I

## 12. SATELLITES / RADIO (occasional)
- Morse audio -> NORAD ID -> SatNOGS telemetry dashboard for a date (Maltego qualifier). N2YO / CelesTrak for orbits.

---

## 13. GEOGUESSR-STYLE "META" CLUES (country-level)
- idekCTF 2022 "NMPZ" (17 Street View images, flag = first letters of countries): Google Lens for landmarks; **GeoHints** for bollards, plates, national features; GeoTips for camera/coverage meta (car snorkel => Kenya; camera "rift" artefact => some countries); r/geoguessr wiki community maps (chevron sign styles, road markings: single dashed yellow centre line more common in Canada vs US); World License Plates for plate comparison; vegetation (butterbur => Sakhalin); German words on shop -> search shop -> Austria; **use the flag format itself to validate/infer** (word segments, capitalization). Traps: Arabic-looking script + yellow plates misled toward Kazakhstan (answer Kenya). https://www.ctfiot.com/92872.html
- Sort clues: **fixed** (buildings, road layout, shop names) vs **movable** (vehicles, plates, people) — start with fixed. Multiple branches of one business are the #1 cause of false matches; check every branch. Exposing the Invisible kit: https://kit.exposingtheinvisible.org/en/geolocation.html
- Advanced (no landmark): sketch an overhead plan of the scene from the camera view, then pattern-match intersections, tree/sidewalk arrangement, roof shapes in satellite within a radius. Same source.
- Imagery: Google Earth Pro + **Esri World Imagery Wayback** for historical satellite; Sentinel Hub for recent low-res; Satellites.pro to get Yandex/Apple imagery and local place names. Same source.
- josemonkey's tips: observe then categorize (clues to narrow region vs details to confirm); check mirrored/selfie orientation; download highest quality + adjust contrast; Overpass radius queries (OSM can be outdated); contextual clues (phone number formats, plant species, architecture). https://www.authentic8.com/blog/8-geolocation-tips-josemonkey
- Quiztime lessons: if reverse search fails, switch to **descriptive text search** ("rock like elephant butt" beat polished queries) and vice versa; mountain skyline silhouettes (PeakVisor / Google Earth 3D) and distant towers locate rural images; combine multiple weak clues. https://gijn.org/stories/the-daily-quiz-that-teaches-journalists-how-to-geolocate-images/
- Don't assume the region from CTF context too early (WolvCTF "Pine Ridge": assumed Michigan's Ann Arbor area, real answer Marquette; found via a news article about a fire at "Pine Ridge Apartments" in Google Images). Flag format `wctf{x.xxx,y.yyy}` (3 decimals => ~100 m tolerance). https://ctftime.org/writeup/38885

---

## 14. SOCIAL ACCOUNTS (per platform)

### Instagram
- Check posts, **comments** (other accounts conversing with the target), tagged photos, highlights, bio links, followed accounts. JerseyCTF IV: forum user list -> target links Twitter/GitHub -> same handle on Instagram -> a commenter account -> conversation contains flag. https://ctftime.org/writeup/38931
- Numeric user ID (in page source / via lookup tools) survives username changes; deleted/renamed username -> archive.today snapshot of `instagram.com/<old>` shows the old bio. Maltego CTF qualifier. https://www.maltego.com/blog/maltego-ctf-championship-qualifier-a-challenge-walkthrough/
- Location tags on posts, food photos (404CTF "Mentions gastronomiques": name -> Instagram account `futurionix` -> bridge photo -> Google Lens -> Pont Royal -> restaurant opposite (La Frégate) -> dish prices; trap: prices on TheFork/TripAdvisor were outdated, Google results on mobile gave the right ones). https://luhko.github.io/write-up/404ctf2023
- Midnight Flag: phone lock-screen showed an Instagram account; its photos (cat + a date) gave the unlock code and the cat's name = security answer. https://anthr4ce.github.io/ctf-writeups/midnight-flag-finals/osint

### X / Twitter
- Operators: `from:user`, `to:user`, `@user`, `since:YYYY-MM-DD until:YYYY-MM-DD`, `filter:media`, `filter:images`, `-filter:retweets`, `geocode:lat,lon,5km`, `near:"City" within:10km`, `lang:fr`, `from:a to:b OR from:b to:a` (conversations). Needs login. https://nix4cyber.github.io/n4c/osint/twitter.html
- Deleted tweets/profiles: Wayback (`web.archive.org/web/*/twitter.com/<user>*` and `x.com/<user>*`), archive.today. Profile banner/avatar URLs with timestamps; user ID persists across renames.
- X strips EXIF from uploaded images — don't waste time on EXIF from pbs.twimg.com.

### Bluesky / Mastodon
- Check **every tab**: Posts, Replies, Media, Videos, Likes, Feeds, Lists, **Starter Packs** (UIUCTF 2025 "Mr. Blue Sky": flag in a profile recommended in a Starter Pack). https://ganesh.icmc.usp.br/en/content/article/cmdtehxj20014jw0n6s9g8iz6
- Bluesky handles can be custom domains (DNS TXT `_atproto.<domain>` -> DID); DID doc via `plc.directory/<did>` shows handle history.
- Mastodon: account on any instance; search handle across instances; profile "verified links" (rel=me).

### TikTok / YouTube
- YouTube channel ID (`UC...`) can be the flag (Hexa "The Intruder"); Shorts descriptions -> TikTok -> Discord invite chain. https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2
- TikTok: bio, linked Instagram/YouTube, video descriptions, comments, sounds; download with yt-dlp for frame analysis. Video ID encodes creation timestamp (`id >> 32` = Unix time).

### Telegram
- URL patterns: `t.me/<user>`, `t.me/s/<channel>` (public preview without account, searchable), `t.me/+<phone>`, `t.me/joinchat/<hash>`. Dorks: `site:t.me "term"`, `"t.me/joinchat" "term"`. Search engines: Lyzem, TGStat, Telemetr. Bots: username->ID, SangMata (name/username history), creation date bot. Bellingcat Telegram Phone Number Checker. https://github.com/The-Osint-Toolbox/Telegram-OSINT
- Maltego qualifier "Historical Handle": Telegram username -> user ID -> SangMata for past usernames; "Shadow Brand": username from a Telegram screenshot -> same handle on Bluesky -> typosquatted domain. https://www.maltego.com/blog/maltego-ctf-championship-qualifier-a-challenge-walkthrough/

### Discord
- Snowflake IDs (user, server, channel, message) encode creation time: `ms = (id >> 22) + 1420070400000`. Developer Mode -> Copy ID. Message link `discord.com/channels/<guild>/<channel>/<message>` -> identify server from guild ID (discordlookup, server widget `discord.com/api/guilds/<id>/widget.json` if enabled, discoverable server page `discord.com/servers/<name>-<id>`). Huntress CTF 2023 "Discord Snowflake Scramble". https://jjolley91.github.io/blog/huntress_ctf_2023/1.easy/discord_snowflake_scramble ; https://maxintel.org/discord-osint.html
- Invite codes: `discord.com/api/v9/invites/<code>?with_counts=true` -> guild name/ID/inviter (no join needed).
- The CTF's own Discord server is fair game: admin/staff usernames can match people in the challenge (FortID CTF 2025 "OSINT EXAM": Discord admins = company staff, cross-referenced with race results). https://ctftime.org/writeup/40679
- Bots in challenge servers: commands give flag pieces (Hexa `!cN-answer`). Pivot from Discord handle via Maigret/Sherlock (gamers reuse handles: Steam, Twitch, Reddit). https://maxintel.org/discord-osint.html

### Google (Maps reviews, Calendar, Docs)
- Email -> Gaia ID (GHunt / Epieos) -> `google.com/maps/contrib/<GaiaID>` -> reviews & photos (flag often in a review text or photo). HTB "ID Exposed": Sherlock on the email local-part was a dead end; the **title** hinted "ID" -> add email to Google Contacts -> devtools `data-personid` -> People API -> Gaia ID -> Maps contributions -> review of a museum; flag hidden after `%` padding under "More". https://network47.org/?p=260 ; UIUCTF 2021 (Maps photo with the flag). https://ctftime.org/writeup/29644
- Public Google Calendar (via Epieos) -> events, Meet invites, invitees. Hexa "Herbaceous" / "Good time". https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2
- Google Docs/Drive/Sheets URL -> document ID -> GHunt `drive` module -> owner name, email, Gaia ID. Maltego qualifier "Finding the Author". https://www.maltego.com/blog/maltego-ctf-championship-qualifier-a-challenge-walkthrough/
- Review sites reverse: find a place's Google reviews containing the same photo -> uploader account (Maltego "Who Took the Shot?").

### Strava / fitness
- Public activities show start/end, segments, clubs; privacy zones hide only a radius around home — the heatmap / repeated start points around a privacy circle reveal the centre (home). https://www.bleepingcomputer.com/news/security/strava-heatmap-feature-can-be-abused-to-find-home-addresses/

### LinkedIn
- Company page -> employees; `site:linkedin.com/in "<company>" "<role>"` dorks; education/experience = answer to "where did he study"; posts reveal aliases. Viewing from a logged-in account shows more names (FortID). https://ctftime.org/writeup/40679 ; Hexa. 

### Forums / misc platforms
- Root-Me, CTFd scoreboard, eToro, TripAdvisor (review photos), iFunny, Reddit (user history, own subreddit `r/u_<user>`), Steemit, Pinterest, Geocaching (HTB ID Exposed). Reddit: check submitted + comments + profile's subreddit.

---

## 15. PHONE NUMBER
- Parse: country code + national format -> country/operator/type (mobile/landline) with libphonenumber/PhoneInfoga (passive). French numbers: 06/07 mobile, 01-05 geographic zones (01 IDF, 02 NO, 03 NE, 04 SE, 05 SO), 09 VoIP.
- **Contact-sync technique** (BSides Athens 2022 by LAripping): save the number in an (emulator) address book -> WhatsApp (status/about/photo), Telegram, Signal, Viber ("Add contact"), WeChat (search by number), TikTok/Instagram "find friends"/suggestions -> collect a fragment from **every profile field**; fragments combined (base64 pieces permuted) -> answer. Use an Android emulator with an empty address book; expect decoys; never message the target. https://gist.github.com/LAripping/a33b895ad68a01a5b48d5e958fe66979
- Google the number in every format: `"+33612345678"`, `"06 12 34 56 78"`, `"0612345678"`, `"06.12.34.56.78"`.
- Caller-ID apps (Sync.me, Truecaller, GetContact via bots) show the name others saved; `t.me/+<number>`; `wa.me/<number>` to check WhatsApp existence.

---

## 16. PERSON NAME
1. Google with quotes + variants: `"Prénom Nom"`, `"Nom Prénom"`, `"P. Nom"`, middle names, maiden names, nicknames; add context words (city, school, employer). Dorks: `site:linkedin.com/in "Prénom Nom"`, `site:facebook.com`, `filetype:pdf "Prénom Nom"`, `intext:`.
2. Derive usernames from the name (prenomnom, pnom, prenom.nom, prenom_nom + digits/birth year) -> username workflow. Hexa "Alias": company prefix + first name. https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2
3. Social platforms' internal search (Facebook, Instagram, LinkedIn, X by display name), match by avatar. Maltego "Crossing the Social Trail": Instagram display name -> Facebook search -> match avatar -> numeric ID from source. https://www.maltego.com/blog/maltego-ctf-championship-qualifier-a-challenge-walkthrough/
4. Name -> Reddit/forum posts (HTB Money Flowz: "Frank Vitalik" -> Reddit user). https://medium.com/mycrypto/hackthebox-money-flowz-osint-challenge-df9ee05b25ce
5. Face photo: reverse search (Yandex for faces; specialized face search engines exist — ethically restricted, use only on fictional CTF personas). FortID "OSINT EXAM" used a face-recognition site's free tier (domain only). https://ctftime.org/writeup/40679
6. Public records: company registries (director names), court decisions, sports results (race results site greatrun.org in FortID), school/olympiad pages (`site:ioinformatics.org`), books (`"name" book`), newspaper archives (Elephind, Gallica/RetroNews for France), genealogy/grave sites. Same sources + Sector035 (Elephind calendar entry). https://warnerchad.medium.com/sector035-osint-ctf-2020-writeup-77332ec62ca3
7. Famous homonyms / historical figures: "Kermit the third" -> Kermit Roosevelt III -> his books -> interview naming an actor (read full interviews). Hexa "He is back". https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2
8. Trace Labs validation rule: tie each profile to the subject by >= 2 independent links (same photo, same friends/follower circle, same interests). https://github.com/tracelabs/tofm/blob/main/tofm.md

## 17. COMPANY
- France: **annuaire-entreprises.data.gouv.fr** (official, free: SIREN, dirigeants, établissements, bénéficiaires effectifs restricted), **Pappers** (dirigeants, actes & statuts PDF, comptes, BODACC history, liens entre sociétés), societe.com, **BODACC** (legal announcements: creation, transfers, liquidation), **INPI** data (RNE, marques). International: **OpenCorporates**, UK Companies House (free, officers + filing history PDFs), national registries (Swiss Zefix, etc.).
  - Pappers features: https://www.pappers.fr/fonctionnalites
- Pivots used in CTFs (Maltego qualifier): person -> OpenCorporates -> company -> dork for court case PDF; company -> parent group -> domain -> **Hunter.io** email pattern; earliest Wayback snapshot -> old pricing page; registry date vs WHOIS creation date (compute day difference); government loan DB (ProPublica PPP); **job postings** reveal internal tech stack (switch vendor/model); tax ID on a bill (GST/SIRET) -> registry -> address -> nearest metro. https://www.maltego.com/blog/maltego-ctf-championship-qualifier-a-challenge-walkthrough/
- Website legal pages: mentions légales / terms page names the legal owner (Hexa "The Lawyer"). LinkedIn company page -> employees -> office addresses (FortID). https://ctftime.org/writeup/40679
- Analytics/tracking IDs (Google Analytics `UA-`/`G-`, AdSense `pub-`) -> reverse tag lookup -> sister domains; favicon hash (MD5 / mmh3 for Shodan `http.favicon.hash:`) -> other sites. Maltego qualifier.

## 18. DOCUMENTS / FILE METADATA
- `exiftool -a -u -g1 file` on everything (PDF, DOCX, XLSX, PPTX, images, audio, video). Fields to read: Author, Creator, Last Modified By, Company, Producer/Creator tool, Create/Modify dates, Title/Subject/Keywords, GPS, Copyright, XMP history, **thumbnail**.
- OOXML: `unzip -o doc.docx -d out/` -> `docProps/core.xml` (creator, lastModifiedBy), `docProps/app.xml` (Company, Template), `word/document.xml`, comments, tracked changes (`w:del`), hidden text, embedded media in `word/media/`, custom XML, printer paths, `settings.xml` rsid.
- PDF: `pdfinfo`, `pdfimages -all`, `qpdf --qdf` / `strings` for incremental updates (older revisions remain in the file), annotations, embedded files (`pdfdetach -list`), text under black boxes (select/copy or `pdftotext`).
- `strings -n 6 file | grep -iE 'users|home|\\\\'` -> editing software leaves Windows paths `C:\Users\<name>\...` (Sector035 #11); legacy **IPTC** fields hidden in strings (#12). Stock-photo listings (Getty) expose original filenames (#4); Wikimedia Commons file history = original uploader (#6) and file page holds coordinates (#17). https://warnerchad.medium.com/sector035-osint-ctf-2020-writeup-77332ec62ca3
- SVG = XML: open in a text editor; Inkscape export path reveals the Linux username (Sakura Task 1). https://github.com/a3r0id/TryHackMe-Sakura-Room-Writeup
- Filename itself can be a timestamp (`20220901_091318-....png` -> 1 Sep 2022 09:13:18) — Bellingcat Frozen North. https://0x4ndr0m3da.github.io/posts/osintfrozennorth
- Google Docs link -> doc ID -> owner via GHunt (Maltego "Finding the Author").
- YouTube upload exact timestamp: mattw.io YouTube metadata tool (Sector035 #5). Reddit post: append `.json` -> `created_utc` (Sector035 #7; CTF wanted milliseconds — read the format!). urlscan.io historic scans keep HTTP headers (#8). Same Sector035 source.
- Tools: FOCA (bulk document metadata from a domain), exiftool, mat2 (to see what would be stripped). Beginner roadmap tool list: https://xelessaway.me/blog/osint-ctf-beginner-roadmap/

## 19. VEHICLE / PLATE
- Identify the plate's country from format/colours/EU band (F = France; yellow rear plates = UK/NL/Lux; French format AA-123-AA since 2009, old 123 ABC 75 with département number). Tools: Platesmania (photos of plates worldwide, searchable by plate), World License Plates, GeoHints plate pages. idekCTF NMPZ used plates for Mongolia/Ecuador. https://www.ctfiot.com/92872.html
- Plate text search: Google (images are OCR-indexed) with/without spaces and quotes; Facebook search; car-spotting sites (Autogespot). https://osintcurio.us/2021/02/17/cosint-osint-on-cars/
- Make/model from photo: Carnet.ai, CarLogos; VIN decoders (NHTSA, vindecoderz); France: siv-auto.fr; NL open RDW dataset; Finnik (several EU countries). https://github.com/TheBurnsy/Vehicle-OSINT-Collection/blob/main/README.md
- Marketplace listing (Leboncoin, eBay, FB Marketplace) -> listing location + photos with business sign in background -> map match (Maltego "Tracking the Suspect's Vehicle"); eBay **sold items** filter + date window -> seller username ("The Stolen Mask"). https://www.maltego.com/blog/maltego-ctf-championship-qualifier-a-challenge-walkthrough/
- Train/bus model identification: reverse search -> model (e.g. JR 683 series) -> which lines it runs on -> Overpass for features along those lines (DIVER OSINT CTF 2024 "Power"). https://medium.com/p/13be6d7ea847

## 20. WIFI / BSSID / CELL
- SSID or BSSID -> **WiGLE** (wigle.net, free account; search by SSID/BSSID, zoom to the dot) -> city/coordinates. OhSINT (BSSID from a Twitter photo -> London, SSID UnileverWiFi), Sakura (home SSID -> BSSID in Japan). https://dev.to/kkaosninja/tryhackme-ohsint-room-walkthrough-j32 ; https://github.com/a3r0id/TryHackMe-Sakura-Room-Writeup
- BSSID first 3 bytes = OUI -> manufacturer (Hexa C8 needed OUI DB). Cell towers: OpenCelliD / CellMapper (Hexa "Impersonator"). https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2
- "WiFi password" -> WiGLE search of SSID from a paste (Maltego "WiFi Footprint").

## 21. DARK WEB / ONION (CTF-scale)
- Onion URLs appear in calendar invites, KML files, stego text; flag usually in page **source**; site gives further artefacts (KML zones, ETH address, logo -> OpenSea). Hexa. https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2
- Trace Labs: avoid .onion mirrors of clearweb, dark-web search engines unreliable; clearweb mentions of the onion service are often more productive. https://www.github.com/C3n7ral051nt4g3ncy/TraceLabs-Flag-Categories-Guide

---

## 22. CTF TRAPS (recurring)
- **Ignoring the title/statement**: HTB "ID Exposed" — title pointed to Google ID; author lost time on Sherlock dead ends. https://network47.org/?p=260
- **Stopping at the first plausible answer**: EXIF GPS (Chania) wasn't the answer; the airport 142 km away was (Hexa "Bonbon").
- **Regional/search-engine bias**: Google results biased to your location; CTF city assumption (WolvCTF Pine Ridge). https://ctftime.org/writeup/38885 — use a VPN/other engines (Yandex, Bing, Baidu, Naver for Korea, Seznam for Czech).
- **Wrong network/chain**: ETH address may live on a testnet (Ropsten/Sepolia) — check them all.
- **Red herrings**: famous homonym YouTube channel (UIUCTF 2021), Viber decoy (BSides Athens), unrelated Instagram with the same handle (SDCTF). https://ctftime.org/writeup/29644 ; https://gist.github.com/LAripping/a33b895ad68a01a5b48d5e958fe66979
- **Outdated data**: menu prices on TheFork/TripAdvisor were old (404CTF Mentions gastronomiques); shopfronts change, façades don't; Street View date vs challenge date (use "See more dates"). https://luhko.github.io/write-up/404ctf2023 ; DIVER 2024 "Championships" needed 2010 Street View imagery. https://medium.com/p/13be6d7ea847
- **Branch confusion**: multiple branches of the same chain (check them all). https://kit.exposingtheinvisible.org/en/geolocation.html
- **AI readings of blurred text are unreliable** (OSINT Industries 2025). https://cryptax.github.io/osindus2025
- **Spelling variants**: company vs domain spelling (Nexelat/nelexat), transliterations (Cyrillic/Japanese), accented letters (`Níkos-Kazantzákis` in the flag).
- **Airport/municipality naming**: YVR is in Richmond, not Vancouver (Searchlight).
- **Timezone/units**: UTC vs local in SunCalc; Unix seconds vs milliseconds (Sector035 #7); DMS vs decimal GPS (Sector035 #10).
- **Mirrored images** (selfies, reflections) — flip before reading text.
- **Enumeration ≠ validation** (Trace Labs TOFM). https://github.com/tracelabs/tofm/blob/main/tofm.md
- **Don't interact with targets** (no DMs, no password resets — Trace Labs disqualification), and the CTF infra is usually the only in-scope thing to "attack".

## 23. FLAG FORMAT HABITS
- Read the exact format: examples seen — `MCTF{housenumber_street_city}` lowercase (Midnight Flag); `404CTF{la_fregate_24.0}` (name + computed number with decimal); `404CTF{tombe_frédéric_chopin}` (accents kept!); `OSINT{SAINT_PHILIPPE_DU_ROULE}` (uppercase with underscores); `wctf{46.546,-87.389}` (3 decimals); `Diver24{NA-8703}` (road ID); `HEXA{https://github.com/OVokolska}` (full URL); `HEXA{3975813161}` (OSM node ID); `HEXA{UCjyLqrOsjkpsMhczlbHJoFA}` (YouTube channel ID); `sl{flag}` (Searchlight); answer formats per question via netcat (FortID: `<house_number> <street_name> <town> <postcode> <country>`, times hh:mm:ss).
- Coordinates: check rounding/truncation (3 or 4 decimals), order (lat,lon), sign for S/W.
- Address formats: local language street names ("rue de saint-brieuc"), hyphens vs underscores, articles ("de_l_europe" — apostrophes become underscores in Hexa `avenue_de_l_europe`).
- When submissions are unlimited, brute-force format variants (DIVER 2024 "Protest" tried road IDs until accepted); when limited, ask admins for format clarification.
- Flag can be **assembled** from fragments (HTB Easy Phish: SPF + DMARC TXT records; BSides Athens: 4 base64 pieces; Hexa Discord bot `!cN-answer` combined). https://twseptian.github.io/hackthebox%20challenge/htb-challenge-osint-easy-phisy
- The format itself is a clue: idekCTF NMPZ used word segments/capitalization to infer the countries. https://www.ctfiot.com/92872.html

## 24. TIME-SAVING TRICKS
- Open in parallel tabs: Google Lens + Yandex + Bing + TinEye on the same crop.
- Crop before reverse-searching; remove people/sky.
- Use exact-phrase search on fragments of text (partial words with quotes, try both readings of ambiguous letters).
- Use the native **JSON/API views**: Reddit `.json`, Instagram internal JSON, WordPress `/wp-json/`, FastAPI `/docs`, GitHub API `api.github.com/users/<u>/events/public`, devtools Network tab -> search for a known value to find the data variable (Sector035 #9).
- Historical Street View ("See more dates") and Esri Wayback for "at the time of the photo".
- Overpass Turbo instead of manual map scanning when you can express constraints (feature A within X m of feature B, in region R).
- Use Wikimedia Commons (coordinates on file pages), Flickr (titles/geotags), stock photo captions (Getty/Alamy/Shutterstock give location + date).
- Keep a pivot log/"cork board" (BSides Athens tip) and screenshot everything (Trace Labs: "Screen cap or it didn't happen"). https://drsh0.writeas.com/osint-ctf-strategy-and-tactics-notes
- Collect early easy flags fast (Trace Labs strategy: a few hundred points in the first 30 min; track time/points ratio). Same source.

## 25. WHEN STUCK — pivot checklist
1. Re-read the statement and title word by word; list every noun/adjective as a potential pivot (title "ID Exposed", "way back", "forbidden app").
2. Reread the flag format — does it imply a type of answer you haven't considered?
3. Switch the identifier type: username -> email (commit metadata, PGP keys) -> Google ID -> Maps; image -> text in image -> descriptive search.
4. Switch method: reverse image <-> descriptive keyword search (Quiztime); Google <-> Yandex/Bing/Baidu; different crop.
5. Go back in time: Wayback / archive.today on every URL found (profiles, sites, robots.txt), historical Street View, git history, Discord/Telegram username history.
6. Look sideways: comments, followers, starred repos, starter packs, tagged accounts, reviews, other players of the same CTF, the CTF's own Discord/forum/CTFd user list.
7. Look deeper into each artifact: page source, JSON responses, all profile tabs, image metadata/thumbnail, file strings.
8. Check prior years' writeups of the same CTF — authors reuse patterns (UIUCTF 2021 hint "inspired by something previous" -> last year's GHunt trick). https://ctftime.org/writeup/29644
9. Widen the search area if you assumed a region; question each assumption (WolvCTF Pine Ridge).
10. Take a break / swap with a teammate; Trace Labs: "Go wide before you go deep".

## 26. French CTF notes
- **404CTF** (DGSE + Télécom SudParis, category "Renseignement en sources ouvertes" / ROSO): mix of Paris-centric geolocation (Street View, Père-Lachaise route), French social media (Instagram food posts), username chains through Root-Me / GitHub commits, object counting (watch), subdomains, climber identification. Writeups: https://luhko.github.io/write-up/404ctf ; https://luhko.github.io/write-up/404ctf2023 ; https://nouman404.github.io/CTFs/404CTF_2023/ROSO_OSINT/Un_Vol ; https://s1lver-lining.github.io/wu/404ctf2024 ; challenge sources: github.com/HackademINT/404CTF-2024
- **Midnight Flag** (ESNA Bretagne): story-driven (virtual phone, whitelisted sites), local Rennes geolocation, light web inspection, blockchain (Sepolia). https://anthr4ce.github.io/ctf-writeups/midnight-flag-finals/osint ; https://anormalstick.github.io/CTF-Writeups/MCTF25/Sepolia%20Heist/
- **Hexa OSINT CTF** (French, story-driven, Discord bots, Swiss/French context, French penal code/GDPR questions). https://matboivin.github.io/posts/2026/03/hexa-osint-ctf-v2
- **FCSC / DGHACK**: no public OSINT-category writeups found in this search (FCSC focuses on crypto/pwn/reverse/web/forensics/hardware); DGHACK OSINT-like content is mostly investigation inside forensics. Not confirmed — check Hackropole (hackropole.fr) archive.
- French-specific resources to remember: Mappy (shop listings — OSINT Industries "Masked Man"), Géoportail (IGN aerial + historical "Remonter le temps"), Pappers / annuaire-entreprises, BODACC, Pages Jaunes, Leboncoin, Gallica/RetroNews.


## 27. Person/event from a photo (Gralhix pattern)
- Gralhix exercise #027: event photo with a screen title ("Lectura en Movimiento en Lima") -> reverse image search -> LinkedIn post about the event -> match the man's outfit in a second photo -> name from post text -> keyword search event title + name -> news article close-up shows lapel badge ("OEI") -> search event title on YouTube for the speech video. https://ch1se.gitbook.io/home/osint-writeups/gralhix (Gralhix = https://gralhix.com/, Sofia Santos' free exercises)
