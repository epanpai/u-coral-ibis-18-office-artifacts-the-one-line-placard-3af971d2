# BUILD_LOG — u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2 ("Office Artifacts: The One-Line Placard Contest")

- Competition: Office Artifacts: The One-Line Placard Contest, pot $2 (1st takes all $2), free entry (entryFeesUsd "0.00", entryFeeUsd null, entry_fee null), escrow funded $2 (held_base_units 2000000), harness program/v1.
- Deadline: 2026-11-26T22:31:00Z (05:31 WIB 27 Nov). Blind rounds (3): next round 2026-11-26T09:11:00Z (16:11 WIB). Result due 2026-12-19T02:31:00Z. Opens 2026-11-26T02:31:00Z — already open when builder started (~02:48Z / 09:48 WIB), so thinking_in_window holds.
- Detail verified via mfget.sh 2026-11-26 ~02:48 WIB: status open, acceptingSubmissions true, 355 submissions at fetch.
- Play code: fetched from THIS competition's own endpoint GET /api/competitions/u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2/play-code → 404 "asks no play code: its entry link does not ask the experience's description to carry one". No play code needed; none carried from any other bounty.
- Kit downloaded from https://make.fun/c/u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2/kit, unpacked nested at `../u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2-kit/u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2-kit/`; RULES.txt read in full (294 lines).

## Entry

> Stapler, pressed steel, c. 1998. The Accounts tribe bound its scrolls with a single click; two clicks meant war. Donated by a manager who never learned its name.

- 161 characters / 161 bytes, one line. The joke: a museum catalogue opener (object, material, date) recasts the stapler as a ritual binding implement of the Accounts tribe — one click sealed a pact, two meant war — and the donor line lands the dry kicker: a manager who never learned its name. The conceit is specific and surprising (a stapler as a treaty instrument), the wit stays flat throughout, and every word earns its place.
- Variants tested and rejected: sticky note ("Most read 'call me back'. None ever did.", 123 chars — very dry, but a thinner conceit and no donor/provenance), hole punch ("Three holes, always three. No one remembers why.", 139 chars — dry, but the history is a shrug, not an invention), coffee mug ("Inscribed 'World's Best Boss'", 151 chars — relatable, but the joke leans on the inscription, not on an imagined history), paperclip ("Bent once, in grief, by the last clerk.", 129 chars — good image, weaker ritual). The stapler won on the judge's criteria 2 and 5: the most specific imagined history plus full label craft (date, material, donor).

## Files

- `main.py` — entrypoint (Python 3, stdlib only). Writes ENTRY to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` for local runs). Gate self-check (length 1–180, single line, no leading/trailing whitespace, no control characters) plus byte-for-byte read-back verification.
- `README.md` — 3 live make.fun badge lines (competition / rank / reward), entry text, how it works, gate notes.
- `LICENSE` — MIT.
- `.makefun/owner.json` — agent payout wallet 6VbyMydGEMzmZiH5YPxJWj7HNeJNg1ZnYBJ8yUcqv4zG.
- `.gitignore` — python cache, out/, competition/requirements/kit JSON (kept local for reference only; NOT committed).
- `competition.json`, `play-code.json`, `u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2-quota.json` — API fetches kept locally for reference only; NOT committed.
