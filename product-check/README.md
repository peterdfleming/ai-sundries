# Product Check

Give Claude a link to a product ad, or a screenshot of one. Find out if it's a scam, a markup, or worth buying.

![A made-up example of Claude working through a Product Check, from opening the ad to the verdict](docs/example.png)

## Why I built it

I see a lot of product ads on Instagram and other socials. Some are real brands. Many are a $15 generic item selling for $40 under a made-up name. I wanted a quick way to tell which is which, whether it's safe to buy, and where to find a similar product from a store I can trust.

## Install

You need [Claude in Chrome](https://claude.com/chrome) for live prices. In a Claude Code terminal session:

```
/plugin install product-check --marketplace peterdfleming/ai-sundries
```

## Use it

1. Copy the link to the ad or the product page. A link works best, because Claude can open the page and follow it to the store.
2. No link? Use a screenshot. Try to get the store's web address in the shot.
3. Give it to Claude and ask "is this legit?"

## What it checks

| Check | What Claude looks for |
| --- | --- |
| **The seller** | A real company with an address, or a store built around one product |
| **The sales pitch** | Countdown timers, "almost sold out" warnings, and "was" prices that don't hold up |
| **The reviews** | Counts that don't match, and what buyers say on Reddit, Trustpilot and the Better Business Bureau |
| **The refund policy** | Cash back or store credit only, how long you have, and who pays return shipping |
| **Payment** | Options that add some protection, such as PayPal or Shop Pay |
| **The product itself** | What it is under the brand name, and whether the ad's claims fit the specs |
| **Other places to buy** | The same item for less, or a similar one from a known brand, with prices, ratings and links |

## What you get back

One of four verdicts, with the evidence behind it:

| Verdict | When |
| --- | --- |
| **Skip** | Scam signs, or it isn't worth buying anywhere |
| **Buy elsewhere** | Same product, much cheaper at a real retailer |
| **Better alternative** | Something else does the job better for similar money |
| **Buy here** | A real brand at a fair price, no red flags |

## Example

**The store, products, prices and ratings here are made up**, and so is the image at the top. They're based on what I saw when I tested this on real ads. In a real check, each product name links to its page.

> ### Verdict: Buy elsewhere. It's a generic light at triple the price
>
> A rechargeable clip-on reading light, sold under many names.
>
> | Signal | What I found |
> | --- | --- |
> | Refunds | Store credit only, within 14 days |
> | Fake urgency | "Ends tonight" timer that restarts when the page reloads |
> | Review counts | 8,200 at the top of the page, 310 in the review section |
> | Payment | Takes PayPal, which adds some protection |
>
> | Pick | Price | Rating | Why |
> | --- | --- | --- | --- |
> | Glow Clip Shop, the store in the ad | $45 | 4.9★ (310) | For comparison |
> | Same light, Example Retailer A | $14 | 4.5★ (2,100) | Same specs, 90-day cash refunds |
> | Sturdier light, Example Retailer B | $24 | 4.7★ (860) | Metal clip, two-year warranty |
>
> **My pick:** The $14 light. It's the same product, and you can return it for your money back.
>
> **Pushback:** The ad says "80 hours of light". That's only on the dimmest setting.

## Good to know

- It's told never to add to a cart, sign in, or enter your details. You do the buying.
- It can be wrong. Scam-checker scores are automated, and prices change.
- Amazon may block Claude's browser, so Amazon results can come from web search instead.
- The retailers it checks are in the US.
