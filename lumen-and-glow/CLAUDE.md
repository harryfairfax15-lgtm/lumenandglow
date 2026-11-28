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
- First preview free.
- Bundles, shown as launch price → standard price after the first 50 customers:

| Bundle | Launch price | Standard price | Per preview |
|---|---|---|---|
| 2 previews | £7.99 | £7.99 | £4.00 each |
| 3 previews | £10.99 | £10.99 | £3.66 each, save 8% |
| 8 previews | £19.49 | £21.99 | £2.44 each, save 39% |
| 15 previews | £27.99 | £31.99 | £1.87 each, save 53% |
| 30 previews | £45.99 | £51.99 | £1.53 each, save 62% — "Best value" |

- Savings are worked out against the 2-preview price (£4.00 each).
- The sale is a genuine launch price for the first 50 customers. **Never invent "was" prices or fake countdowns.**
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
1. Offer bar
2. Nav
3. Hero: "Found a new light? See it fitted in your home first." Three cards: your room + the light you want = your preview.
4. How it works (4 steps)
5. Lighting Shop: 18 affiliate items across pendants, spots, wall lights, LED strip, outdoor and smart. Each card has two buttons: "See it in my room" (a mailto link) and "Shop on Amazon".
6. Style quiz
7. Try it: a room slider with time of day and style
8. Prices
9. What we light, and why us
10. Photo tips
11. Where we work: previews worldwide, installation in South Wales
12. FAQ
13. Final call to action, footer (with affiliate disclosure), and a sticky mobile bar

## Affiliates
- In the shop script, `const AMAZON_TAG='';` is empty. Add his Amazon Associates tag once he's approved.
- Partner stores to swap to Awin/Webgains deep links once approved: Lights.co.uk, Lighting Direct and Lyco (all on Awin), Litecraft (Webgains), and Pooky.
- Keep `rel="sponsored noopener"` on affiliate links, and keep the affiliate disclosure in the footer.

## To-do list (ask before starting each one)
1. Deploy to Cloudflare Pages on lumenandglow.co.uk.
2. Add Stripe or PayPal payment links for each bundle.
3. Replace the mailto links with a proper upload form (Tally, Formspree or similar) where customers can send their room photo and the light they want.
4. Add affiliate IDs once approved.
5. Add "Complete the look", seasonal collections and an email signup.
6. Add real before/after photos to the hero and a gallery once he has them. Until then, no fake examples presented as real customers.
7. Possibly split into multiple pages (shop, prices, gallery) for SEO.

## How he likes to work
- Think like a business strategist and explain the money side clearly.
- Keep explanations in plain English. He's an electrician, not a developer.
- Show a preview or screenshot after visual changes.
