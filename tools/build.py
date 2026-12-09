"""Generates the static pages for thewellness.center into ../site."""
import os, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXISTING = "https://gosiamoore.as.me/"
NEW = "https://empty-tuberose-38d.notion.site/36f653ae74b18027a9d0f53986f51787?pvs=105"
TITLE = "Calabria - The Wellness Center"
CONTACT = "christian@thewellness.center"

NAV = [("/", "Health &amp; Wellness"), ("/counseling/", "Counseling"), ("/resources/", "How Does This Work?")]

DISCLAIMER = ("All information provided by Gosia Moore and on thewellness.center is for educational purposes only "
  "and is not intended to diagnose, treat, cure, or prevent any disease. These statements have not been evaluated by the FDA. "
  "Gosia Moore is not a Medical Doctor or Doctor of Osteopathy and does not diagnose or prescribe. The biofeedback and "
  "frequency-based wellness systems used in this practice are non-medical and do not replace professional healthcare.")

def book_buttons(extra=""):
    return f'''<div class="btns {extra}">
      <a class="btn" href="{NEW}">New clients &ndash; book now</a>
      <a class="btn ghost" href="{EXISTING}">Existing clients only &ndash; book now</a>
    </div>'''

def page(path, title, desc, body, current):
    nav = "\n".join(
        f'<li><a href="{h}"{" aria-current=page" if h == current else ""}>{t}</a></li>' for h, t in NAV)
    full_title = TITLE if path == "/" else f"{title} &mdash; {TITLE}"
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://thewellness.center{path}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://thewellness.center/assets/img/hero.webp">
<link rel="icon" href="/assets/img/logo.webp">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site">
  <div class="wrap">
    <a class="brand" href="/"><img src="/assets/img/logo.webp" alt="" width="52" height="52"><span>Calabria<small>The Wellness Center</small></span></a>
    <button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
    <nav class="main" id="nav" aria-label="Main"><ul>{nav}</ul></nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site">
  <div class="wrap">
    <div class="cols">
      <div><h4>Calabria &ndash; The Wellness Center</h4><p>Personalized wellness consultations, in person or from your home or office.</p></div>
      <div><h4>Book</h4><ul><li><a href="{NEW}">New clients</a></li><li><a href="{EXISTING}">Existing clients</a></li><li><a href="/counseling/">Counseling</a></li></ul></div>
      <div><h4>Contact</h4><ul><li><a href="mailto:{CONTACT}">{CONTACT}</a></li></ul></div>
    </div>
    <p class="disclaimer">{DISCLAIMER}<br><br>&copy; <span id="yr">2026</span> Calabria LLC &middot; Calabria &ndash; The Wellness Center</p>
  </div>
</footer>
<script>
document.getElementById('yr').textContent=new Date().getFullYear();
const b=document.querySelector('.menu-btn'),n=document.getElementById('nav');
b.addEventListener('click',()=>{{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)}});
</script>
</body>
</html>
'''
    out = ROOT / path.strip("/") / "index.html" if path != "/" else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")

def redirect(path, to):
    out = ROOT / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Redirecting…</title>
<link rel="canonical" href="https://thewellness.center{to}"><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={to}"></head>
<body><p><a href="{to}">Continue to thewellness.center{to}</a></p></body></html>
''', encoding="utf-8")

# ---------------- HOME ----------------
home = f'''
<section class="hero" style="background-image:url('/assets/img/hero.webp')">
  <div class="wrap">
    <p class="eyebrow" style="color:#f0d9b5">Health &amp; Wellness</p>
    <h1>Calabria, your Center for Health &amp; Wellness</h1>
    <p>Experience a personalized wellness consultation&mdash;available in person or conveniently from your home or office.</p>
    {book_buttons()}
  </div>
</section>

<section>
  <div class="wrap" style="max-width:820px;text-align:center">
    <p class="eyebrow">Our approach</p>
    <h2>Body, mind and soul, in one connected whole</h2>
    <p class="lede" style="margin:0 auto 18px">Our innovative holistic health and wellness approach is rooted in the unified connection of body, mind, and soul&mdash;promoting complete well-being and vibrant living.</p>
    <p>Through quantum biology coaching, we empower you to engage fully in every aspect of life. We offer a diverse range of Naturopathy services and &ldquo;Individualized Microcurrent Frequency&rdquo; (IMF) program groups, each designed to support your unique path to wellness. Every program group is dedicated to harmonizing and restoring balance within your Bioenergetic Field.</p>
  </div>
</section>

<section class="alt">
  <div class="wrap split">
    <img src="/assets/img/gosia.webp" alt="Gosia Moore, health and wellness coach" loading="lazy">
    <div>
      <p class="eyebrow">Meet your health &amp; wellness coach</p>
      <h2>Gosia Moore, Cd.Ph.D</h2>
      <p>All your appointments will take place in our soothing office environment with a fully private room, complimentary tea and water, and individualized care.</p>
      {book_buttons()}
    </div>
  </div>
</section>

<section>
  <div class="wrap split rev">
    <div>
      <p class="eyebrow">In-person and remote options</p>
      <h2>Wherever you are</h2>
      <p>Our office is conveniently located in the Woodlands, Texas. Can&rsquo;t make it into the office? No worries &ndash; we&rsquo;ve got you covered with teletherapy and remote testing.</p>
      <p><a href="/resources/">How does this work? &rarr;</a></p>
    </div>
    <div class="banner" style="background-image:url('/assets/img/office.webp')" role="img" aria-label="Calm natural setting"></div>
  </div>
</section>

<section class="alt">
  <div class="wrap" style="text-align:center">
    <p class="eyebrow">Our services</p>
    <h2>Ways we support your wellness</h2>
    <div class="services">
      <div class="card"><img src="/assets/img/icon_scan.webp" alt="" loading="lazy"><h3>Quantum Body Scan</h3></div>
      <div class="card"><img src="/assets/img/icon_naturo.webp" alt="" loading="lazy"><h3>Naturopathy</h3></div>
      <div class="card"><img src="/assets/img/icon_coach.webp" alt="" loading="lazy"><h3>Wellness Coaching</h3></div>
      <div class="card"><img src="/assets/img/icon_imf.webp" alt="" loading="lazy"><h3>Microcurrent Frequency (IMF) Sessions</h3></div>
    </div>
    <div style="margin-top:40px;display:flex;justify-content:center">{book_buttons()}</div>
  </div>
</section>
'''
page("/", "Home", "Personalized holistic wellness consultations with Gosia Moore, in person or remote.", home, "/")

# ---------------- COUNSELING ----------------
quotes = [
 ("Christian showed compassion and care. He listened to us and guided us with wisdom during dark times. I highly recommend his services.", "Marsha W. &ndash; Marriage Counseling"),
 ("Christian is not just a counselor; he is a beacon of hope for families navigating the complexity of coming together. His experience was essential in our journey.", "Aradio Z. &ndash; Cross-Cultural Family Counseling"),
 ("Christian has been one of the most influential people in my life as a husband, father, and ministry leader.", "Billy T. &ndash; Ministry Leader"),
 ("Christian has been a great counselor for us in times of difficulty, crisis, and seeking direction. I 100% recommend his support.", "Daphne S. &ndash; Individual Counseling"),
 ("We've worked with Christian, and he brought hope and encouragement into our marriage. He listens with compassion and without judgment.", "Malia M. &ndash; Family Counseling"),
]
qhtml = "\n".join(f'<blockquote><p>&ldquo;{q}&rdquo;</p><cite>&mdash; {c}</cite></blockquote>' for q, c in quotes)
mail = f"mailto:{CONTACT}?subject=Free%2015-minute%20consultation"
counsel = f'''
<section>
  <div class="wrap split">
    <img src="/assets/img/christian.webp" alt="Pastor Christian Moore" loading="lazy">
    <div>
      <p class="eyebrow">Counseling</p>
      <h1 style="font-family:var(--serif);font-weight:500;font-size:clamp(2.2rem,4.4vw,3.2rem);line-height:1.1;margin:0 0 20px">Individual &amp; Couples Counseling</h1>
      <h3>Pastor Christian Moore specializes in working with:</h3>
      <ul class="ticks">
        <li>Faith based counseling</li>
        <li>Couples &amp; families in conflict or distance</li>
        <li>Leaders &amp; professionals facing stress, burnout, or transitions</li>
        <li>Individuals seeking emotional healing or addiction recovery</li>
        <li>Christians desiring biblical counseling &amp; direction</li>
      </ul>
      <h3>Christian is qualified:</h3>
      <ul class="ticks">
        <li>Bachelor&rsquo;s Degree (BA)</li>
        <li>Ordained Pastor</li>
        <li>Over 25 years of professional experience</li>
      </ul>
    </div>
  </div>
</section>

<section class="alt">
  <div class="wrap" style="max-width:820px">
    <h2>When life feels overwhelming, you don&rsquo;t have to face it alone.</h2>
    <p>Life&rsquo;s pressures&mdash;whether in relationships, parenting, career direction, personal growth, or emotional and spiritual struggles&mdash;can weigh heavily on the heart and mind. When these areas are neglected or misaligned, everything can feel more complicated.</p>
    <p>You don&rsquo;t have to have everything under control. Having a trusted guide&mdash;a counselor, coach, or mentor&mdash;can make the journey lighter and clearer. God did not design us to carry our burdens alone, but to grow within safe and supportive relationships where wisdom, accountability, and grace help us thrive&mdash;not just survive&mdash;in every season of life.</p>
  </div>
</section>

<section>
  <div class="wrap">
    <p class="eyebrow">Pastor Christian Moore offers</p>
    <h2>Counseling sessions</h2>
    <div class="offers">
      <div class="offer"><h3>Couples Counseling</h3><p class="price">$140.00</p>
        <p>A strong marriage lightens life&rsquo;s burdens, while a troubled one can make even simple things feel overwhelming. Marriage isn&rsquo;t the key to happiness in itself, but when it&rsquo;s healthy, it brings stability and ease to everyday life.</p>
        <a class="btn" href="https://christianmoore.as.me/?appointmentType=82262315">Book</a></div>
      <div class="offer"><h3>Couples Counseling 8 Session Package</h3><p class="price">$1000.00</p>
        <p>Save $120 by booking an 8 session couples counseling package.</p>
        <a class="btn" href="https://christianmoore.as.me/?appointmentType=81467184">Book</a></div>
    </div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <p class="eyebrow">Kind words</p>
    <h2>What people say</h2>
    <div class="quotes">{qhtml}</div>
  </div>
</section>

<section>
  <div class="wrap" style="max-width:760px;text-align:center">
    <h2>Get in touch</h2>
    <p class="lede" style="margin:0 auto 26px">If you&rsquo;re interested in a free 15 minute consultation, send a few details about how you are looking for help and your goals. We&rsquo;ll review your message and get back to you within 24 hours.</p>
    <a class="btn" href="{mail}">Email Christian</a>
  </div>
</section>
'''
page("/counseling/", "Counseling", "Individual, couples and family counseling with Pastor Christian Moore.", counsel, "/counseling/")

# ---------------- RESOURCES ----------------
qa = [
 ("What is Biofeedback?", "Biofeedback is a way of using sensitive technology to &ldquo;listen in&rdquo; on the signals your body is already sending and turn them into information you can see and understand. Your heart, brain, muscles, and nervous system are all constantly generating tiny electrical and physiological changes. Biofeedback devices pick up some of these changes and display them as graphs, numbers, or patterns on a screen. The science behind this is rooted in basic physiology and nervous system research: we know that when a person is under stress, tired, or in a healing phase, their heart rhythm, breathing, muscle tension, skin response, and other body signals shift in recognizable ways. By measuring those shifts and showing them back to you in real time, biofeedback creates a loop: your body sends signals, the device displays them, and then you and the practitioner can respond with breathing, relaxation, and gentle frequency&#8209;based support to encourage a more balanced state. Over time, this process helps your nervous system &ldquo;practice&rdquo; healthier patterns and gives a clearer picture of how your body handles both stress and recovery."),
 ("What is Being Measured?", "During a biofeedback session, the system can measure several different kinds of data, depending on the specific device being used. Common measurements include heart rhythm and heart rate variability (how your heartbeat naturally speeds up and slows down), breathing patterns, muscle tension in key areas like your neck and shoulders, and changes in your skin&rsquo;s temperature or moisture that are linked to stress. Some systems also map stress patterns across major body systems such as digestion, circulation, immune function, and hormonal balance, or look at how your body responds to very gentle electrical or frequency&#8209;based signals. The goal is not to diagnose disease but to highlight where stress and imbalance are showing up so you can pay attention there. Think of it as a detailed &ldquo;stress map&rdquo; or a dashboard: instead of one simple light turning on, you see which systems are under the most load, how flexible your nervous system is, and how your body responds when we introduce calming or supportive inputs. This allows the practitioner to tailor recommendations and follow&#8209;up care to your unique patterns rather than using a one&#8209;size&#8209;fits&#8209;all approach."),
 ("What Can I Expect at My Session?", "At your appointment, the experience itself is simple, quiet, and non&#8209;invasive. You will begin with a brief conversation about your health history, what has been going on lately in your body and emotions, and what you hope to gain from the session. The practitioner will explain which device or devices are being used and where sensors will be placed so you know exactly what to expect. Then you will be helped into a comfortable position, usually sitting or reclining, and small sensors may be placed on your skin, your hands or feet may rest on plates, or you may wear a lightweight headset or ear clips. While the system is running, your main job is to relax and be still; you may hear soft sounds or notice yourself becoming more calm or aware of your breathing, but you should not feel pain. Behind the scenes, the device is collecting data and, in many cases, sending back gentle corrective or balancing signals. When the measurement phase is finished, the practitioner will walk you through the key findings in plain language, show you what your graphs or scores mean, and talk through next steps, which might include additional sessions, simple lifestyle adjustments, or home practices to support your nervous system. You will have time to ask questions so you can leave with a clear sense of what was measured, what it suggests about your current stress patterns, and how this information can serve your overall wellness."),
]
qa_html = "\n".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in qa)
res = f'''
<section class="hero" style="min-height:42vh;background-image:url('/assets/img/journey.webp')">
  <div class="wrap"><p class="eyebrow" style="color:#f0d9b5">How does this work?</p><h1>Begin your Journey</h1></div>
</section>

<section>
  <div class="wrap" style="max-width:840px">
    <h2>How Does Biofeedback Work &amp; How is it Different?</h2>
    <p>Biofeedback works by gently &ldquo;listening in&rdquo; on your body&rsquo;s own signals&mdash;things like heart rhythm, breathing pattern, muscle tension, skin response, and subtle frequency patterns&mdash;and turning them into simple graphs and numbers we can see on a screen. Instead of guessing how stressed or balanced you are, sensors and software measure how your nervous system and major body systems are actually behaving in the moment, and how they change as you relax or receive supportive frequencies.</p>
    <p>This makes biofeedback different from a typical medical test or a talk&#8209;only wellness visit: we are not diagnosing disease or just going by symptoms, we are mapping how your body is functioning and adapting in real time. That live, visual &ldquo;mirror&rdquo; of your inner state lets us target support more personally and helps you learn what balance feels like in your own body, rather than following a one&#8209;size&#8209;fits&#8209;all plan.</p>
  </div>
</section>

<section class="alt" id="video">
  <div class="wrap" style="max-width:840px">
    <p class="eyebrow">Video</p>
    <h2>How It Works: The Science of Frequency Scanning for Your Appointment</h2>
    <video controls preload="metadata" poster="/assets/img/video-poster.webp">
      <source src="/assets/video/how-it-works.mp4" type="video/mp4">
    </video>
  </div>
</section>

<section>
  <div class="wrap" style="max-width:840px">
    <h2>Your questions</h2>
    {qa_html}
    <div style="margin-top:34px">{book_buttons()}</div>
  </div>
</section>
'''
page("/resources/", "How Does This Work?", "How biofeedback and frequency scanning work, and what to expect at your session.", res, "/resources/")

# ---------------- CLIENT RESOURCES (was password-protected) ----------------
cr = f'''
<section>
  <div class="wrap" style="max-width:720px;text-align:center">
    <p class="eyebrow">Client resources</p>
    <h2>Your documents come by email</h2>
    <p class="lede" style="margin:0 auto 26px">Product documentation and your personal wellness materials are now sent directly to you by email. If you need something again, just ask.</p>
    <a class="btn" href="mailto:{CONTACT}?subject=Client%20resources">Email us</a>
  </div>
</section>
'''
page("/product-documentation/", "Client Resources", "Client resources for Calabria - The Wellness Center clients.", cr, "")

# old Squarespace URLs
redirect("/client-resources/", "/resources/")
redirect("/resources/v/how-it-works-the-science-of-frequency-scanning-for-your-appointment/", "/resources/#video")
redirect("/home/", "/")
redirect("/cart/", "/")

# 404
(ROOT / "404.html").write_text((ROOT / "product-documentation/index.html").read_text().replace(
    "Your documents come by email", "Page not found").replace(
    "Product documentation and your personal wellness materials are now sent directly to you by email. If you need something again, just ask.",
    "That page has moved. Start from the home page, or book your appointment below.").replace(
    'href="mailto:christian@thewellness.center?subject=Client%20resources">Email us', 'href="/">Go to the home page'), encoding="utf-8")

(ROOT / "CNAME").write_text("thewellness.center\n")
(ROOT / ".nojekyll").write_text("")
(ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://thewellness.center/sitemap.xml\n")
urls = ["/", "/counseling/", "/resources/"]
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>https://thewellness.center{u}</loc></url>\n" for u in urls) + "</urlset>\n")
print("built", sum(1 for _ in ROOT.rglob("*.html")), "pages")
