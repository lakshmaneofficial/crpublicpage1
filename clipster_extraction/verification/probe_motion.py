"""Dynamic motion/video probe — run against live original or local preview."""
import sys, time, json

URL = sys.argv[1]
TAG = sys.argv[2]
VIEW = (int(sys.argv[3]) if len(sys.argv)>3 else 1440, int(sys.argv[4]) if len(sys.argv)>4 else 900)

from playwright.sync_api import sync_playwright

INIT = """() => {
  const out = {};
  // --- motion technology detection ---
  out.tech = {
    gsap: typeof window.gsap !== 'undefined',
    lottie: typeof window.lottie !== 'undefined' || !!document.querySelector('lottie-player,[data-lottie]'),
    canvasCount: document.querySelectorAll('canvas').length,
    webgl: (()=>{try{const c=document.createElement('canvas');return !!(c.getContext('webgl')||c.getContext('webgl2'))}catch(e){return false}})(),
    framer: typeof window.Motion !== 'undefined' || !!document.querySelector('[data-framer-name]'),
    jquery: typeof window.jQuery !== 'undefined',
    youtube: !!document.querySelector('iframe[src*="youtube"],iframe[src*="vimeo"]'),
    svgAnimate: document.querySelectorAll('animate,animateTransform,animateMotion').length,
    mediaQueriesMotion: matchMedia('(prefers-reduced-motion: reduce)').matches
  };
  try { out.cssAnimations = document.getAnimations().length; } catch(e) { out.cssAnimations = -1; }
  // --- video matrix ---
  out.videos = [...document.querySelectorAll('video')].map((v,i)=>{
    const r=v.getBoundingClientRect();
    const sec = v.closest('section');
    return {
      i, src:(v.currentSrc||v.getAttribute('src')||'').split('/').pop().slice(0,40),
      sec: sec ? (sec.id || sec.getAttribute('aria-label') || sec.className.split(' ')[0]) : (v.closest('header')?'header':v.closest('footer')?'footer':'other'),
      w:Math.round(r.width), h:Math.round(r.height),
      autoplay:v.hasAttribute('autoplay'), muted:v.muted, loop:v.loop, controls:v.controls,
      preload:v.preload, poster:(v.poster||'').split('/').pop().slice(0,40),
      paused:v.paused, t:Math.round(v.currentTime*100)/100, rs:v.readyState, dur:Math.round((v.duration||0)*10)/10,
      inView: r.top < innerHeight && r.bottom > 0
    };
  });
  out.videoSummary = {
    total: out.videos.length,
    playing: out.videos.filter(v=>!v.paused).length,
    playingInView: out.videos.filter(v=>!v.paused && v.inView).length,
    withSrc: out.videos.filter(v=>v.src).length
  };
  // --- marquee / moving tracks: snapshot transforms ---
  out.tracks = [...document.querySelectorAll('[data-part="track"], marquee, [class*="marquee"], [class*="animate-marquee"]')].slice(0,12)
    .map((el,i)=>({i, cls:(el.className||'').toString().slice(0,50), tf:getComputedStyle(el).transform.slice(0,60)}));
  // brand logo rows: find in brands section
  const brands = document.querySelector("section[aria-label='Brands on Clipster']");
  out.brandTrack = brands ? [...brands.querySelectorAll('*')].filter(el=>getComputedStyle(el).transform!=='none' && el.getBoundingClientRect().width>500)
      .slice(0,4).map(el=>({cls:(el.className||'').toString().slice(0,50), tf:getComputedStyle(el).transform.slice(0,60)})) : [];
  // hero columns (desktop): absolute containers with translate3d
  out.heroCols = [...document.querySelectorAll('[data-part="track"]')].slice(0,8)
    .map(el=>({dir:el.className.includes('flex-col')?'col':'row', tf:getComputedStyle(el).transform.slice(0,70)}));
  // --- sticky / pinned ---
  out.sticky = [...document.querySelectorAll('*')].filter(el=>{
    const p=getComputedStyle(el).position; return p==='sticky'||p==='fixed';
  }).slice(0,20).map(el=>({tag:el.tagName, pos:getComputedStyle(el).position, cls:(el.className||'').toString().slice(0,60)}));
  // --- reveal state ---
  out.reveals = [...document.querySelectorAll('[data-reveal]')].map(el=>({
    k:el.getAttribute('data-reveal'), op:getComputedStyle(el).opacity, tf:getComputedStyle(el).transform.slice(0,40),
    top:Math.round(el.getBoundingClientRect().top)
  }));
  // --- counters ---
  out.counters = [...document.querySelectorAll('[data-num]')].slice(0,8).map(el=>({num:el.getAttribute('data-num'), txt:el.textContent.trim().slice(0,20)}));
  return out;
}"""

def run(pg, url, tag):
    pg.goto(url, wait_until="load", timeout=90000)
    time.sleep(3)
    a = pg.evaluate(INIT)
    # sample tracks again after 1.6s (marquee motion)
    time.sleep(1.6)
    b = pg.evaluate("""() => ({
      tracks: [...document.querySelectorAll('[data-part="track"]')].slice(0,8).map(el=>getComputedStyle(el).transform),
      brand: (()=>{const s=document.querySelector("section[aria-label='Brands on Clipster']");
        return s ? [...s.querySelectorAll('*')].filter(el=>getComputedStyle(el).transform!=='none'&&el.getBoundingClientRect().width>500).slice(0,4).map(el=>getComputedStyle(el).transform):[]})(),
      playing: [...document.querySelectorAll('video')].filter(v=>!v.paused).length,
      t: [...document.querySelectorAll('video')].filter(v=>!v.paused).map(v=>Math.round(v.currentTime*100)/100).slice(0,6)
    })""")
    # scroll to middle, sample reveals + playing
    pg.evaluate("window.scrollTo(0, document.body.scrollHeight*0.45)")
    time.sleep(2)
    c = pg.evaluate("""() => ({
      playing: [...document.querySelectorAll('video')].filter(v=>!v.paused).length,
      inViewPlaying: [...document.querySelectorAll('video')].filter(v=>{const r=v.getBoundingClientRect();return !v.paused&&r.top<innerHeight&&r.bottom>0}).length,
      revealsVisible: [...document.querySelectorAll('[data-reveal]')].filter(el=>{const r=el.getBoundingClientRect();return r.top<innerHeight&&r.bottom>0}).map(el=>({k:el.getAttribute('data-reveal'),op:getComputedStyle(el).opacity}))
    })""")
    # scroll to bottom
    pg.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    time.sleep(2)
    d = pg.evaluate("""() => ({
      playing: [...document.querySelectorAll('video')].filter(v=>!v.paused).length,
      counters: [...document.querySelectorAll('[data-num]')].slice(0,4).map(el=>el.textContent.trim().slice(0,20))
    })""")
    pg.evaluate("window.scrollTo(0,0)")
    return {"tag":tag,"url":url,"t0":a,"t1_tracks_moved": b, "mid_scroll": c, "bottom": d}

with sync_playwright() as p:
    browser = p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required","--mute-audio"])
    ctx = browser.new_context(viewport={"width":VIEW[0],"height":VIEW[1]})
    pg = ctx.new_page()
    errors=[]; failed=[]
    pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
    pg.on("console", lambda m: errors.append("console:"+m.text[:200]) if m.type=="error" else None)
    pg.on("requestfailed", lambda r: failed.append(r.url[:120]))
    pg.on("response", lambda r: failed.append(f"{r.status} {r.url[:100]}") if r.status>=400 else None)
    result = run(pg, URL, TAG)
    result["page_errors"] = errors[:10]
    result["failed_requests"] = [f for f in failed if 'google' not in f and 'clarity' not in f and 'hubspot' not in f and 'bing' not in f and 'openai' not in f][:15]
    # track motion check: compare transforms
    t0 = {x['i']:x['tf'] for x in result['t0']['tracks']}
    t1 = result['t1_tracks_moved']['tracks']
    moved = sum(1 for i,v in enumerate(t1) if t0.get(i) and t0[i]!=v)
    result["motion_evidence"] = {
      "hero_tracks_moved_1.6s": f"{moved}/{len(t1)}",
      "brand_tracks_t0": result['t0']['brandTrack'],
      "brand_tracks_t1": result['t1_tracks_moved']['brand']
    }
    json.dump(result, open(f"verification/{TAG}_motion.json","w"), indent=1)
    print(json.dumps({
      "tag": TAG,
      "tech": result['t0']['tech'],
      "cssAnimations": result['t0']['cssAnimations'],
      "videoSummary_t0": result['t0']['videoSummary'],
      "playing_t1": result['t1_tracks_moved']['playing'],
      "videoTimes_t1": result['t1_tracks_moved']['t'],
      "mid_scroll": result['mid_scroll'],
      "bottom": result['bottom'],
      "motion_evidence": result['motion_evidence'],
      "page_errors": result['page_errors'],
      "failed": result['failed_requests']
    }, indent=1))
    ctx.close(); browser.close()
