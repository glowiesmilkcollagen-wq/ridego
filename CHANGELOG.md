# Changelog

Every change to Pabili gets a version number here, with **what** changed and **why**.
Every version records its **code** reference (a git commit ID, shown next to the date) and is kept as a git tag
(`v1.0.3`, `v1.0.2`, …), so any version can be looked at or restored later. The full list is in `docs/versions.txt`;
after `git pull`, run `sh scripts/tag-versions.sh` on your Mac to put the tags on GitHub.

## How versions work

Version numbers look like **MAJOR.MINOR.PATCH** (for example `1.2.3`):

| Part | Goes up when… | How it reaches phones |
|---|---|---|
| **PATCH** (1.0.**3**) | small changes and fixes in the app screens, server or dashboard | instant update (`npm run update:customer` / `update:rider`), server and dashboard changes are live right away |
| **MINOR** (1.**1**.0) | a bigger new feature | usually an instant update; sometimes a new store build |
| **MAJOR** (**2**.0.0) | a big redesign or a change that needs everyone to install a new build | new App Store / Google Play build |

- The **release number** (this file) is shown in the apps under Account / Profile, next to the store version, e.g.
  *Pabili 1.0.0 · release 1.0.4*. It also appears in the admin dashboard sidebar. That tells you exactly which version a phone runs.
- The **store version** (`1.0.0` in `app.json`) only changes with a new App Store / Google Play build.
- Each entry lists which part changed: **App** (customer and/or rider app, needs an instant update), **Server** (database or
  Edge Functions, live immediately), **Dashboard** (admin website, needs `npm run deploy:admin`), **Store** (listings, builds).

### Looking at or restoring an older version
```bash
git tag                       # list all versions
git show v1.0.2 --stat        # what was in a version
git diff v1.0.2 v1.0.3        # every line that changed between two versions
git checkout v1.0.2           # look at the code of an old version (git checkout main to come back)
git checkout 227be11          # same, using the code ID from this file (works even without tags)
```
To actually roll the phones back, republish an older instant update in **expo.dev → Updates** (Republish), or ask Claude.

---

## [1.0.6] — 2026-12-01 · code (next commit)
**Security hardening.**
- **Server:** at most **3 orders in progress** per customer; notes up to 500 characters; order data up to 64 KB; receipt
  totals up to ₱100,000. Anonymous visitors have no table access at all, and signed-in users lost database rights the apps
  never use (emptying whole tables).
- **Server (Google Maps):** each account may make 150 uncached map requests an hour and everyone together 3,000 a day;
  above that, routes use the free map service instead. *Why:* someone could otherwise script fake requests and run up
  the Google bill.
- **Project:** `docs/SECURITY.md` explains what protects the app and lists the owner's dashboard to-dos (Google quota cap,
  Firebase key restriction, 2-step verification).
- *Why:* a security review of the database rules and server functions; these close abuse and cost risks. No data
  leaks were found.

## [1.0.5] — 2026-12-01 · code `0959851`
**Shorter store lists in the Pabili tab.**
- **App (customer):** the Pabili tab now shows four short lists of **5 stores each**: ⭐ **Featured** (the big brands),
  🍔 **Food**, 💊 **Medicine** and 🔧 **Hardware**. In each list the big brands come first (Jollibee, McDonald's, Mercury
  Drug, Rose Pharmacy, CitiHardware, Wilcon, Ace Hardware, Handyman, True Value, AllHome…), then the nearest other stores.
  **Groceries, Convenience, Gifts and Pets** lists were removed. Searching still finds every food, medicine and hardware
  store within 6 km, and "Buy from any store" still works for any shop (groceries included). Home still shows 5 featured stores.
- *Why:* long lists were hard to scroll; customers see the main stores at a glance.

## [1.0.4] — 2026-11-30 · code `4ee7741`
**Versioning and changelog.**
- **App/Dashboard:** the release number is shown under Account (customer app), Profile (rider app) and in the admin sidebar.
- **Project:** this CHANGELOG, a git tag for every version (rebuilt for all earlier versions), and the versioning rule in
  `AGENTS.md` so every future change is numbered and logged.
- *Why:* to trace back how and why each part of the app was built, and to restore an older version if a change goes wrong.

## [1.0.3] — 2026-11-30 · code `1e2c449`
**Order limits.**
- **App + Server:** a pabili order can have up to **2 stores** and **5 items per store** (each item can have any quantity).
  The server refuses bigger orders, so older app versions can't get around it.
- **Store:** Google Play description now says "Up to 2 stores in one order, 5 items per store".
- *Why:* keeps each errand manageable for one rider on a motorcycle and keeps delivery times short.

## [1.0.2] — 2026-11-27 · code `227be11`
**Shortest routes, member count.**
- **Server:** road routes now use the **shortest** of Google's alternative routes for each leg (store → store → home), not the
  fastest. *Why:* the driver fee is charged per km, so customers pay for the shortest road.
- **Dashboard:** Overview shows a **Members** card (customers + riders) that turns yellow at 900 and reminds to upgrade the
  server plan (Supabase Pro) at 1,000. *Why:* the free plan is fine until about 1,000 members.
- **Decision:** rider location updates stay at full rate (every 5 s on a job) so live tracking stays exact.
- **Fix (Google Cloud):** maps fell back to straight lines because the Google billing account had no valid payment method; a
  card was added and road routes and nearby stores came back.

## [1.0.1] — 2026-11-26 · code `4b32b86`
**After first reviews.**
- **App (customer):** after ordering, the tracking screen has **✕ Close** and **Back to Home**; Home shows **Your current order
  — tap to track** and an **Order history** link; Activity lists current orders above the history.
  *Why:* customers who close the tracking screen could not easily find their order again.
- **Dashboard:** Riders page shows each rider's **login email**, a **Send reset code** button and **Change email**.
  Passwords can never be shown (they are stored one-way). *Why:* to help riders who forget their login.
- **Store:** App Review notes answering Apple's *Guideline 2.1 – Information Needed* (screen recordings, purpose, test steps,
  external services, regions, regulation).
- **Google Maps:** the Android map key now lists every signing key (upload, Google Play, old rider key, post-quantum) so maps
  work in apps installed from Google Play.

## [1.0.0] — 2026-11-25 · code `50a976b`
**First store release** (App Store: customer build 10, rider build 5 · Google Play: customer 2, rider 4).
- **Driver fee:** ₱20 covers the first km, then ₱15 per km for the exact distance (1.5 km = ₱27.50 → ₱28), plus ₱20 per store
  for pabili. "Delivery fee" renamed **Driver fee** everywhere. *Why:* simple, fair pricing that goes to the rider.
- **Nearby stores** within **6 km**, Home shows the **5 nearest featured brands** (Jollibee, McDonald's, KFC, SM, Ayala,
  Gaisano, Savemore, 7-Eleven, Rose Pharmacy, Mercury Drug, Three Sixty, Cebu Home Builders, CitiHardware, Home Depot).
- During the beta the booking fee shows only as "Waived (beta)".
- **Store names:** RideGoPH: Pabili and RideGoPH: Rider; store graphics and screenshots for both stores.
- **Android signing:** both apps upload with the same key (EAS `play-upload`).

## [0.6.0] — 2026-11-23 · code `7c3aa02`
**Live tracking and instant updates.**
- Maps ask for location when the app opens and zoom to the user.
- Customers follow the rider live; riders see their own position and the route; a rider can carry up to 2 orders when no
  free rider is near and the second order is on the way.
- Instant updates (EAS Update) so most changes reach phones without a new store build.
- Rebrand to **Pabili** and **Pabili Rider**.
- Nearby stores from Google Maps (first 1 km, then 3 km), sorted into Pabili categories.

## [0.5.0] — 2026-11-18 · code `d581a2a`
**Ready for the stores.**
- Pasugo carries **documents and parcels only** (no passenger rides — those need LTFRB permits).
- Account deletion, forgot password (6-digit email code via Brevo), privacy policy and terms (in the apps and on
  ridego.expo.app).
- App icons and splash screens (pink customer app, green rider app).
- Push notifications for new jobs and order updates (Firebase for Android).
- Pin delivery addresses on the map and save up to 20 (the least used is replaced).
- Store pin and screen layout fixes on iPhone.

## [0.4.0] — 2026-11-17 · code `8921c30`
**Several stores, any store.**
- Pabili from several stores (₱20 per store) and from stores not on the list, pinned on the map.
- Motorcycles only (car option removed).
- Faster database (one policy per action, indexes) and less app traffic.
- Road routes through a Supabase Edge Function using the Google Routes API; Google Maps key for Android.

## [0.3.0] — 2026-11-13 · code `1c61798`
**Live database.**
- Apps connected to the live Supabase project.
- Riders keep 70% of each fee; ₱15 booking fee for the company; **beta waiver** (no booking fee, riders keep 100%) turned on.

## [0.2.0] — 2026-11-12 · code `8df9335`
**Pabili and Pasugo.**
- Food delivery became **Pabili** (buy and deliver from any store) and Ride became **Pasugo** (pick up and deliver).
- Real road routes for distance, fees and map lines.
- Separate rider app, admin dashboard, and the Supabase database with security rules and tests.

## [0.1.0] — 2026-11-08 · code `e2f439e`
**First prototype.** RideGo: a food delivery and motorcycle taxi app (Expo / React Native).
