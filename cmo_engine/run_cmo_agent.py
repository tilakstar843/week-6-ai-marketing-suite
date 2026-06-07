import os
import json
import urllib.request
import urllib.error
try:
    from .config import BUSINESS_PROFILE
except ImportError:
    from config import BUSINESS_PROFILE

# Core Pre-generated High-Quality Data (Barista level detailing)
MOCK_BRAND_BIBLE = """# Brand Bible: AeroBeans Coffee
*Single Source of Truth (SSOT)*

---

## 1. Executive Brand Overview
* **Business Summary**: AeroBeans Coffee is a direct-to-consumer specialty coffee subscription service. We combine the art of artisanal roasting with an AI-powered taste matching algorithm. We solve the problem of generic, stale store-bought coffee by delivering custom-roasted single-origin beans directly to customers' doors within 48 hours of roasting.
* **Brand Story**: Founded in Bangalore, the Silicon Valley of India, AeroBeans was born out of frustration. Our founders, a software developer and an artisanal coffee roaster, realized that while tech workers drink gallons of coffee, they either settle for stale instant packets or pay premium prices for coffee that doesn't match their specific taste profile. We set out to build a roast-on-demand engine that matches flavor chemistry with consumer psychology.
* **Mission Statement**: To connect urban professionals and coffee enthusiasts with their perfect cup of coffee through tech-enabled taste matching and hyper-fresh, sustainable roasting.
* **Vision Statement**: To become India's leading digital coffee roastery, redefining how the modern generation discovers, purchases, and experiences specialty coffee.
* **Core Values**:
  1. *Uncompromised Freshness*: Roasting on demand, delivering within 48 hours of roast.
  2. *Artisanal Precision*: Sourcing transparently from single-origin estates in Coorg and Chikmagalur.
  3. *Scientific Taste Profiling*: Using technology to demystify specialty coffee for everyone.
  4. *Conscious Sustainability*: Ensuring fair-trade practices for farmers and 100% biodegradable packaging.
* **Brand Purpose**: To power modern productivity and creativity, one meticulously roasted, perfectly tailored bean at a time.
* **Brand Promise**: The freshest coffee you have ever tasted, custom-matched to your personal taste profile, delivered to your door.

---

## 2. Market Dynamics & Intelligence
* **Industry Overview & Trends**: The Indian specialty coffee market is experiencing a massive growth wave. Consumers are transitioning from instant coffee to whole-bean/drip brewing. Key trends include: personalization, transparency of origin, and convenience-first subscription models.
* **Opportunities & Threats**:
  * *Opportunity*: High growth in home-brewing trends among remote tech workers.
  * *Threat*: Premium pricing resistance in smaller markets; intense competition from funded cafe chains.
* **Growth Vectors**: B2B office subscriptions for startups, corporate gifting, and local brand collaborations.

---

## 3. Deep-Dive Customer Psychology
* **Audience Segmentation**:
  * *Primary*: Working professionals (25-45), tech employees, managers, and entrepreneurs who consume coffee daily as a productivity fuel and lifestyle choice.
  * *Secondary*: Remote workers, freelancers, and college students who enjoy the ritual of home brewing.
* **Demographics & Psychographics**:
  * *Demographics*: Income bracket ₹80,000+/month, urban metro areas (Bangalore, Mumbai, Delhi-NCR, Pune).
  * *Psychographics*: Values productivity, values organic food, reads tech blogs, active on LinkedIn/Instagram.
* **Desires, Pain Points & Friction**:
  * *Desires*: High-energy productivity, rich bar-quality espresso or pour-over at home, feeling sophisticated.
  * *Pain Points*: Stale coffee beans, confusion over tasting notes (what does 'stone fruit acidity' mean?), lack of time to visit cafes.
  * *Friction (Objections)*: "Specialty coffee requires expensive equipment", "Subscription is too expensive", "What if I don't like the taste?".
* **Customer Journey**:
  1. *Awareness*: Discovers AeroBeans through an Instagram reel showing the "AI Coffee Quiz".
  2. *Consideration*: Takes the taste quiz, receives a custom profile, and reads about the 48-hour roasting guarantee.
  3. *Conversion*: Orders the Starter Pack (3 samples) at ₹599.
  4. *Retention*: Receives perfect coffee, subscribes to the monthly Explorer pack.
  5. *Advocacy*: Shares their custom coffee profile on LinkedIn and Instagram, referring friends.

---

## 4. Strategic Positioning Framework
* **Positioning Statement**: For daily coffee-drinking urban professionals who feel overwhelmed by complex coffee jargon but demand premium quality, AeroBeans is the subscription service that matches your taste preferences with freshly roasted single-origin beans, because we combine AI flavor matching with direct-from-farm roasting.
* **Unique Value Proposition (UVP)**: AI-matched taste profiles meet farm-fresh roasting, delivered to your door within 48 hours.
* **Competitive Differentiators**:
  1. *Freshness Window*: 48-hour delivery post-roasting vs. weeks on supermarket shelves.
  2. *Algorithmic Personalization*: Eliminates the guesswork of choosing beans.
  3. *Biodegradable Zipper Packaging*: Premium feel without environmental guilt.
* **Brand Perception Goal**: "AeroBeans makes specialty coffee effortless, fresh, and perfectly tailored to my working day."

---

## 5. Brand Persona & Voice Architecture
* **Personality Traits & Archetypes**: Primary archetype: **The Creator** (imaginative, tech-driven, bar-raising). Secondary: **The Sage** (knowledgeable barista, guiding the consumer).
* **Tone of Voice (ToV) Guidelines**:
  * *Friendly & Approachable*: بار-quality coffee shouldn't feel snobby.
  * *Tech-forward & Smart*: Use data-oriented but simple vocabulary.
  * *Artisanal & Passionate*: Highlight the farm, the farmer, and the roast profile.
  * *Say This*: "Roasted to order this morning. Packaged for you."
  * *Don't Say This*: "Utilizing state-of-the-art thermal roasting matrices to maximize biochemical compound extraction."
* **Customer Experience (CX) Principles**: Fast response times (under 5 minutes on WhatsApp/Telegram), no bot-like script responses, proactive notifications on shipping/roasting dates.

---

## 6. Core Messaging Matrix
* **Elevator Pitch**: AeroBeans Coffee is an AI-powered subscription roastery that takes the guesswork out of specialty coffee. You take a 60-second taste quiz, and we automatically match, roast, and ship single-origin beans from local farms directly to your door within 48 hours of roasting.
* **One-Line Description**: Freshly roasted, AI-personalized specialty coffee subscription.
* **Taglines**:
  1. *Freshly Roasted. Scientifically Personal.*
  2. *Your Perfect Cup, Decoded.*
  3. *From Roaster to Desk in 48 Hours.*
* **Value Pillars**:
  * *Pillar 1: Roast-on-Demand Freshness* (Bar-quality at home)
  * *Pillar 2: Guided Personalization* (No more guessing flavor notes)
  * *Pillar 3: Ethical Farm-to-Cup Sourcing* (Supporting local Indian estates)
* **Core Narrative Themes**: The science of taste, supporting Indian coffee farmers, remote work fuel.

---

## 7. Visual & Aesthetic Direction
* **Design & Logo Philosophy**: Minimalist, clean lines, combining a stylized coffee bean with an aerodynamic digital signal.
* **Color Palette Psychology**:
  * *Primary*: Deep Espresso Slate (#1E1610) - Represents rich coffee body, premium quality.
  * *Secondary*: Creamy Barista Oat (#F4EFEA) - Clean contrast, warm and inviting.
  * *Accent*: Aero Emerald (#2D6A4F) - Represents sustainability, farm origins, fresh energy.
* **Typography**:
  * *Headings*: Playfair Display or Outfit (Sophisticated, modern).
  * *Body*: Inter or Roboto (Clean, highly legible for digital screens).
* **Photography Direction**: High-contrast studio shots, warm natural lighting, shallow depth of field, showcasing the beans, packaging, and the brewing process.
* **Consistency Rules**: Avoid bright neon colors, messy hand-drawn scribbles, or cheap-looking generic vectors.

---

## 8. Cross-Channel Content Strategy
* **Content Pillars**:
  1. *Coffee Education*: How to grind, how to brew, how to store.
  2. *Taste Demystified*: The science behind acidity, body, and aroma.
  3. *Behind the Roast*: Meet the farmers, watch the roasting machine.
  4. *Urban Productivity*: Remote work tips, workspace aesthetics.
* **Content Ideation Engine**: Instagram reels showcasing fast drip methods, LinkedIn stories of founders' startup journey, blog posts on local Indian beans.

---

## 9. Omni-Channel Social Media Blueprint
* **LinkedIn**: Target founders, tech leads, remote workers. Share text-heavy, high-value posts on productivity, coffee chemistry, and supply chain ethics.
* **Instagram**: Focus on aesthetic reels, packaging reveals, brewing tutorials, user-generated coffee corner aesthetics.
* **WhatsApp & Telegram**: Direct customer ordering, instant updates, custom loyalty discount campaigns.

---

## 10. High-Conversion Website Framework
* **Homepage Architecture**:
  * *Hero Section*: Animated video background of coffee roasting. Headline: "Freshly Roasted. Scientifically Personal." CTA: "Take the Coffee Taste Quiz".
  * *Three-Step Explainer*: Quiz -> We Match & Roast -> Delivered in 48 Hours.
  * *Product Grid*: Cards showing Starter Pack, Explorer, and Master boxes.
  * *Testimonial Carousel*: Developer & Creator reviews.
  * *Telegram Bot Section*: Direct order entry point.
* **Conversion Rate Optimization (CRO)**: Offering a 10% discount for orders completed through the Telegram Bot to drive chatbot adoption.

---

## 11. Search Intent & SEO Strategy
* **Target Topics**: "best coffee beans online India", "how to make pour over coffee", "fresh roasted coffee subscription Bangalore", "coffee beans direct from farm".
* **Blog Architecture**: Categories: Brewing Guides, Coffee Science, Bean Origins, Modern Productivity.

---

## 12. Full-Funnel Marketing Lifecycle
* **Top of Funnel (Awareness)**: Instagram reels showcasing aesthetic brewing setups; LinkedIn posts on the history of Chikmagalur coffee.
* **Middle of Funnel (Consideration)**: "Which Brewing Method is Best for You?" interactive quiz; email newsletters explaining the chemical difference between supermarket coffee and fresh roasted.
* **Bottom of Funnel (Conversion)**: Retargeting ads for the Starter Pack (₹599) with "Try now - 100% money back taste guarantee".
* **Post-Purchase (Retention)**: Subscription reminders, coffee recipe inserts, referral code for a free bag on inviting friends.

---

## 13. High-Performance Advertising Framework
* **Creative Ad Angles**:
  * *The Comparison*: Showing stale store coffee sitting on shelves vs. AeroBeans roasted today and shipped.
  * *The Problem-Solver*: "Why does your coffee taste bitter? (Spoiler: It's stale)".
* **Hooks**: "Stop drinking months-old store coffee.", "This AI knows your coffee taste better than you do."

---

## 14. Growth & Velocity Strategy
* **Organic Loops**: "Aerobeans Office Program" - get a free grinder for your startup if 5 employees subscribe.
* **Partnerships**: Co-marketing with modern productivity tools (e.g., Notion, screen-bar lamp brands).

---

## 15. Tactical 30-Day Go-To-Market Plan
* **Week 1**: Set up landing page, launch AI taste quiz, publish first 3 blog posts.
* **Week 2**: Send samples to top Bangalore founders/creators, launch Instagram ads.
* **Week 3**: Launch the Telegram Bot ordering, run launch discount codes.
* **Week 4**: Evaluate subscriber acquisition costs (CAC), roll out referral loops.
"""

MOCK_MARKETING_CONTENT = {
    "keyword": "fresh roasted coffee beans online Bangalore",
    "blog_title": "Why Hyper-Fresh Coffee Beans Are Key to Your Morning Productivity",
    "meta_title": "Fresh Roasted Coffee Beans Online Bangalore | AeroBeans Coffee",
    "meta_description": "Order fresh roasted coffee beans online in Bangalore. AI taste-matched, roasted to order, and delivered to your desk in 48 hours. Taste the difference today!",
    "blog": """# Why Hyper-Fresh Coffee Beans Are Key to Your Morning Productivity

If you are like most working professionals in Bangalore, your morning coffee is not just a beverage—it's a critical launchpad for your daily productivity. Whether you are debugging code, drafting client proposals, or designing user interfaces, that first sip sets the tone for your entire working day.

However, did you know that the coffee beans you buy from local grocery stores might have been roasted months ago?

Here is the scientific reality: coffee beans are active organic compounds. The moment roasting concludes, they begin a process called **degassing**—releasing carbon dioxide and rapidly oxidizing. Within two to three weeks, the delicate oils that give specialty coffee its rich flavor notes, smooth body, and clean energy vanish. What remains is a stale, bitter cup that leaves you feeling sluggish instead of focused.

Here is why upgrading to hyper-fresh, roast-on-demand coffee beans will transform your mornings:

## 1. Clean Energy Without the Crash
Stale coffee contains oxidized oils that are harder on your digestive system and can cause mild jitters, acid reflux, and a sudden energy crash. Hyper-fresh coffee, roasted within 48 hours, delivers clean, sustained caffeine absorption, keeping you focused through back-to-back meetings.

## 2. Decoded Flavor Profiles
When coffee is fresh, you don't need sugar or syrups. You can actually taste the natural sweetness, chocolate undertones, or bright berry notes of single-origin estates from Chikmagalur. It turns a boring habit into an inspiring daily ritual.

## 3. The Barista Experience at Your Desk
Home brewing has become incredibly simple. With a basic French Press or a pour-over dripper, fresh roasted beans bloom beautifully, filling your home workspace with a rich aroma that signals your brain it's time to create.

At **AeroBeans Coffee**, we roast single-origin beans in Bangalore only after you place your order. We deliver them to your door within 48 hours. By taking our 60-second Taste Quiz, we match you with the perfect beans for your specific brewing method and flavor preferences.

Stop settling for stale supermarket coffee. Experience how real, freshly roasted coffee beans can supercharge your workday.
""",
    "instagram_caption": "☕ Stop drinking months-old supermarket coffee! Did you know that coffee loses its flavor and energy boosters just 14 days after roasting? \n\nAt AeroBeans, we roast your beans ONLY after you order, delivering them to your Bangalore doorstep within 48 hours. Rich, smooth, and custom-matched to your taste buds. \n\n👉 Click the link in bio to take our 60-second Coffee Quiz and claim 10% off your first subscription order! \n\n#specialtycoffee #freshroasted #bangalorecoffee #homebrewing #arabicabeans #coffeetime #productivityfuel #aerobeans",
    "linkedin_post": "Coffee isn't just a morning habit; it's a productivity engine. ☕\n\nBut if you're buying off-the-shelf coffee, you're likely drinking beans roasted months ago. Over time, coffee oxidizes, losing its organic flavor oils and leaving behind bitter compounds that cause acid reflux and energy crashes.\n\nAt AeroBeans Coffee, we've merged technology with craft roasting:\n1. Our Taste Quiz matches bean profiles with your preferences.\n2. We roast to order at our Bangalore hub.\n3. We deliver it to your desk within 48 hours of roasting.\n\nThe result? Clean energy, no caffeine crashes, and a premium taste profile that elevates your workspace ritual.\n\nReady to upgrade your remote work fuel? Let's decode your flavor profile.\n\n👉 Learn more at: https://aerobeans.coffee\n\n#Productivity #RemoteWork #Entrepreneurship #SpecialtyCoffee #BangaloreStartups #D2C"
}

def generate_brand_bible(api_key=None):
    """
    Generates a Brand Bible. Calls Gemini API if api_key is provided,
    otherwise returns the highly detailed AeroBeans pre-generated copy.
    """
    if not api_key:
        return MOCK_BRAND_BIBLE
        
    prompt = f"""
    Act as a world-class Chief Marketing Officer (CMO), Enterprise Brand Strategist, and Consumer Psychology Expert. 
    Build a comprehensive, execution-ready Brand Bible for the following business:
    
    Business Name: {BUSINESS_PROFILE['business_name']}
    Industry / Niche: {BUSINESS_PROFILE['industry_niche']}
    Geographic Location: {BUSINESS_PROFILE['geographic_location']}
    Core Offerings: {BUSINESS_PROFILE['core_offerings']}
    Target Audience: {BUSINESS_PROFILE['target_audience']}
    Primary Business Goal: {BUSINESS_PROFILE['business_goal']}
    Key Competitors: {BUSINESS_PROFILE['key_competitors']}
    Unique Selling Proposition (USP): {BUSINESS_PROFILE['unique_selling_proposition']}
    Preferred Brand Personality & Tone: {BUSINESS_PROFILE['brand_personality_tone']}
    Primary Marketing Channels: {BUSINESS_PROFILE['primary_channels']}
    
    Please structure the output exactly according to the 15-point blueprint:
    1. Executive Brand Overview
    2. Market Dynamics & Intelligence
    3. Deep-Dive Customer Psychology
    4. Strategic Positioning Framework
    5. Brand Persona & Voice Architecture
    6. Core Messaging Matrix
    7. Visual & Aesthetic Direction
    8. Cross-Channel Content Strategy
    9. Omni-Channel Social Media Blueprint
    10. High-Conversion Website Framework
    11. Search Intent & SEO Strategy
    12. Full-Funnel Marketing Lifecycle
    13. High-Performance Advertising Framework
    14. Growth & Velocity Strategy
    15. Tactical 30-Day Go-To-Market Plan
    
    Make it extremely detailed, tailored, and action-oriented. Provide Markdown output.
    """
    
    try:
        content = call_gemini_api(api_key, prompt)
        if content:
            return content
    except Exception as e:
        print(f"Gemini API call failed, falling back to pre-generated content. Error: {e}")
        
    return MOCK_BRAND_BIBLE

def generate_marketing_content(api_key=None):
    """
    Generates SEO and social media content. Calls Gemini API if api_key is provided,
    otherwise returns the highly detailed AeroBeans pre-generated dictionary.
    """
    if not api_key:
        return MOCK_MARKETING_CONTENT
        
    prompt = f"""
    You are the AI CMO of {BUSINESS_PROFILE['business_name']}.
    Your job is to create weekly SEO and social media content.
    
    Business: {BUSINESS_PROFILE['business_name']}
    Website: {BUSINESS_PROFILE['website_url']}
    Location: {BUSINESS_PROFILE['geographic_location']}
    Target Audience: {BUSINESS_PROFILE['target_audience']}
    
    Generate:
    - SEO Keyword
    - Blog Title
    - Meta Title (under 60 chars)
    - Meta Description (under 160 chars)
    - SEO Blog Article (in Markdown)
    - Instagram Caption (engaging, includes hashtags)
    - LinkedIn Post (professional, value-driven)
    
    STRICT OUTPUT FORMAT RULES:
    - Return ONLY a raw valid JSON object. 
    - Do NOT wrap the JSON in markdown code blocks.
    - Start your response directly with the opening curly brace {{ and end with the closing curly brace }}.
    
    Desired JSON Structure:
    {{
      "keyword": "string",
      "blog_title": "string",
      "meta_title": "string",
      "meta_description": "string",
      "blog": "string (Markdown format content here)",
      "instagram_caption": "string",
      "linkedin_post": "string"
    }}
    """
    
    try:
        response_text = call_gemini_api(api_key, prompt)
        if response_text:
            # Try to sanitize the response in case it contains markdown formatting
            sanitized = response_text.replace("```json", "").replace("```", "").strip()
            data = json.loads(sanitized)
            return data
    except Exception as e:
        print(f"Gemini API content call failed, falling back to pre-generated content. Error: {e}")
        
    return MOCK_MARKETING_CONTENT

def call_gemini_api(api_key, prompt):
    """
    Makes a raw HTTP request to the Gemini API to avoid dependency issues.
    """
    url = f"https://generativetoolkit.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
    
    # Check fallback standard url if model name is different
    # Try gemini-1.5-flash which is widely available in beta
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={api_key}"
    
    headers = {
        "Content-Type": "application/json"
    }
    
    body = {
        "contents": [
            {
                "parts": [
                    {
                        "text": prompt
                    }
                ]
            }
        ],
        "generationConfig": {
            "temperature": 0.7
        }
    }
    
    data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    
    with urllib.request.urlopen(req, timeout=30) as response:
        res_body = response.read().decode("utf-8")
        res_json = json.loads(res_body)
        return res_json['candidates'][0]['content']['parts'][0]['text']
