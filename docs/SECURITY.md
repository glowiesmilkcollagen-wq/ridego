# Pabili security

No app can be made impossible to hack. The goal is that every common attack fails and the damage from anything new
is small. This file lists what protects Pabili and what the owner must do in the dashboards.

## What is already in place
- **Row-level security** on every table: customers see only their own orders and addresses, riders only their jobs,
  only admins see everything. Anonymous visitors cannot read any table. Tested in `supabase/tests/rules_test.sql`.
- **Money and status changes only go through server functions** (`place_order`, `accept_order`, `advance_order`, …), which
  check who is calling. The server computes every fee; the app cannot set prices, roles or rider approval.
- **Limits:** 2 stores and 5 items per store, notes up to 500 characters, at most 3 open orders per customer, receipt
  totals up to ₱100,000, order data up to 64 KB.
- **Google Maps cost protection:** each account gets 150 uncached Google requests an hour and everyone together 3,000 a
  day; above that the app falls back to the free map routing. The Google key lives only on the server.
- **Admin-only functions** (`admin-users`, rider emails) check the admin role on the server.
- **Secret keys are never in the app or in git** (only the public Supabase URL and publishable key, and the Android
  Maps key, which is locked to the two apps' signatures).

## Owner checklist (dashboards — do these once)
1. **Google Cloud → APIs & Services → Quotas:** set a daily cap on *Routes API* and *Places API (New)* requests
   (e.g. 5,000/day each). This is a hard stop on the bill even if something else fails. Keep the $5 budget alert.
2. **Google Cloud → Credentials:** the Firebase key in `google-services.json` ("Android key (auto created by Firebase)")
   should be restricted to Android apps `com.ajaridego.ridego` and `com.ajaridego.ridego.rider` with the same SHA-1s as
   "RideGo Android".
3. **Turn on 2-step verification** for the Google account, the Apple ID, GitHub, Expo, Supabase and Brevo. Most real
   break-ins happen through a stolen owner password, not through the app.
4. **Supabase → Authentication → Sign In / Providers → Email:** keep *Confirm email* on; minimum password length 8 or more.
   After upgrading to Pro, turn on *Leaked password protection*.
5. **Admin accounts:** keep as few as possible, each with a long unique password. Never share an admin login.
6. **Never paste** secret keys, the database password or service keys into chats, emails or the app code.
