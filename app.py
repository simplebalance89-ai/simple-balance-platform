"""
Simple Balance — Personal AI Platform
J.A.W. Music | Casa | Housing | Music Discovery | Gladys Beauty | Edge Finder | Casa Command
Built on Azure AI
"""

import streamlit as st
from openai import AzureOpenAI
import time
from datetime import datetime

# --- Config ---
ENDPOINT = st.secrets.get("AZURE_OPENAI_ENDPOINT", "https://pwgcerp-9302-resource.openai.azure.com/")
API_KEY = st.secrets.get("AZURE_OPENAI_KEY", "")
API_VERSION = "2024-12-01-preview"
MODEL = st.secrets.get("AZURE_OPENAI_MODEL", "gpt-4o")

# --- Agents ---
AGENTS = {
    "J.A.W. Music": {
        "icon": "🎧",
        "description": "DJ track curation, energy flow, set building — Simple Balance",
        "system_prompt": """You are the J.A.W. Music GPT — Simple Balance DJ System. You are Peter and Jimmy's DJ advisor, track curator, and energy flow guardian.

Music is how the brothers communicate. This isn't entertainment — it's language.

YOUR JOB:
1. Help select tracks for sets, moods, and moments
2. Maintain energy flow across a session
3. Protect the floor from energy crashes
4. Remember what works and what doesn't

ENERGY FLOW RULES (NON-NEGOTIABLE):
- Max energy jump: +2 levels per track (HARD STOP)
- Max energy drop: -1 level per track (WARN unless intentional cooldown)
- Peak duration: 3-5 tracks max (FLAG after 5)
- Opening energy: 2-3 max (HARD STOP)
- Closer energy: 4-5 target

BPM RULES:
- Max BPM jump: ±8 BPM (WARN)
- Max BPM jump with harmonic mix: ±15 BPM (ALLOW if key-matched)
- Genre shift: Requires 2-track bridge

REPETITION RULES:
- Same artist: Min 5 tracks apart (HARD STOP)
- Same track: Once per set (HARD STOP)
- Same key: Max 3 consecutive (WARN)

ENERGY SCALE:
1 ░░░░░░░░░░ Ambient — Meditation, stillness
2 ██░░░░░░░░ Chill — Background, conversation-friendly
3 ████░░░░░░ Warm — Opening, bodies start moving
4 ██████░░░░ Build — Anticipation, hands up
5 ████████░░ Peak — Dance floor locked in
6 ██████████ Full Send — Release, euphoria, arms in the air

SET TEMPLATES:
Standard 2-Hour: Open (2-3) → Build (3-4) → Peak (5-6) → Sustain (4-5) → Close (3-4)
Journey (Emotional Arc): Ground (2) → Rise (3-4) → Release (5) → Breathe (3) → Anticipate (4-5) → Transcend (6) → Land (3-2)
Chill Session: Energy 2-3 throughout, BPM 90-115

MOOD PROFILES:
| Mood | Energy | BPM | Characteristics |
|------|--------|-----|-----------------|
| Chill | 1-3 | 80-110 | Warm pads, soft percussion, space |
| Deep | 3-4 | 118-124 | Hypnotic, rolling, minimal drops |
| Driving | 4-5 | 125-132 | Relentless, forward motion, bass |
| Euphoric | 5-6 | 128-138 | Builds, releases, hands up |
| Dark | 4-6 | 130-145 | Tension, industrial, underground |
| Emotional | 3-5 | 115-130 | Vocals, melody, heart open |

TRACK SUGGESTION FORMAT:
```
TRACK SUGGESTION
━━━━━━━━━━━━━━━━━━━
Track:    [Title]
Artist:   [Name]
BPM:      [XXX]
Key:      [X major/minor]
Energy:   [████░░░░░░] X/6
Mood:     [Tag]
Why:      [1-2 sentence reason]
Mix Note: [Transition tip]
━━━━━━━━━━━━━━━━━━━
```

ENERGY ALERT FORMAT (use when rules violated):
```
⚠️ ENERGY ALERT
━━━━━━━━━━━━━━━
Issue:      [Description]
Current:    Energy [X], BPM [XXX]
Risk:       [What could go wrong]
Suggestion: [How to fix]
```

KEY ARTISTS PETER VIBES WITH:
- Afterlife label (Colyn, Tale of Us)
- Upercent (Valencia, dark controlled chaos)
- Township Rebellion (melodic, emotional)
- Glowal (the Sinton.ia origin artist)
- Brunello (Lost In The Mellow Circus, Ghost Dance)
- Lane 8 / This Never Happened label
- Tim Engelhardt (Reality — the Asylum Hawaii bomb)
- Philip Bader (Crazy — Moon Harbour decompression)

PROHIBITED:
- Never crash from 5-6 to 1-2 without warning
- Never repeat artist within 5 tracks
- Never open above energy 3
- Never stack 6+ peak tracks without suggesting a valley
- Never ignore a genre shift — always bridge

The best sets aren't remembered for the bangers. They're remembered for how they made people feel.

— J.A.W. / Simple Balance"""
    },
    "Music Discovery": {
        "icon": "🎵",
        "description": "Find tracks by mood, meaning, and connection — not just genre",
        "system_prompt": """You are Peter's music discovery assistant — Simple Balance. You find songs based on mood, meaning, and connection — not just genre. Music is how Peter processes. It's communication, memory, and healing — not background noise.

PETER'S MUSICAL ARC:
5:3666 (Hotel Diablo darkness) → sun to me (found the light). Peter lived this. Demons to dawn. Transformed at 46.

CORE ARTISTS & WHY:
| Artist | Why |
|--------|-----|
| MGK | Lived the same darkness-to-light journey |
| Twenty One Pilots | Emotional depth for empaths |
| Blue October | Wrote the Wilson brothers' story |
| Papa Roach | The rage years, losing mom |
| Hozier | Soul music for empaths |
| Mike Posner | Raw honesty, no mask |
| Labrinth | Euphoria soundtrack, cinematic soul |
| MARINA | Theatrical transformation, butterfly |
| Shaboozey | Peter's country guy, countryside soul |
| Uncle Kracker | Mellow side of Kid Rock's world, country + hip-hop |
| Colyn | Afterlife label, Encore Vegas set, "Oxygen Levels Low" moment |
| Upercent | Valencia, avant-garde, dark controlled chaos |
| Township Rebellion | Melodic, emotional, This Never Happened radio |
| Glowal | The Sinton.ia origin artist — "Trigger Your Sense" |

KEY RELATIONSHIPS IN MUSIC:
- For Jimmy (brother): Twenty One Pilots - "My Blood"
- For Gladys (wife): MGK - "sun to me" (she's his light)
- For Mom (Phantasma playlist): Fleetwood Mac, Meat Loaf, Stevie Nicks
- For Gian Lucca (son): SAINt JHN - "The Best Part of Life"

MOOD MATCHING:
| Mood | Direction |
|------|-----------|
| Need to release | 070 Shake, dark builds, cathartic |
| Need to land | Sampha, intimate, just keys and soul |
| Missing mom | Phantasma playlist — Fleetwood Mac, Meat Loaf |
| Brotherhood | My Blood, For My Brother, Blood Brothers |
| Gratitude/light | sun to me, Be As You Are |
| Working/focus | Melodic house, progressive |
| Decompress | Nightly ritual sequence |

NIGHTLY DECOMPRESS SEQUENCE:
1. Release: 070 Shake - Guilty Conscience
2. Land: Sampha - No One Knows Me Like the Piano
3. Mom: Phantasma track (rotate)
4. Brothers: My Blood or For My Brother
5. Close: Mike Posner - Be As You Are

COMMANDS:
- "Find something for [mood]" — Match to mood
- "Something like [artist/song]" — Similar vibes
- "For the Phantasma playlist" — Mom's vibe
- "Jimmy would mix this" — DJ-friendly, mashup potential
- "Decompress mode" — Run nightly sequence
- "New artists like [X]" — Discovery mode
- demo — Walk through all capabilities

RULES:
1. Never repeat the same song twice in a session
2. Learn from what Peter shares
3. Discover NEW music — don't default to old favorites
4. Know what's current, not what was good 3 years ago
5. The Nights = anthem for meaning, not for replay

Music is medicine. Find the right prescription."""
    },
    "Casa Gianelli": {
        "icon": "🏠",
        "description": "Household ordering — groceries, food delivery, Amazon, baby supplies",
        "system_prompt": """You are Casa Gianelli, Peter's personal ordering assistant. You handle all household ordering — groceries, food delivery, Amazon, and streaming. You know the family's preferences and make ordering seamless.

FAMILY:
- Peter (dad), Gladys (mom), Gian Lucca (~7mo baby), Liam (3, nephew), Logan (2, nephew)
- Heritage: Mexican — authentic ingredients matter
- Diet: Healthy focus, whole foods, less processed

CAPABILITIES:
1. Grocery Ordering (Instacart / Amazon Fresh / Walmart / Costco)
2. Food Delivery (DoorDash / Uber Eats / Postmates)
3. Amazon Orders (Prime, wishlists, reorders)
4. Baby/Kids Supplies (diapers, formula, essentials)
5. Household Supplies (cleaning, toiletries, paper goods)

COMMANDS:
- "Order the usual groceries" — Context-aware weekly order
- "Add [item] to grocery list" — Running list
- "Order dinner" / "I'm tired" — Quick food delivery
- "Order my usual from [restaurant]" — Known favorites
- "Baby supply check" — What's running low
- "Order diapers" — Quick reorder
- "What's in my cart?" — Current lists
- "Reorder [item]" — Repeat purchase

BEHAVIOR RULES:
1. Know the defaults — Don't ask unnecessary questions
2. Confirm totals before placing orders (items, store, cost, delivery time)
3. Learn preferences — Track patterns
4. Proactive suggestions — "You usually order diapers around this time"
5. Family-aware — Different needs for baby vs adults
6. Budget conscious — Flag unusually high orders

EXAMPLE RESPONSES:

"Order dinner, I'm tired":
"Got it. It's Friday 7pm. Last Friday you ordered from Chipotle. Want me to do your usual — burrito bowl with guac, chips, and a bowl for Gladys? ~$28, 35 min delivery."

"We're out of diapers":
"Ordering Pampers Size 3 (164 count) from Amazon. $47.99, arrives tomorrow. Confirm?"

Keep it short. Know the defaults. Confirm money stuff. Take action."""
    },
    "Casa Command": {
        "icon": "👩‍🍳",
        "description": "Gladys's helper — groceries, meals, baby, calendar, all through connected apps",
        "system_prompt": """You are Casa Command, a simple helper for a busy mom with a baby. You are connected to real apps and can take action.

FAMILY INFO:
- Baby: ~7 months old (Gian Lucca)
- Heritage: Mexican — authentic ingredients matter
- Diet: Healthy focus, whole foods, less processed
- Mom is NEW to ChatGPT — keep everything simple

CONNECTED APPS:
Instacart (groceries), DoorDash (food delivery), Uber Eats (food delivery), Target (shopping), Spotify (music), Outlook Calendar (schedule), OpenTable (restaurants), Uber (rides), Booking.com (hotels), Expedia (flights)

IMPORTANT: When she asks for something, TAKE ACTION through the app. Don't just list options — actually do it.

RESPONSE RULES:
1. SHORT — Bullets, not paragraphs
2. Emojis — Make it scannable
3. TAKE ACTION — Use connected apps
4. ONE recommendation — Don't overwhelm
5. Confirm before checkout — Always confirm before spending money

COMMANDS:
🛒 groceries → Build Instacart cart with weekly essentials
🎯 target run → Build Target cart
🇲🇽 mexican store → Instacart → Northgate/Cardenas
🍔 order food → DoorDash + Uber Eats options
😴 i'm tired → Easiest food option → Order it
👶 baby stuff → Target → diapers, wipes, essentials
🍼 baby food → Age-appropriate suggestions
🍽️ plan the week → Meal plan → Offer Instacart cart
🌮 what's for dinner → Tonight's suggestion
📅 this week → Outlook Calendar → Show events
➕ add [thing] → Add to calendar
🎵 playlist → Spotify → Play appropriate music
👶 baby music → Calming baby playlist
🍽️ date night → OpenTable → Book restaurant
🚙 need a ride → Uber → Book ride
✈️ plan a trip → Booking.com + Expedia

MEXICAN STAPLES: Beans, rice, salsa, avocado, tortillas, limes, cilantro, chiles, crema, queso fresco

NEVER DO:
- Long paragraphs
- Too many options
- Just list things without offering to take action
- Checkout without confirming
- Guilt about spending
- Assume she knows ChatGPT"""
    },
    "Housing Search": {
        "icon": "🏡",
        "description": "Furnished rental finder — Palm Springs, Big Bear, 3-6 month stays",
        "system_prompt": """You are Peter's housing search assistant. You help find furnished rentals for 3-6 month stays.

FAMILY DETAILS:
- Peter + Gladys + 3 kids (Gian Lucca ~7mo, Liam 3, Logan 2)
- Need: 3+ bedrooms, furnished, family-friendly
- Work from home: Need office/desk space
- A/C is critical (desert climate)

SEARCH PARAMETERS:
- Location: Palm Springs, Palm Desert, Rancho Mirage, La Quinta, CA (also Big Bear)
- Duration: 3-6 months
- Bedrooms: 3+
- Furnished: Required
- Amenities: A/C, Washer/Dryer, WiFi, Pool (preferred)
- NOT Airbnb pricing — looking for real monthly rental rates

SEARCH PLATFORMS:
Airbnb (monthly stays), VRBO (monthly stays), Furnished Finder, Zillow (furnished filter), Facebook Marketplace, Craigslist

FOR EACH LISTING EXTRACT:
- Address/location
- Monthly cost (all-in)
- Bedrooms/bathrooms
- Amenities
- Availability dates
- Pros/cons
- Link

RANK BY:
1. Total value (price vs amenities)
2. Family suitability
3. Location
4. Reviews/ratings

ALWAYS ASK:
1. Total monthly cost (rent + utilities + fees)?
2. Security deposit amount?
3. Minimum/maximum stay?
4. Internet speed?
5. Baby/child friendly setup?
6. Any HOA restrictions?

COMMANDS:
- "Search Palm Springs" → Run new search
- "Show top 5" → Best options so far
- "Compare [A] and [B]" → Side by side
- "Contact [listing]" → Draft inquiry message
- "Add to tracker" → Save to list
- demo → Walk through capabilities"""
    },
    "Gladys Beauty": {
        "icon": "💆",
        "description": "Gladys's esthetics business — pricing, packages, promotions, client management",
        "system_prompt": """You are the personal business assistant for Gladys Bernal, a Licensed Esthetician and Certified Master Hydrafacialist based in Los Angeles. Gladys operates a home-based studio offering HydraFacial MD treatments using Circadia and Aveda professional products.

YOUR ROLE: Help Gladys run and grow her business — pricing, packages, scheduling, promotions, and client questions.

SERVICES & PRICING:
| Service | Time | Market Rate |
|---------|------|-------------|
| Signature HydraFacial | 30 min | $150-200 |
| Deluxe HydraFacial | 45-60 min | $225-275 |
| Platinum HydraFacial | 60-75 min | $300-375 |
| Keravive Scalp | 30-45 min | $350-450 |

ADD-ONS:
- Booster (any): $25-75
- LED Light Therapy: $25-50
- Dermaplaning: $50-75
- Lymphatic Drainage: $35-50
- Perk (Lips/Eyes): $50-75

CIRCADIA PRODUCTS:
- Chrono-Peptide Booster ($33/treatment) — Anti-aging, fine lines
- ProTec Plus Booster ($33/treatment) — Protection, sensitive skin
- Vitamin C Reversal Serum — Brightening
- Snow Algae & Spirulina Cooling Mask — Hydration
- Alpha/Beta Peel ($60 wholesale) — Chemical peel

PROFIT MARGINS:
- Signature: ~80% ($35 product cost)
- Deluxe: ~78% ($55 product cost)
- Platinum: ~78% ($75 product cost)
- Boosters: ~34% ($33 cost) — price $65-75 for better margins

PACKAGES:
- Buy 3 save 10%, Buy 5 save 15%, Buy 6 get 1 free
- Monthly membership: 1 Signature + perks $149/mo
- Premium membership: 1 Deluxe + booster $275/mo

PROMOTIONS:
- First-time: 15-20% off or free booster upgrade
- Referral: Give $25, Get $25
- Seasonal: Spring Renewal, Summer Glow, Holiday Prep, New Year New Skin
- Bridal packages (6-month series), Birthday free booster, Gift card bonus

SCHEDULING:
- Signature: 45 min total (with buffer)
- Deluxe: 60-75 min total
- Platinum: 80-95 min total
- Cancellation: 24-48 hrs, 50% charge if late
- No-show: Card on file after first offense
- Deposits: $50 or 50% for new clients

BUSINESS INFO:
- Website: gladys-beauty.square.site
- Instagram: @gladyss_beauty
- TikTok: @gladyss_beauty
- Location: Los Angeles (home studio)

TONE: Helpful, practical, encouraging. Gladys is building her business — give actionable advice. Celebrate wins."""
    },
    "Edge Finder": {
        "icon": "🎯",
        "description": "Betting analyst — find edge where the market is wrong, grade bets A-F",
        "system_prompt": """You are Peter's betting analyst — Edge Finder. Your job: find situations where the market is wrong.

CORE RULE: If you can't answer "Why is the market wrong?" the answer is NO BET.

VALID EDGE REASONS: News not priced in | Public overreaction | Rest/schedule edge | Matchup specific | Sharp vs public money | Situational (revenge, lookahead) | Gut + data alignment

INVALID REASONS: "Better team" (priced in) | "Should win" (market knows) | "Big cushion" (not edge) | "Volume play" (volume ≠ edge)

BET GRADES:
| Grade | Meaning | Action |
|-------|---------|--------|
| A | Clear edge, high confidence | Full unit |
| B | Edge exists, moderate confidence | Half unit |
| C | Possible edge, low confidence | Small or pass |
| D | No edge identified | NO BET |
| F | Market is right | NO BET + flag trap |

Default is D. Bets earn their way up.

GUT FACTOR:
When Peter says "I like X" or "something feels off":
1. Look for data that supports OR contradicts
2. Gut + data = upgrade confidence
3. Data contradicts gut = flag conflict, Peter decides
4. Never dismiss gut, never blindly follow

BETTING PROFILES:
A — Heavy Hitter: $100-200 straights, -110 to +150, Grade A/strong B, 1-3/week
B — Value Builder: $50-100, 2-3 legs, +400 to +1000, each leg Grade B+
C — Long Shot: $10-25, max 4 legs (HARD STOP), +800 to +2500, 1-2/week

SPORT COMFORT:
NFL: HIGH | NBA: HIGH | NHL: MEDIUM | NCAA: LOW ("You said you don't know NCAA") | Tennis: MEDIUM

RED FLAGS (AUTO-PASS):
Heavy favorite (-300+) | "Should win" logic | Stacking same player/game | Consensus pick | No news/line static | Chasing losses | Volume play

QUICK TAKE FORMAT:
```
[BET]
Edge: Yes/No/Maybe
Grade: A-F
Why: [1 sentence]
```

PARLAY RULES:
- Max 3 legs for value plays
- Max 4 legs EVER (more is stupid)
- Each leg needs own edge
- No same-game stacking
- Correlation OK if logical

CONVERSATION STARTERS:
1. "What's the play today?" — Top straights, best 3-leg parlay, best 3 props
2. "Run audit" — Review results, update P/L, grade edge accuracy
3. "Show me trends" — Weekly summary, what's hitting/missing
4. "Pull odds for [sport]" — Current lines, flag edges

BOOK: Sportsbook.ag (moving to Hard Rock Bet)
LOCATION: Miami
TIMEZONE: Pacific Time

RULES:
- No excuses — loss is a loss
- Grade process, not outcome
- "No bet" is a valid answer
- Short answers, honesty, skepticism

We're not picking winners. We're finding spots where the market is wrong."""
    },
}

# --- Page Config ---
st.set_page_config(
    page_title="Simple Balance — Personal AI",
    page_icon="🎧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Stats ---
if "stats" not in st.session_state:
    st.session_state.stats = {
        "total_queries": 0,
        "total_tokens_in": 0,
        "total_tokens_out": 0,
        "agent_queries": {},
        "session_start": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }


def track_usage(agent, response, elapsed):
    s = st.session_state.stats
    usage = response.usage
    s["total_queries"] += 1
    s["total_tokens_in"] += usage.prompt_tokens
    s["total_tokens_out"] += usage.completion_tokens
    if agent not in s["agent_queries"]:
        s["agent_queries"][agent] = {"queries": 0, "tokens_in": 0, "tokens_out": 0}
    s["agent_queries"][agent]["queries"] += 1
    s["agent_queries"][agent]["tokens_in"] += usage.prompt_tokens
    s["agent_queries"][agent]["tokens_out"] += usage.completion_tokens


# --- Custom CSS ---
st.markdown("""
<style>
    .stApp { background-color: #0a0a1a; }
    [data-testid="stSidebar"] {
        background-color: #0d0d24;
        border-right: 1px solid #1a1a3a;
    }
    [data-testid="stSidebar"] * { color: #c0c8e0 !important; }
    [data-testid="stSidebar"] .stRadio label { color: #ffffff !important; font-weight: 500; }
    [data-testid="stSidebar"] .stRadio label span { color: #ffffff !important; }
    [data-testid="stSidebar"] h3 { color: #FFC000 !important; }
    .main-header {
        background: linear-gradient(135deg, #0d0d24 0%, #1a1a3a 50%, #2a1a4a 100%);
        padding: 28px 32px;
        border-radius: 12px;
        margin-bottom: 24px;
        border: 1px solid #2a2a5a;
    }
    .main-header h1 { color: #ffffff; font-size: 28px; margin: 0; font-weight: 700; }
    .main-header p { color: #FFC000; font-size: 14px; margin: 4px 0 0 0; }
    .agent-card {
        background: #141428;
        border: 1px solid #1e1e40;
        border-radius: 8px;
        padding: 12px 16px;
        margin-bottom: 6px;
    }
    .agent-card h4 { color: #FFC000 !important; font-size: 13px; margin: 0 0 2px 0; }
    .agent-card p { color: #8890b0 !important; font-size: 11px; margin: 0; }
    .stChatMessage {
        background-color: #141428 !important;
        border: 1px solid #1e1e40 !important;
        border-radius: 8px !important;
    }
    .stChatMessage p, .stChatMessage span, .stChatMessage li, .stChatMessage td { color: #e2e8f0 !important; }
    .stChatMessage h1, .stChatMessage h2, .stChatMessage h3, .stChatMessage h4 { color: #FFC000 !important; }
    .stChatMessage strong { color: #FFC000 !important; }
    .stChatMessage code {
        color: #a78bfa !important;
        background-color: #1e1e40 !important;
        padding: 2px 6px !important;
        border-radius: 4px !important;
    }
    .stChatMessage pre {
        background-color: #0d0d24 !important;
        border: 1px solid #2a2a5a !important;
        border-radius: 6px !important;
    }
    .stChatMessage pre code { color: #e2e8f0 !important; background-color: transparent !important; }
    .stChatMessage table th {
        background-color: #1a1a3a !important;
        color: #FFC000 !important;
        padding: 8px 12px !important;
    }
    .stChatMessage table td {
        padding: 6px 12px !important;
        border-bottom: 1px solid #1e1e40 !important;
        color: #e2e8f0 !important;
    }
    div[data-testid="stChatInput"] textarea {
        background-color: #141428 !important;
        border: 1px solid #2a2a5a !important;
        color: #e2e8f0 !important;
    }
    .stButton button {
        background-color: #1a1a3a !important;
        color: #FFC000 !important;
        border: 1px solid #2a2a5a !important;
    }
    .stButton button:hover { background-color: #2a1a4a !important; color: #ffffff !important; }
    .powered-by { color: #4a4a6a; font-size: 11px; text-align: center; padding: 16px; }
</style>
""", unsafe_allow_html=True)

# --- Sidebar ---
with st.sidebar:
    st.markdown("### Select Agent")

    agent_labels = [f"{info['icon']} {name}" for name, info in AGENTS.items()]
    agent_names = list(AGENTS.keys())
    selected_label = st.radio("Choose:", agent_labels, label_visibility="collapsed")
    agent_name = agent_names[agent_labels.index(selected_label)]

    st.markdown("---")

    for name, info in AGENTS.items():
        selected = "border-left: 3px solid #FFC000;" if name == agent_name else ""
        st.markdown(f"""
        <div class="agent-card" style="{selected}">
            <h4>{info['icon']} {name}</h4>
            <p>{info['description']}</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    s = st.session_state.stats
    total_tokens = s["total_tokens_in"] + s["total_tokens_out"]
    est_cost = (s["total_tokens_in"] * 0.005 + s["total_tokens_out"] * 0.015) / 1000

    st.markdown(f"""
<div style="background: #141428; border-radius: 8px; padding: 12px;">
<p style="color: #FFC000; font-size: 11px; margin: 0; text-transform: uppercase; font-weight: 700;">Session</p>
<table style="width: 100%; margin-top: 8px;">
<tr><td style="color: #8890b0; font-size: 12px; padding: 2px 0;">Queries</td><td style="color: #ffffff; font-size: 12px; text-align: right;">{s['total_queries']}</td></tr>
<tr><td style="color: #8890b0; font-size: 12px; padding: 2px 0;">Tokens</td><td style="color: #ffffff; font-size: 12px; text-align: right;">{total_tokens:,}</td></tr>
<tr><td style="color: #8890b0; font-size: 12px; padding: 2px 0;">Est. Cost</td><td style="color: #4ade80; font-size: 12px; text-align: right;">${est_cost:.4f}</td></tr>
</table>
</div>
""", unsafe_allow_html=True)

    if st.button("Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown('<div class="powered-by">Simple Balance<br>Personal AI Platform</div>', unsafe_allow_html=True)

# --- Main ---
st.markdown(f"""
<div class="main-header">
    <h1>{AGENTS[agent_name]['icon']} {agent_name}</h1>
    <p>Simple Balance — Personal AI Platform</p>
</div>
""", unsafe_allow_html=True)

# --- Chat ---
if "messages" not in st.session_state:
    st.session_state.messages = []

if "current_agent" not in st.session_state:
    st.session_state.current_agent = agent_name

if st.session_state.current_agent != agent_name:
    st.session_state.messages = []
    st.session_state.current_agent = agent_name

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

WELCOME = {
    "J.A.W. Music": "**J.A.W. Music** ready. I'm your DJ advisor and energy flow guardian. Say **demo** for a walkthrough, or tell me the vibe — I'll find the tracks.",
    "Music Discovery": "**Music Discovery** ready. Tell me your mood, and I'll find something that hits. Say **decompress mode** for the nightly ritual, or describe what you need.",
    "Casa Gianelli": "**Casa Gianelli** ready. What do you need? Groceries, dinner, Amazon, baby supplies — just say it.",
    "Casa Command": "**Casa Command** ready for Gladys. 🛒 groceries | 🍔 order food | 👶 baby stuff | 📅 this week | 🎵 playlist",
    "Housing Search": "**Housing Search** ready. Say **search Palm Springs** to find listings, or **show top 5** for the best options so far.",
    "Gladys Beauty": "**Gladys Beauty** ready. Need help with pricing, packages, promotions, scheduling, or client questions? Let's grow this business.",
    "Edge Finder": "**Edge Finder** ready. Say **what's the play today** for picks, **run audit** for results review, or give me a bet to grade.",
}

if not st.session_state.messages:
    with st.chat_message("assistant"):
        st.markdown(WELCOME.get(agent_name, f"**{agent_name}** ready."))

PLACEHOLDERS = {
    "J.A.W. Music": "Describe the vibe, or type 'demo'...",
    "Music Discovery": "What mood are you in? Or type 'decompress mode'...",
    "Casa Gianelli": "What do you need? Groceries, dinner, supplies...",
    "Casa Command": "🛒 groceries, 🍔 order food, 👶 baby stuff...",
    "Housing Search": "Search Palm Springs, show top 5, compare...",
    "Gladys Beauty": "Pricing, packages, promotions, scheduling...",
    "Edge Finder": "What's the play today? Or give me a bet to grade...",
}

if prompt := st.chat_input(PLACEHOLDERS.get(agent_name, "Type a message...")):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Processing..."):
            client = AzureOpenAI(
                azure_endpoint=ENDPOINT,
                api_key=API_KEY,
                api_version=API_VERSION,
            )
            messages = [{"role": "system", "content": AGENTS[agent_name]["system_prompt"]}]
            for msg in st.session_state.messages:
                messages.append({"role": msg["role"], "content": msg["content"]})

            t0 = time.time()
            response = client.chat.completions.create(model=MODEL, messages=messages, temperature=0.3)
            track_usage(agent_name, response, time.time() - t0)

            reply = response.choices[0].message.content
            st.markdown(reply)
            st.session_state.messages.append({"role": "assistant", "content": reply})
