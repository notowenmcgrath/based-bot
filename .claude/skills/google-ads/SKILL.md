---
name: google-ads
description: Arno's Google Ads SOP (Business Mastery campus, updated Tuesdays). Use to audit, build, convert or run the weekly check on a Google Ads Search campaign for a local lead-gen client.
---

# Google Ads SOP

Version: 2026-12-01. Updated every Tuesday. Last week's version is dead, get the new one in the best campus, the business campus.

How to use this: tell your AI to turn this file into a skill (on ChatGPT, put it in a project).

When an update drops, paste the whole post into your AI and say: "Update my skill with this. The new steps replace the old ones. Keep My Notes. Show me what changed." Then read what it changed.

Then tell your AI what you want. "Audit this account." "Set up tracking." "Build the campaign for this client." "Do this week's check." "Convert this old account." Ask for an audit and you get an audit. Ask it to do the work and it does the work.

This SOP is for Search campaigns for lead generation clients: local service businesses that want calls, forms and bookings. E-commerce, Shopping, video and Performance Max setups are not part of it. Reported results are examples, not promises.

## What this gets you

Whatever you ask for:

- An audit: every step run as a check against the account, what is right, what is wrong, and a fix list in order, tracking first.
- A new campaign built: tracked, checked and ready to learn.
- An existing account converted to this setup.
- The weekly and 30-day check done, with the changes made.
- A clear rule for when to scale.

## For the AI running this

The steps below are written to you. The student is the person you work for.

1. Asked for an audit: run every step as a check against the account, mark what matches and what doesn't, change nothing in the account, and hand over the report.
2. Asked to do something: do it. Set up the tracking, build the structure, write the ads, add the negatives, run the weekly check. Never hand back a list of instructions for work you can do yourself. Rule 7 still holds: the student reads what you wrote before it goes into the account.
3. Asked to "sort out" an account without more: audit first, show the fix list, then work the list from the top.
4. Can't get into the account? Work from the exports and screenshots the student gives you, and prepare each change so it takes one paste: the setting and its new value, the keyword list, the ad text, the negative list. Say exactly which access would let you do it yourself.
5. Before anything that spends money or goes live to the public (a campaign switched on, a budget or a bid change, a new ad), show what you're about to do and wait for a yes.
6. After each change, say what you changed, where and when, so it can be undone.

## The seven rules

1. Search first. Every account starts with Search. Other campaign types come after Search produces leads.
2. Search, ad and page match. The search, the ad and the landing page say the same thing.
3. Test tracking before spending. Google optimises for whatever it can measure. If tracking is wrong, every automated feature works against the client.
4. Google's defaults serve Google. The Recommendations tab and the calls from Google reps are built to raise spend. Read them, never obey them.
5. One service, one campaign. Fewer campaigns with more data beat many campaigns with little data.
6. Measure revenue, not clicks. Paying customers and revenue count. Click-through rate and form fills do not.
7. AI drafts, people check. Never paste AI output straight into an account.

## How the account is built

Think of the client as a restaurant. Campaigns are the services: dining in, take-out, catering. Ad groups are the menu items inside a service: dinner reservations, theme nights. Ads sell one menu item and link to its own page.

The search term belongs in the headline. If it does not fit any headline you have, it belongs in another ad group.

## Step 0: Intake, before you open Google Ads

1. Get access to the client's Google Ads account, their website and their Google Business Profile. Check how many manager accounts the client's account is already linked to. Google's help page now allows 3, down from 5. At 3, link through one of the existing managers or have the client unlink an old one first.
2. Get the client's answers, through the student:
   - Which services do you sell, and which one do you want more of first?
   - Which area do your best customers come from?
   - What is a customer worth to you on average?
   - Out of 10 leads, how many become customers?
   - What do you charge, and are you the cheap option or not?
   - Who answers calls and forms, and during which hours?
   - What can you say that your competitors cannot?
3. Pick one service to launch with. The rest come later, one at a time.
4. Work out the numbers in Step 2 before you build anything.

Brand-new account? Google pushes you into guided campaign creation. Choose to set up the account only. Keyword Planner is then available without a campaign.

## Step 1: Set up tracking before anything else

1. Install the Google tag (the AW- ID) on every page of the site. If it does not register, check the site is published and clear the cache. Google is turning every Google tag into a Tag Manager container. Tag installs Google marks as unsupported get upgraded by Google in January 2027. Check the install now and fix an unsupported one before then.
2. Create three conversion actions:
   - Form or booking. The form redirects to a thank-you page with its own URL. Booking through a third-party tool? Set it to send people back to a confirmation page on the client's own site and track that page. The click out to the tool is never a primary conversion.
   - Calls from ads, through the call asset. Count a call as a conversion only from 60 seconds.
   - Calls from the website. This needs a second snippet under the Google tag.

   Client works by appointment? Check Goals for the new Appointments booked goal. Reported: it combines partner bookings, website bookings and calls from ads in one goal. Use it only if a test booking and a test call both show up in it. Never for a healthcare client (clinic, dentist, physio): Google does not allow appointment booking links or goals for healthcare campaigns, even where the option shows.
3. Leave enhanced conversions on. It is now one switch for the website and for leads.
4. Only real lead actions are primary conversions. Page views, scrolls and clicks are never primary.
5. Client in the US or Canada? Google can record ad calls there and count only the calls its AI marks as qualified. Check the call conversion settings, so the count in Google Ads matches the calls the client actually gets.
6. Uploading closed leads from a CRM later? That now goes through Data Manager. Data Manager now also sits in GA4 Admin. Set up the same lead data in one place only, GA4 or Google Ads, never both: Google warns it can count conversions twice.
7. Give each lead type a value. Example: call USD 200, form USD 100, click-to-call USD 25 to 50. Use the client's real numbers.
8. Stress-test every form. Submit a junk entry. If junk counts as a conversion, it feeds the bidding, and the client pays for more junk. Add spam filtering.
9. Submit one test conversion for each action: fill in the form, and have the student make the call. Check both show up.

No test conversion, no launch. Until then the campaign stays paused.

## Step 2: Work out the budget

1. Value of a lead = customer value x close rate. Example: USD 5,000 x 1 in 5 = USD 1,000. That is the ceiling for cost per lead.
2. Open Tools, then Planning, then Keyword Planner, then Discover new keywords. Set the location to the service area, because click prices differ by area.
3. For every keyword you keep, note the top-of-page bid, low range and high range. The midpoint is your expected price per click. Use the high range to be safe.
4. Existing account with history? Check what clicks on similar keywords actually cost there too.
5. Minimum daily budget = 10 clicks x that price. Example: 10 x USD 3 = USD 30 a day. A healthy start is 10 to 30 clicks a day. Propose more than the minimum if the client can afford it, because data comes in faster.
6. Can't buy 10 clicks a day? Narrow to one service and a smaller area. Never narrow the intent, and never launch thin.
7. Ignore the budget Google suggests during setup.

## Step 3: Find the keywords

1. In Keyword Planner, Discover new keywords, location set to the service area.
2. Search the main keyword on Google. Note what the top ads promise. That feeds your ad copy.
3. Your own keyword ideas are a start, not data. Check every one in Keyword Planner, because an AI does not know search volumes.
4. Keep only searches from people who want to hire someone now: service + city, service + near me, emergency + service, price, quote, hire.
5. Drop how to, jobs, careers and single words. A single word like "accountant" is cheap and has volume, but little buying intent. A longer search with the service and the city costs more and converts better.
6. Start with the highest-intent keywords, even if they are expensive. If 10 clicks a day does not fit, shrink the area, not the intent.

## Step 4: Build the structure

1. One campaign per service. Name it `S | Service | Location`, like `S | Residential painting | Bloomfield`.
2. One theme per ad group. For a vet, spay and neuter is one ad group and dog vet is another.
3. Use 4 to 8 keywords per ad group. Never go past about 15.
4. Every keyword goes in twice: exact match in square brackets and phrase match in quotes. `[house painter bloomfield]` and `"house painter bloomfield"`. A keyword without brackets or quotes is broad match, so check every line.
5. No broad match at the start. Phrase match surfaces the longer variations, and the search terms report shows them.
6. Fewer, fatter campaigns. Low-volume campaigns swing wildly: in one reported set of 305 campaigns, half of those under 7 conversions a week moved more than 50%. That sample was e-commerce only, but the rule holds.
7. Make a separate campaign only for a different service line, brand versus non-brand, a location that needs different ads or budget, or a different campaign type. Never split per device or per match type.

## Step 5: Set the settings by hand

- Objective: Leads (or no guidance). Never Website traffic.
- Goals: only the lead conversion actions.
- Networks: Search partners off, Display off. Some accounts now show a priority per network instead of on or off. There, set Search partners and Display to Low priority with the smallest budget share it allows. From February 2027, Search campaigns with Display on lose their old spend split, so check this on every account.
- Locations: start with the area the best customers come from. Widen only when the budget is not being spent.
- Location option: Presence. The default, Presence or interest, shows ads to people elsewhere who are merely interested in the area. Change it every time.
- AI Max: off. Google offers it twice, at campaign level and again at ad group level. Keep both off.
- Automatically created assets: off. Campaign-level broad match setting: off. Since September 2026, Google upgrades campaigns that use either one to AI Max automatically.
- Building in Google Ads Editor? From version 2.14, every new Search campaign comes with AI Max, text asset automation and Final URL expansion switched on. Switch all three off before you post the campaign.
- Auto-apply recommendations: off.
- Client paying for a click-fraud tool? Reported: these tools often block real customers. Check the Invalid traffic card first; Google already credits invalid clicks.
- Audience segments: none.
- Customer acquisition: off.
- Google's offer to generate keywords and assets from the website: skip it.
- Ad schedule: the hours the client actually answers leads.
- Devices: all. Review after 30 days.
- Bidding: Maximize clicks with a CPC limit near the high top-of-page bid from Step 2.
- Google's suggested budget: ignore.

## Step 6: Add the shared negative list on day one

One shared negative list per account, attached to every Search campaign before launch. Don't pay for the bad clicks first.

- Job seekers: jobs, hiring, career, salary, apprenticeship
- DIY and learners: how to, tutorial, course, training, certification
- No budget: free, coupon. Add cheap and used if the client is not the low-price option.
- Wrong product: the products people buy instead of the service, rent, rental
- Wrong place: every place outside the service area
- Competitors: their names. You don't bid on competitors at launch.
- Single words: the bare service word as an exact match negative, like [plumber], so only the one-word search is blocked and "plumber bloomfield" still shows.

AI can draft the list. Read every term before it goes in. The list keeps growing from the search terms report.

## Step 7: Write the ad

1. One responsive search ad per ad group at launch. A second variant after 30 days.
2. Write 8 to 10 headlines, each from a different angle, and all 4 descriptions. Each description is a benefit plus a next step.
3. Cover six angles:
   - Intent match: the keyword plus the city. Pin it to position 1, so the searcher always sees what they typed.
   - Difference: what competitors cannot claim.
   - Offer: the first step, like a free quote or inspection.
   - Trust: reviews, years in business, licensed, guarantee.
   - Call to action: call now, book online.
   - Brand: the business name.
4. Look at competitors' ads first. Write lines only this client can say.
5. Budget tight? Pre-qualify in the headline, so the wrong people don't click.
6. Final URL: the page about this exact service. Never the homepage.
7. Ignore the Ad strength score. Don't pad the ad with near-duplicate headlines to raise it.
8. Optional: cluster the complaints from competitors' bad reviews and write headlines from the gaps. Results for this method are unproven.

## Step 8: Fill every asset

Assets make the ad bigger, which raises click-through rate.

- Sitelinks: at least 4, both description lines filled, each to a real page.
- Callouts: at least 4 short benefits.
- Structured snippets: a header such as Services, with 3 or 4 values.
- Call: the number the client answers.
- Location: link the Business Profile (Tools, then Data manager) and add the location asset at account level.
- Images: real photos of the work, the team or the premises. Never stock. Any asset marked as AI-made gets an AI label on the ad itself in campaigns aimed at the EU, India, New York, California, South Korea or Vietnam.
- Business name and logo: these need advertiser verification.
- Promotion or price: only when real.
- Lead form assets: only with SMS verification. Without it they attract spam.

Google Maps: there is no separate Maps campaign. The location asset plus tight targeting does it. To check Maps clicks, segment by click type and look for driving directions and location details.

## Step 9: Run the pre-launch check

Screenshot this and tick every line.

- Test form and test call recorded
- Objective is not Website traffic, only lead actions as goals
- Search partners and Display off
- Location option Presence
- AI Max off at both levels, automatically created assets off, campaign-level broad match off, auto-apply off, no audiences
- Every keyword in brackets or quotes
- Keyword headline pinned to position 1
- Final URL is the right page and loads fast on a phone
- Sitelinks, callouts, snippets, call, location, images, name and logo present
- Shared negative list attached
- Budget matches the formula and the client approved it
- Client in the EU: EU political ads status reconfirmed in the Notifications panel, also if it was declared before
- Someone at the client answers a form within minutes

The last one has nothing to do with Google. If nobody answers, the best campaign still loses the lead.

## Step 10: Climb the bidding ladder

1. Launch: Maximize clicks, with a CPC limit near the high top-of-page bid.
2. At 30 conversions in the last 30 days: Maximize conversions, no target yet.
3. After at least 30 more days, at about 50 conversions a month: Target CPA, set at the level the campaign already achieves.

Under 30 conversions, stay on clicks. A target set without data, or set too low, stops the campaign from spending. If a campaign never reaches the threshold, improve the offer, the page and the keywords. Don't force smart bidding.

Google's help page now says the Learning status lasts 7 days at most. Only a new bid strategy, a change to what the strategy covers or a new conversion goal starts it. Changing a budget or a target no longer does. So fix a wrong target when you see it. Still never switch strategy or goals in the middle of a test.

**Set a target as the price you will really pay.** Since 17 Aug 2026, Google says a target CPA or target ROAS campaign that is limited by budget delivers closer to its target, even when it was beating it. Google's own example: a USD 10 target running at USD 5 now delivers closer to USD 10. Google does not change your targets for you.

On every tCPA or tROAS campaign that beats its target, pick one:

- Set the target to what the campaign actually achieves or slightly better, and check it regularly. If you lower it, walk it down in steps.
- Raise the budget.
- Drop the target and use Maximize Conversions or Maximize Conversion Value.

## Step 11: Manage it, weekly at minimum

Days 1 to 14:
- Check search terms every 1 to 2 days and add negatives.
- Check the budget spends and conversions record.
- Don't touch bids, ads or structure.

Every week:
- Read the search terms. Add negatives, and add good terms as new exact keywords. A term that doesn't fit an existing headline starts a new ad group. Pulling search terms in Report Editor? Add the Search term column, or rows from AI Max can go missing. Google says a fix is coming.
- Per ad group, look at cost per click, click-through rate, conversion rate and cost per lead. Click-through rate under about 3% means the ads and keywords don't match.
- Get the client's answer on which leads were real.

Every 30 days:
- Before you judge anything, check conversion lag: Goals, then Measurement, then Attribution, then Path metrics, per conversion action. If most conversions arrive within 10 days, leave the last 10 days out of your judgment.
- Judge only after 50 to 100 clicks.
- Pause what spends without leads.
- Test one new ad variant. Testing a new budget or a new target instead? Use Google's experiment templates: a 50/50 split inside the campaign, each side running on half its budget. Plan 4 to 6 weeks. Only on a campaign with enough conversions to split in two.
- Open the missed opportunity report under Recommendations. Reported: it shows, week by week over a year, the conversions a campaign missed while it was at target but limited by budget. Read it as a report, not as an order (rule 4). Raise a budget only by the rule in Scaling is earned.
- Match closed customers to keywords. Put about 80% of the budget on those keywords and aim for 80 to 85% impression share on them.
- Build landing pages for the top themes.
- Check the Overview page for the Invalid traffic card. Where it shows, put its two numbers in the client report: what Google filtered before billing and what it credited afterwards. Not every account has the card yet.

Tell the client upfront that the first 60 to 90 days are for learning.

## Scaling is earned

Everything Google pushes hardest comes last, and only when the data supports it.

- Broad match and AI Max: only on campaigns with conversion-based bidding and steady volume. AI Max with final URL expansion off. Running AI Max? Add `{search_term_matchtype}` to the tracking template. It returns a for AI Max matches and e, p or b for your keywords, so you can compare the leads AI Max brings with the rest.
- Competitors: only for clients who can support a comparison page. Never a competitor's name in the ad text.
- Performance Max: only above USD 3,000 a month and with 15 or more conversions in 30 days. Google says stable Performance Max needs at least 15 conversions over 30 days. That is a separate setup. Running Performance Max next to a brand campaign? Give the brand campaign enough budget and live ads. Google's help page now says Performance Max may leave brand searches to your Search campaigns. Lead generation on Performance Max: Final URL expansion off and a page feed with only the service pages. With expansion on, Google uses every URL it knows on the site, and the page feed limits nothing.

Grow in this order instead:

1. More ad groups from converting search terms.
2. A brand campaign.
3. Remarketing lists for search ads.
4. The client's other services, one at a time.
5. A landing page per ad group.
6. Revenue fed back into Google. Send each lead's value from the client's own lead quality data (CRM stage, job size, closed revenue), not one flat value for every lead. Google says it strongly encourages this. The values only steer bidding on a value-based strategy, so until then they are for reporting.

Raise the budget only with a stable cost per lead under the ceiling, 10 to 20% every few days.

## Existing account? Convert it, don't restart

Old click-bid campaigns have almost no bidding history to lose. Their search terms and click prices are exactly the data you need.

1. Set up and test the three conversion actions. Change nothing else until conversions record. Do check every campaign for AI Max features Google switched on for you since September 2026, and switch them off. A Dynamic Search Ads campaign in the account? Google upgrades running Dynamic Search Ads campaigns to AI Max between 1 and 28 February 2027. Fix its URL rules and negative keywords before then. Reported from Google's help page: after the upgrade the old rules can be removed, not added or edited. The upgrade switches on search term matching, text customisation and Final URL expansion, so check the campaign again in March and switch off what this SOP keeps off. Call-only ads in the account? They stop showing in February 2027. Replace each one with a responsive search ad plus the call asset before then. Client runs Local Services Ads? Google is moving them into Google Ads. Download the lead history from the redirection page before the move. Google's help page now says manual lead disputes are no longer supported. Client in the EU: reconfirm the EU political ads status in the Notifications panel, also if it was declared before.
2. Pull the broad campaign's search terms for the last 90 days. Good terms become exact and phrase keywords. Junk goes on the shared negative list.
3. Pause the broad campaign. Don't delete it, so its reporting stays.
4. Convert the exact campaign to this setup: Presence, partners and Display off, AI Max, automatically created assets, campaign-level broad match and auto-apply off, lead actions as the only goals, a phrase copy of every exact keyword, ad groups split by headline, all assets.
5. Stay on click bidding until 30 conversions in 30 days.

Space out the big changes. Don't restructure and change bidding in the same week.

Start a new campaign only when the old one mixes several services, is a type that can't be converted (like a Smart campaign), or its history is mostly irrelevant traffic. Even then, pause the old one.

## What you hand the client

Screenshot of the live campaign, the budget maths, the test conversions, and the date of the first review. After an audit: what is right and stays, and what is wrong, in fix order. When changes were made: what was changed and when, and what still waits on access or a yes.

## Done means

- Test conversions recorded
- Pre-launch check passed
- First weekly review in the calendar
- Asked to do the work: every change done or prepared for one paste, with its date

## My Notes

(Your prices, your clients, what worked. Your AI keeps this part when it updates the skill.)

## What changed

- 2026-11-01: First version. Includes the Smart Bidding target check and the junk-form test.
- 2026-11-02: How to use this now says to keep the SOP as a skill and update it from each post.
- 2026-11-03: Full workflow added: intake questions, tag install, keyword research, the exact-plus-phrase rule, when to split a campaign, the full negative list, the Maps setup, the detailed weekly rhythm, the growth order and the full conversion steps for an existing account. Google confirmed the 17 Aug bidding change, so Step 10 now states it as Google's. Automatically created assets and the campaign-level broad match setting are now off, because Google upgrades them to AI Max. New network priority setting, one switch for enhanced conversions, AI-judged calls in the US and Canada, and a 15-conversion floor for Performance Max.
- 2026-11-10: Header cut to the short Version block. Four changes from Google this week: CRM lead uploads in one place only (GA4 or Google Ads, never both), the Search term column in Report Editor so AI Max rows don't go missing, Performance Max may leave brand searches to your Search campaigns, and the AI label on AI-made assets in more regions. Plus a conversion lag check before every 30-day judgment.
- 2026-11-17: Nine changes. From Google: the Learning status lasts 7 days at most and a budget or target change no longer starts it, Google Ads Editor 2.14 switches AI Max, text asset automation and Final URL expansion on in every new Search campaign, the `{search_term_matchtype}` parameter to tell AI Max traffic apart, the Invalid traffic card for the client report, a page feed only limits Performance Max with Final URL expansion off, and Dynamic Search Ads URL rules to fix before the AI Max upgrade. Plus: third-party bookings tracked on a confirmation page on the client's own site, calls counted from 60 seconds, and a check before a client pays for a click-fraud tool.
- 2026-11-24: Agent style. Tell your AI what you want and it does it: an audit when you ask for an audit, the work when you ask for the work. New section for the AI running this, and the steps are written as things it does. Plus nine changes. From Google: Dynamic Search Ads campaigns upgrade to AI Max between 1 and 28 February 2027, call-only ads stop showing in February 2027, Google tags become Tag Manager containers with unsupported installs upgraded in January 2027, the EU political ads status to reconfirm, and Local Services Ads lead history to download before they move into Google Ads. Plus: the new Appointments booked goal, the missed opportunity report, experiment templates for budget and target tests, and the bare service word as an exact match negative.
- 2026-12-01: Three changes from Google. A client account can now be linked to 3 manager accounts, down from 5, so check the count at intake. The Appointments booked goal is never for a healthcare client. And revenue fed back into Google is a value per lead from the client's own lead data, not one flat value.
