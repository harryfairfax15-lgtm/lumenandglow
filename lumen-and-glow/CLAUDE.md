# Lumen & Glow: project brief for Claude Code

## The business
- Lumen & Glow does AI lighting previews. A customer sends a photo of their room and the light they're thinking of buying. We send back a realistic preview of that light fitted in their room, then offer to install it.
- The owner is a newly qualified electrician in **Wales** (NVQ + AM2). He trades as a **sole trader**, not a company, so never put "Ltd" anywhere. Invoices must show his name and address.
- He does non-notifiable work himself under Minor Works Certificates, such as like-for-like light swaps.
- **Notifiable work in Wales** (new circuits or additions in kitchens, bathrooms and outdoors) goes to registered partners. On the site, call this "installed and certified with our registered partner". Never suggest that a partner can sign off work after it's done.
- Contact email (placeholder until the domain is live): hello@lumenandglow.co.uk
- **Service area:** previews are available worldwide (done online). Installation covers **South Wales** only: Cardiff, Newport, Swansea, Bridgend, the Valleys and surrounding areas. Keep the site consistent with this (hero line, "Where we work", FAQ, footer, title and meta description).
- Domain plan: lumenandglow.co.uk, hosted on Cloudflare Pages.

## Pricing (must stay honest: UK DMCC Act / CMA rules)
Visitors pick one of two paths in the Prices section (tabs: "I'm in South Wales" / "I'm anywhere else"). All prices in GBP.

**I'm in South Wales**
- First preview: free.
- Design & Fit pack: up to 5 previews for **£9**, fully refunded when they book the fitting.

**I'm anywhere else**

| Pack | Price | Per preview |
|---|---|---|
| 1 preview | Free | — |
| 3 previews | £5 | £1.67 |
| 10 previews | £12 | £1.20 — "Best value" |

**Fitting prices (South Wales only; customer buys the light)**

| Job | Price |
|---|---|
| Ceiling light or pendant swap | from £60 |
| Chandelier or statement light | from £90 |
| Replacing existing spotlights | from £35 per light |
| LED strip lighting | from £120 |
| New circuits, kitchens, bathrooms and outdoors | Quote — fitted and certified with our registered partner |

- "From" prices are for straightforward jobs with wiring already in place; a fixed price is confirmed before any work starts.
- The launch sale and the old 2/3/8/15/30 bundles have been removed. **Never invent "was" prices, fake sales or countdowns.**
- Don't claim "Most popular" or show reviews until they're real.

## Style
- Clean, professional, not busy.
- White and light gold: `--gold:#EBCB86; --gold2:#F6E3B4; --goldtext:#A97C2A; --ivory:#FBF8F2`.
- Inter font.
- He tried warmer colour schemes and rejected them, so keep this look unless he asks.
- Logo: a 3D ampersand styled as a light, hanging from a single gold chain. Files are in `brand/logos`.
- Most visitors will be on phones, so check the mobile layout after every change.

## Files
- `website/index.html`: the live single-page site. It's self-contained: the logo and favicon are embedded as base64, and the room scenes are inline SVG.
- `website/*.png`: the logo and favicon used by the site.
- `website/img/`: inspiration photos (Pexels only), loaded by `index.html`. Upload this folder alongside `index.html` when deploying. Every photo's source is listed in `PHOTO-CREDITS.md`. Only use Unsplash or Pexels photos, with no people, and never present them as customer work.
- Hero intro: four gold-chain pendants (three on phones) drop in, switch on and sway gently. It's all CSS in `index.html` (search for `hanging pendants`). It stays still for visitors with "reduce motion" on.
- Note: the photos and pendant intro were added straight to `index.html`, so rebuilding from `source/` with `build.py` would remove them. Edit `index.html` directly from now on.
- `source/template3.html`: the editable template with placeholders `__LOGO__`, `__FAV__`, `__SCENE__` and `__CARD1__`–`__CARD3__`.
- `source/room.py`: generates the SVG room scenes (day/evening/night × warm/bright/statement styles) and the hero cards.
- `source/build.py`: run it from inside `source/` with `logo-light-t.png` and `favicon.png` copied alongside. It writes `index.html`. Either way works: edit the template and rebuild, or simply edit `index.html` directly.
- `brand/`: final logos plus social media images (profile pictures, posts, Facebook covers, in light and dark).

## Page sections (in order)
1. Nav (the launch-sale offer bar has been removed)
2. Hero: "Found a new light? See it fitted in your home first." Three cards: your room + the light you want = your preview. "See it first. Then we fit it." above the main button, "Get my free preview".
3. How it works (4 steps)
4. Lighting Shop: 18 affiliate items across pendants, spots, wall lights, LED strip, outdoor and smart. Each card has two buttons: "See it in my room" (a mailto link) and "Shop on Amazon".
5. Style quiz
6. Try it: a room slider with time of day and style
7. Prices: two tabbed paths (South Wales / anywhere else), then the fitting prices table
8. What we light, and why us
9. Photo tips
10. Where we work: previews worldwide, installation in South Wales
11. FAQ
12. Final call to action, footer (with affiliate disclosure), and a sticky mobile bar

## Affiliates
- In the shop script, `const AMAZON_TAG='';` is empty. Add his Amazon Associates tag once he's approved.
- Partner stores to swap to Awin/Webgains deep links once approved: Lights.co.uk, Lighting Direct and Lyco (all on Awin), Litecraft (Webgains), and Pooky.
- Keep `rel="sponsored noopener"` on affiliate links, and keep the affiliate disclosure in the footer.

## To-do list (ask before starting each one)
1. Deploy to Cloudflare Pages on lumenandglow.co.uk.
2. Add Stripe or PayPal payment links for the Design & Fit pack (£9) and the 3-for-£5 and 10-for-£12 packs, plus a way to refund the £9 when a fitting is booked.
3. Replace the mailto links with a proper upload form (Tally, Formspree or similar) where customers can send their room photo and the light they want.
4. Add affiliate IDs once approved.
5. Add "Complete the look", seasonal collections and an email signup.
6. Add real before/after photos to the hero and a gallery once he has them. Until then, no fake examples presented as real customers.
7. Possibly split into multiple pages (shop, prices, gallery) for SEO.

## How he likes to work
- Think like a business strategist and explain the money side clearly.
- Keep explanations in plain English. He's an electrician, not a developer.
- Show a preview or screenshot after visual changes.
