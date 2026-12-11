---
title: Digital, Social & Co-Branding
updated: v1.0
file: 09-digital-social.md
---
# DIGITAL, SOCIAL & CO-BRANDING

The rules that travel. Everything in this section exists because a partner, a platform, or a lawyer will eventually ask who stood immovable first.

<div class="indexbar"><span>COMPLIANCE LAYER</span><span class="fill"></span><span>LOCKUP · DISCLOSURE</span></div>

## CO-BRANDING LOCKUPS

When partnering with other brands, the **MONOLITHA®** logo must always appear first, in **1.2X** larger type, separated by a vertical rule.

<figure>
  <div class="figslot" data-asset="cobrand-lockup.svg" data-ref="Fig 09.1" data-size="1600 × 700">
    Co-brand lockup — MONOLITHA at 1.2X, vertical rule, partner mark at 1.0X.
  </div>
  <figcaption><span class="fig-no">Fig 09.1</span><span>Co-brand lockup with 1.2X scale differential. Slot: <code>cobrand-lockup.svg</code></span></figcaption>
</figure>

| Property | Spec |
| --- | --- |
| Order | MONOLITHA first, always — left in LTR, top in stacked |
| Scale | MONOLITHA at **1.2X** the partner's cap-height |
| Separator | Vertical rule, 1 pt, Basalt, one Monolith-height tall |
| Clear space | One Monolith-height around the entire composite |
| Colour | Mono Basalt on Archival Paper, or Archival Paper on Basalt. No partner colour may tint the lockup |
| Minimum width | 120 px digital / 40 mm print |

<div class="note"><span class="notelabel">Non-negotiable</span>
<p>A partner who requires equal sizing is a partner who has not read §02. Offer them the vertical-rule version at 1.1X; if they refuse, the collaboration is a licence, not a lockup.</p></div>

## DISCLOSURE BANNERS

Any partner using the word *IMMOVABLE.* in a digital campaign is required to display a sticky top disclosure bar reading: **"IMMOVABLE. BY MONOLITHA®."**

### Banner Specification

| Property | Spec |
| --- | --- |
| Position | Sticky, top of viewport, full width |
| Height | 36 px desktop / 44 px mobile |
| Ground | Alpine Red `#D92B2B` |
| Type | IBM Plex Mono, 10 px, +14% tracking, ALL-CAPS |
| Colour | Archival Paper `#F2F0EB` |
| Dismiss | **Not dismissible.** A monolith is not an overlay |
| Persistence | Every page, every session, every locale |

<pre><code>&lt;div class="immovable-disclosure"&gt;IMMOVABLE. BY MONOLITHA®.&lt;/div&gt;

.immovable-disclosure {
  position: sticky; top: 0; z-index: 9999;
  height: 36px; display: flex; align-items: center; justify-content: center;
  background: #D92B2B; color: #F2F0EB;
  font: 500 10px/1 "IBM Plex Mono", monospace;
  letter-spacing: .14em; text-transform: uppercase;
}</code></pre>

<div class="note warn"><span class="notelabel">Escalation</span>
<p>A missing disclosure bar converts a licence into an infringement. Volume tier <strong>High</strong> applies to the corrective notice: red ground, black type, one sentence, no logo.</p></div>

## SOCIAL SPECIFICATION

| Surface | Format | Rules |
| --- | --- | --- |
| Feed post | 4:5 | Index caption bar in lower margin; no caption text on image |
| Story / Reel | 9:16 | Index Glide in lower third, ≥ 6 s |
| Profile avatar | 1:1 | The Monolith alone, Basalt on Archival Paper |
| Banner | 3:1 | Wordmark left, mantra lockup right, clear space honoured |
| Carousel | 4:5 ×N | Panel 1 Index, panels 2–N measurements, last panel hem tab |

- **Captions:** mono, dated, no emoji. An emoji is an unmeasured pictogram.
- **Hashtags:** `#IMMOVABLE` first, always. Never `#immovable-ish`.
- **Reposts:** permitted with the disclosure bar if the copy uses the licensed term.

## PAID CONTENT

- Every paid unit carries the Index bar with the campaign's start timestamp.
- Never claim a construction in paid media that is not yet specified in the register (§01).
- Competitor comparison is permitted only against measurements, never against taste.
- Landing pages must carry the Medium volume palette; no red field above 10%.

## CORRECTIVE NOTICES

Corrective notices follow High volume, and are limited to the following structure:

1. **Identification** — the mark, the registration, the date.
2. **The claim** — the specific word or device asserted.
3. **The remedy** — removal, licence, or both.
4. **The boundary** — expressed as the divider bar: what is theirs, what is ours.

<pre><code>MONOLITHA®  |  IMMOVABLE NOTICE  |  2026-12-11

The term IMMOVABLE. is asserted as a registered brand asset.
Removal requested within 14 days.
Licensing enquiries: brand@monolitha.example</code></pre>

<div class="note"><span class="notelabel">Tone</span>
<p>Never threatening, never apologetic. The notice is a measurement of a boundary, delivered in mono.</p></div>

## ARCHIVE

- All published digital units are logged with a screenshot, a timestamp, and the volume tier used.
- Logs live in `content/` alongside this document, one entry per campaign.
- An unlogged unit is treated as unauthorised, including our own.
