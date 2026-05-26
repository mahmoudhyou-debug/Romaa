import http.server
import socketserver
import threading
import webbrowser
import time
import sys

# الكود الكامل لصفحة الويب التفاعلية بجميع مؤثراتها البصرية ونصوصها الأصلية
HTML_CONTENT = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>قصتنا</title>
<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700&family=Amiri:ital,wght@0,400;0,700;1,400&family=Cormorant+Garamond:ital,wght@0,300;1,300&display=swap" rel="stylesheet">
<style>
  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

  :root {
    --cream: #fdf6ee;
    --blush: #e8b4b8;
    --rose: #c0687a;
    --deep: #7a2a3a;
    --gold: #c9a96e;
    --text: #3a2028;
    --muted: #9a7a80;
    --white: #fffaf7;
  }

  html, body {
    width: 100%; height: 100%;
    font-family: 'Tajawal', sans-serif;
    background: var(--cream);
    color: var(--text);
    overflow: hidden;
  }

  /* ── PETAL RAIN ── */
  #petals {
    position: fixed; inset: 0; pointer-events: none; z-index: 0; overflow: hidden;
  }
  .petal {
    position: absolute; top: -40px;
    font-size: 1.1rem; opacity: 0;
    animation: fall linear infinite;
    user-select: none;
  }
  @keyframes fall {
    0%   { transform: translateY(0) rotate(0deg) scale(0.8); opacity: 0; }
    10%  { opacity: 0.55; }
    90%  { opacity: 0.25; }
    100% { transform: translateY(110vh) rotate(720deg) scale(1.1); opacity: 0; }
  }

  /* ── ROSE EXPLOSION OVERLAY ── */
  #rose-overlay {
    position: fixed; inset: 0; z-index: 200;
    pointer-events: none;
    opacity: 0; transition: opacity 0.6s ease;
    background: radial-gradient(ellipse at center, #2d0a10 0%, #0d0205 100%);
    display: flex; align-items: center; justify-content: center;
    overflow: hidden;
  }
  #rose-overlay.active { opacity: 1; pointer-events: all; }
  #rose-overlay.fade-out { opacity: 0; pointer-events: none; }

  .rose-particle {
    position: absolute;
    font-size: 1.8rem;
    opacity: 0;
    animation: roseExplode linear forwards;
    user-select: none;
  }
  @keyframes roseExplode {
    0%   { opacity: 0; transform: translate(-50%,-50%) scale(0.2) rotate(0deg); }
    15%  { opacity: 1; }
    80%  { opacity: 0.85; }
    100% { opacity: 0.7; transform: translate(-50%,-50%) scale(1) rotate(var(--rot)); }
  }

  .rose-center-text {
    position: relative; z-index: 10;
    text-align: center;
    opacity: 0; transform: scale(0.6);
    transition: opacity 0.8s ease 0.9s, transform 0.8s cubic-bezier(.16,1,.3,1) 0.9s;
  }
  .rose-center-text.show { opacity: 1; transform: scale(1); }
  .rose-center-text h2 {
    font-family: 'Amiri', serif;
    font-size: clamp(2rem, 6vw, 3.5rem);
    color: #f9d0d5;
    text-shadow: 0 0 40px rgba(255,100,120,0.6);
    margin-bottom: 1rem;
  }
  .rose-continue-btn {
    padding: 0.85rem 2.5rem;
    background: transparent;
    border: 1px solid rgba(249,208,213,0.5);
    color: #f9d0d5;
    font-family: 'Tajawal', sans-serif;
    font-size: 0.9rem; font-weight: 300;
    letter-spacing: 0.12em;
    cursor: pointer;
    transition: background 0.3s, border-color 0.3s;
    border-radius: 1px;
  }
  .rose-continue-btn:hover {
    background: rgba(249,208,213,0.12);
    border-color: rgba(249,208,213,0.8);
  }

  /* ── SCREENS ── */
  .screen {
    position: fixed; inset: 0;
    display: flex; align-items: center; justify-content: center;
    opacity: 0; pointer-events: none;
    transition: opacity 0.85s ease;
    z-index: 10;
  }
  .screen.active { opacity: 1; pointer-events: all; }

  /* ── LOGIN ── */
  #login-screen {
    background: radial-gradient(ellipse at 60% 40%, #f5dde0 0%, #fdf6ee 60%, #f0e4d7 100%);
    flex-direction: column;
  }
  .login-card {
    text-align: center;
    padding: 3.5rem 4rem;
    background: rgba(255,250,247,0.72);
    backdrop-filter: blur(18px);
    border: 1px solid rgba(201,169,110,0.3);
    border-radius: 2px;
    box-shadow: 0 30px 80px rgba(122,42,58,0.12), 0 2px 0 rgba(201,169,110,0.4) inset;
    max-width: 420px; width: 90%;
    opacity: 0; transform: translateY(40px);
    animation: cardRise 1.2s cubic-bezier(.16,1,.3,1) 0.3s forwards;
  }
  @keyframes cardRise {
    to { opacity: 1; transform: translateY(0); }
  }
  .login-ornament { font-size: 2.4rem; margin-bottom: 1.2rem; animation: pulse 3s ease-in-out infinite; }
  @keyframes pulse { 0%,100%{transform:scale(1);} 50%{transform:scale(1.08);} }
  .login-title {
    font-family: 'Amiri', serif;
    font-size: 2rem; color: var(--deep);
    letter-spacing: 0.02em; margin-bottom: 0.4rem;
  }
  .login-subtitle {
    font-family: 'Amiri', serif; font-style: italic;
    font-size: 1rem; color: var(--muted); margin-bottom: 2.4rem;
  }
  .input-wrap { position: relative; margin-bottom: 1.4rem; }
  .input-wrap input {
    width: 100%; padding: 0.85rem 1.2rem;
    border: 1px solid rgba(192,104,122,0.3); border-radius: 1px;
    background: rgba(255,250,247,0.8);
    font-family: 'Tajawal', sans-serif; font-size: 1.05rem; color: var(--text);
    outline: none; text-align: center; letter-spacing: 0.04em;
    transition: border-color 0.3s, box-shadow 0.3s;
    direction: ltr;
  }
  .input-wrap input:focus {
    border-color: var(--rose);
    box-shadow: 0 0 0 3px rgba(192,104,122,0.12);
  }
  .input-wrap input::placeholder { color: var(--muted); font-style: italic; }
  .login-btn {
    width: 100%; padding: 0.9rem;
    background: linear-gradient(135deg, var(--rose), var(--deep));
    color: var(--white); border: none; border-radius: 1px;
    font-family: 'Tajawal', sans-serif;
    font-size: 0.85rem; font-weight: 400;
    letter-spacing: 0.1em; cursor: pointer;
    transition: transform 0.2s, box-shadow 0.3s;
    position: relative; overflow: hidden;
  }
  .login-btn::after {
    content:''; position:absolute; inset:0;
    background: linear-gradient(135deg,rgba(255,255,255,0.15),transparent);
    opacity:0; transition:opacity 0.2s;
  }
  .login-btn:hover { transform:translateY(-1px); box-shadow:0 8px 25px rgba(122,42,58,0.3); }
  .login-btn:hover::after { opacity:1; }
  .login-error {
    margin-top:1rem; font-size:0.88rem;
    color:var(--rose); font-family:'Amiri',serif; font-style:italic;
    min-height:1.2em; opacity:0; transition:opacity 0.4s;
  }
  .login-error.show { opacity:1; }
  .login-divider {
    display:flex; align-items:center; gap:1rem; margin-top:1.6rem;
  }
  .login-divider span { flex:1; height:1px; background:rgba(201,169,110,0.4); }
  .login-divider em { color:var(--gold); font-size:1rem; font-style:normal; }

  /* ── MAIN MENU ── */
  #main-screen {
    flex-direction: column;
    background: radial-gradient(ellipse at 30% 70%, #f9e8eb 0%, #fdf6ee 55%, #f5ede3 100%);
    overflow-y: auto; align-items: stretch; justify-content: flex-start;
  }
  #main-screen.active { overflow-y: auto; }

  .main-header {
    text-align: center; padding: 3.5rem 1rem 2rem;
    opacity: 0; transform: translateY(-20px);
    transition: opacity 0.8s ease 0.2s, transform 0.8s ease 0.2s;
  }
  #main-screen.active .main-header { opacity:1; transform:translateY(0); }
  .main-header-line {
    display:flex; align-items:center; justify-content:center; gap:1.2rem; margin-bottom:0.6rem;
  }
  .header-ornament { color:var(--gold); font-size:1rem; }
  .main-title {
    font-family:'Amiri',serif; font-size:clamp(2rem,5vw,3.2rem);
    color:var(--deep); letter-spacing:0.02em;
  }
  .main-subtitle {
    font-family:'Amiri',serif; font-style:italic;
    font-size:1.15rem; color:var(--muted); margin-top:0.3rem;
  }
  .header-rule {
    width:80px; height:1px;
    background:linear-gradient(90deg,transparent,var(--gold),transparent);
    margin:1rem auto 0;
  }

  /* ── CARDS GRID ── */
  .cards-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px,1fr));
    gap: 1.8rem;
    padding: 1rem 3rem 4rem;
    max-width: 1100px; margin: 0 auto; width: 100%;
  }
  .date-card {
    background: rgba(255,250,247,0.78);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(201,169,110,0.25);
    border-radius: 2px; overflow: hidden;
    cursor: pointer; position: relative;
    transition: transform 0.4s cubic-bezier(.16,1,.3,1), box-shadow 0.4s;
    opacity: 0; transform: translateY(30px);
  }
  .date-card.revealed { opacity:1; transform:translateY(0); }
  .date-card:hover { transform:translateY(-6px) scale(1.01); box-shadow:0 20px 50px rgba(122,42,58,0.18); }

  /* ── SPECIAL 6th CARD ── */
  .date-card.special-card {
    border-color: rgba(201,169,110,0.55);
    background: linear-gradient(135deg, rgba(255,240,242,0.9), rgba(255,250,247,0.9));
    box-shadow: 0 4px 20px rgba(192,104,122,0.15);
  }
  .date-card.special-card::before {
    content: '';
    position: absolute; inset: 0;
    background: linear-gradient(135deg, rgba(192,104,122,0.05), rgba(201,169,110,0.08));
    z-index: 0;
    animation: shimmer 3s ease-in-out infinite;
  }
  @keyframes shimmer {
    0%,100% { opacity:0.5; } 50% { opacity:1; }
  }
  .special-card .card-body { position: relative; z-index:1; }
  .wave-label {
    display: inline-flex; align-items: center; gap: 0.5rem;
    background: linear-gradient(135deg, var(--rose), var(--deep));
    color: white; font-size: 0.72rem; font-weight: 500;
    letter-spacing: 0.12em; padding: 4px 12px; border-radius: 20px;
    margin-bottom: 0.6rem;
    animation: wavePulse 2s ease-in-out infinite;
  }
  @keyframes wavePulse {
    0%,100% { box-shadow: 0 0 0 0 rgba(192,104,122,0.4); }
    50% { box-shadow: 0 0 0 8px rgba(192,104,122,0); }
  }
  .wave-emoji { animation: waveAnim 1.5s ease-in-out infinite; display:inline-block; }
  @keyframes waveAnim {
    0%,100% { transform: rotate(0deg); }
    25% { transform: rotate(20deg); }
    75% { transform: rotate(-10deg); }
  }

  .card-img-wrap {
    width:100%; height:200px; position:relative; overflow:hidden;
    display:flex; align-items:center; justify-content:center;
  }
  .card-img-wrap img.card-cover {
    width:100%; height:100%; object-fit:cover; display:block;
    position:absolute; inset:0; z-index:0;
    transition: transform 0.5s ease;
  }
  .date-card:hover .card-img-wrap img.card-cover { transform: scale(1.06); }
  .card-img-wrap .card-img-overlay {
    position: absolute; inset: 0;
    background: linear-gradient(to bottom, transparent 40%, rgba(58,32,40,0.35) 100%);
    z-index: 1;
  }
  .card-img-placeholder { font-size:3.5rem; opacity:0.5; z-index:1; transition:transform 0.4s; }
  .date-card:hover .card-img-placeholder { transform:scale(1.12); }
  .card-number {
    position:absolute; top:12px; right:14px;
    font-family:'Tajawal',sans-serif; font-size:0.7rem; font-weight:500;
    color:rgba(255,255,255,0.95); letter-spacing:0.15em; text-transform:uppercase;
    background:rgba(122,42,58,0.55); padding:3px 9px; border-radius:1px;
    backdrop-filter:blur(4px); z-index:2;
  }
  .card-body { padding:1.4rem 1.6rem 1.6rem; }
  .card-date {
    font-family:'Tajawal',sans-serif; font-size:0.78rem;
    color:var(--gold); letter-spacing:0.1em; margin-bottom:0.5rem;
  }
  .card-title {
    font-family:'Amiri',serif; font-size:1.25rem;
    color:var(--deep); margin-bottom:0.5rem; line-height:1.4;
  }
  .card-preview { font-size:0.85rem; color:var(--muted); line-height:1.6; font-weight:300; }
  .card-arrow {
    display:inline-flex; align-items:center; gap:0.4rem;
    margin-top:0.9rem; font-size:0.75rem; color:var(--rose);
    letter-spacing:0.08em; font-weight:400;
    transition: gap 0.3s;
  }
  .date-card:hover .card-arrow { gap:0.7rem; }

  /* ── DETAIL VIEW ── */
  #detail-screen {
    flex-direction:column;
    background:#fdf6ee;
    overflow-y:auto; align-items:stretch; justify-content:flex-start;
  }
  #detail-screen.active { overflow-y:auto; }

  .detail-back {
    position:sticky; top:0;
    display:flex; align-items:center; gap:0.6rem;
    padding:1.2rem 2.5rem;
    background:rgba(253,246,238,0.92);
    backdrop-filter:blur(10px);
    border-bottom:1px solid rgba(201,169,110,0.2);
    cursor:pointer; z-index:50;
    font-size:0.8rem; color:var(--muted); letter-spacing:0.12em;
    font-family:'Tajawal',sans-serif; font-weight:300;
    transition:color 0.2s;
  }
  .detail-back:hover { color:var(--rose); }
  .detail-back span { font-size:1.1rem; transition:transform 0.2s; }
  .detail-back:hover span { transform:translateX(3px); }

  .detail-hero {
    width:100%; height:clamp(260px,45vw,500px);
    position:relative; overflow:hidden;
    display:flex; align-items:center; justify-content:center;
  }
  .detail-hero .hero-img {
    width:100%; height:100%; object-fit:cover;
    position:absolute; inset:0; z-index:0;
  }
  .detail-hero-overlay {
    position:absolute; inset:0;
    background:linear-gradient(to bottom, transparent 50%, rgba(253,246,238,1) 100%);
    z-index:1;
  }
  .detail-hero-badge {
    position:absolute; bottom:2rem; left:3rem;
    font-family:'Amiri',serif; font-style:italic; font-size:0.95rem;
    color:var(--white); letter-spacing:0.06em;
    background:rgba(122,42,58,0.5); padding:0.4rem 1rem; border-radius:1px;
    backdrop-filter:blur(6px); z-index:2;
  }

  .detail-content {
    max-width:740px; margin:0 auto;
    padding:2.5rem 2.5rem 5rem;
    opacity:0; transform:translateY(20px);
    transition:opacity 0.7s ease 0.15s, transform 0.7s ease 0.15s;
  }
  #detail-screen.active .detail-content { opacity:1; transform:translateY(0); }
  .detail-eyebrow {
    font-family:'Tajawal',sans-serif; font-size:0.8rem; color:var(--gold);
    letter-spacing:0.15em; margin-bottom:0.6rem;
  }
  .detail-title {
    font-family:'Amiri',serif; font-size:clamp(1.8rem,4vw,2.8rem);
    color:var(--deep); line-height:1.3; margin-bottom:1.6rem;
  }
  .detail-divider {
    display:flex; align-items:center; gap:1rem; margin-bottom:2rem;
  }
  .detail-divider span { height:1px; flex:1; background:rgba(201,169,110,0.35); }
  .detail-divider em { color:var(--gold); font-size:1rem; }
  .detail-body {
    font-family:'Tajawal',sans-serif; font-size:1.1rem; line-height:2;
    color:var(--text); font-weight:400; white-space:pre-line;
  }
  .detail-images {
    display:grid;
    grid-template-columns:repeat(auto-fit, minmax(220px,1fr));
    gap:1rem; margin:2.5rem 0;
  }
  .detail-img-slot {
    width:100%; aspect-ratio:4/3;
    background:linear-gradient(135deg,rgba(232,180,184,0.4),rgba(192,104,122,0.25));
    border-radius:2px; overflow:hidden; position:relative;
    border:1px solid rgba(201,169,110,0.2);
    display:flex; align-items:center; justify-content:center;
  }
  .detail-img-slot img {
    width:100%; height:100%; object-fit:cover;
    position:absolute; inset:0; display:block;
    transition: transform 0.5s ease;
  }
  .detail-img-slot:hover img { transform: scale(1.04); }
  .detail-img-slot .img-placeholder { font-size:2.5rem; opacity:0.6; }

  /* lightbox */
  #lightbox {
    position:fixed; inset:0; background:rgba(10,3,6,0.92);
    z-index:300; display:flex; align-items:center; justify-content:center;
    opacity:0; pointer-events:none; transition:opacity 0.35s;
  }
  #lightbox.open { opacity:1; pointer-events:all; }
  #lightbox img { max-width:92vw; max-height:88vh; object-fit:contain; border-radius:2px; }
  #lightbox-close {
    position:absolute; top:1.5rem; left:1.5rem;
    color:rgba(255,255,255,0.7); font-size:2rem; cursor:pointer;
    line-height:1; transition:color 0.2s;
  }
  #lightbox-close:hover { color:#fff; }

  /* scrollbar */
  ::-webkit-scrollbar { width:5px; }
  ::-webkit-scrollbar-track { background:var(--cream); }
  ::-webkit-scrollbar-thumb { background:var(--blush); border-radius:4px; }

  /* shake */
  .shake { animation:shakeInput 0.45s ease; }
  @keyframes shakeInput {
    0%,100%{transform:translateX(0);}
    20%{transform:translateX(-7px);}
    40%{transform:translateX(7px);}
    60%{transform:translateX(-5px);}
    80%{transform:translateX(4px);}
  }

  @media(max-width:600px){
    .cards-grid{padding:1rem 1.2rem 3rem;gap:1.2rem;}
    .detail-content{padding:1.8rem 1.4rem 4rem;}
    .detail-back{padding:1rem 1.4rem;}
    .detail-hero-badge{left:1.4rem;}
    .login-card{padding:2.5rem 2rem;}
  }
</style>
</head>
<body>

<div id="petals"></div>

<div id="rose-overlay">
  <div class="rose-center-text" id="rose-center">
    <h2>💌 اضغط لتفتح الهدية</h2>
    <button class="rose-continue-btn" onclick="proceedToSixth()">افتح ♡</button>
  </div>
</div>

<div id="lightbox" onclick="closeLightbox()">
  <span id="lightbox-close" onclick="closeLightbox()">✕</span>
  <img id="lightbox-img" src="" alt="">
</div>

<div id="login-screen" class="screen active">
  <div class="login-card">
    <div class="login-ornament">🌹</div>
    <h1 class="login-title">قصتنا</h1>
    <p class="login-subtitle">ركن صغير ليّ وليكِ</p>
    <div class="input-wrap">
      <input type="password" id="pwd-input" placeholder="اهمس بكلمة السر…" autocomplete="off" spellcheck="false" />
    </div>
    <button class="login-btn" onclick="tryLogin()">ادخل ♡</button>
    <p class="login-error" id="login-error">دي مش الكلمة الصح يا حبيبتي ♡</p>
    <div class="login-divider"><span></span><em>✦</em><span></span></div>
  </div>
</div>

<div id="main-screen" class="screen">
  <div class="main-header">
    <div class="main-header-line">
      <span class="header-ornament">✦</span>
      <h1 class="main-title">مواعيدنا</h1>
      <span class="header-ornament">✦</span>
    </div>
    <p class="main-subtitle">كل لحظة محفوظة للأبد</p>
    <div class="header-rule"></div>
  </div>
  <div class="cards-grid" id="cards-grid"></div>
</div>

<div id="detail-screen" class="screen">
  <div class="detail-back" onclick="goBack()">
    <span>→</span> رجوع لمواعيدنا
  </div>
  <div class="detail-hero" id="detail-hero">
    <div class="detail-hero-overlay"></div>
    <div class="detail-hero-badge" id="detail-badge"></div>
  </div>
  <div class="detail-content">
    <p class="detail-eyebrow" id="detail-eyebrow"></p>
    <h2 class="detail-title" id="detail-title"></h2>
    <div class="detail-divider"><span></span><em>♡</em><span></span></div>
    <div class="detail-images" id="detail-images"></div>
    <div class="detail-body" id="detail-body"></div>
  </div>
</div>

<script>
function hires(url) {
  return url.replace(/=w\d+-h\d+-p-k$/, '=w1200');
}

const IMG = {
  d1a: hires("https://lh3.googleusercontent.com/pw/AP1GczMn1jFUcxaK578tJtoi6tfgVwuV3sHuimxv3vaRkM_bnxwbyD6Xx1oVwWm-TB1aRtnZRodnoJZGtRT7GnRHPopVAgLW_LyhyGFtsseLi8ymF10Vyalb=w600-h315-p-k"),
  d1b: hires("https://lh3.googleusercontent.com/pw/AP1GczN-XjwK1IOyAOY8Av7WHCwrDTsBNzMaH7DgPzg5mAncE7xpxsHzjB9asGE_7iyJ3XdtJ0sZ2vEGZHvi2nSGZNDVC9d2YjDrnwWLiI79q3xw8K8Ay6CJ=w600-h315-p-k"),
  d2a: hires("https://lh3.googleusercontent.com/pw/AP1GczObR-FF31JXNWw7cwkxOr8O6l-Z56wiqXHXuPcx0SytVOvgb9Guee8vCAYDZEZw91RVe9Pnx7QqSM6Cfa49jlxF5fUvUI_rkfkxEGIRCtGYJ6jVpR5X=w600-h315-p-k"),
  d2b: hires("https://lh3.googleusercontent.com/pw/AP1GczPiSDaMuaguGAsdv7LBQWkRtShYtFe2kENxCvMlzBuhSpD-yHfebgqZ5kLiw_59MgvBZ7r9O2JOQq3-b3wof3XS62iceYY5TR71qmXoctPVcuEZDf-d=w600-h315-p-k"),
  d2c: hires("https://lh3.googleusercontent.com/pw/AP1GczNxROkcIVSS6H6C3RALCG3dy26imYA0svwF5aWgPzesnEt1yK-sgAfFjDmszdruthWD_EDeudgaKKTD6pGIZmkQpmOoNcvl2NwwXlrQBd5tI0iQh1no=w600-h315-p-k"),
  d3a: hires("https://lh3.googleusercontent.com/pw/AP1GczOjmu1YPid7iPf6R2RqgPpZNKwgV8hN56ok3B30QXrws_2AjQtTz9ZX-MdwS2EDNaFIqN1BXTY8dPpDUGeA72aWWT3G9UvmHfbGA9otPx3BkYphxL5h=w600-h315-p-k"),
  d3b: hires("https://lh3.googleusercontent.com/pw/AP1GczPZXwqbpqsAmKzJZlgAaXDcEWJdiF1HUtP4Tw7QGlmn-3oGcOSouftCCX-0_XmHG_o2fXSv4XWjOYV4EG4VimhLwKo5cjjddFeRJ0YCw9AHFCFikoqn=w600-h315-p-k"),
  d4a: hires("https://lh3.googleusercontent.com/pw/AP1GczNBxC700XPkHP5aw0-TUpUE5CNyjn_IHTU3c0zkOHIYqOpkYsq1hR57oHJKOZHINcAibJJFomOQMsC7vNg2tO0bpVt1v5B6etrzHYE_VbwnjGl5kW9h=w600-h315-p-k"),
  d4b: hires("https://lh3.googleusercontent.com/pw/AP1GczNiulEPK_4_yi8D8yWP_aq35OXHddY_JKJBwBsOOdEXUaZv3ytdhqdHOV5vSvnBOCclmgpT-JqsEos3l-r9VnjQIuvDFaSTVDl7S0rjI2q5htCh6J_m=w600-h315-p-k"),
  d4c: hires("https://lh3.googleusercontent.com/pw/AP1GczOjmu1YPid7iPf6R2RqgPpZNKwgV8hN56ok3B30QXrws_2AjQtTz9ZX-MdwS2EDNaFIqN1BXTY8dPpDUGeA72aWWT3G9UvmHfbGA9otPx3BkYphxL5h=w600-h315-p-k"),
  d5a: hires("https://lh3.googleusercontent.com/pw/AP1GczPlTyqeX1sk1MfrsTjJWdjxFbi1riTY5_rOJ_pnSKJodruy0qHxbUo278ogX6wyGWXkIpz9_umG-QdyDNfaZDMAQ2lCEDLUcHBdYI3wS_-XTwfCu7SH=w600-h315-p-k"),
  d5b: hires("https://lh3.googleusercontent.com/pw/AP1GczOSHj6FqHXwCezMhPQPgSUIuBI_xX1h279_mGlSQpMq3z6kXs9gmnl2epugiHw5S9geSyYGHtJM6GQYdjSOP2F9qZ9oH6zr9FwKNnos6i96l-gXujzT=w600-h315-p-k"),
  d5c: hires("https://lh3.googleusercontent.com/pw/AP1GczNMzs7lvPH2PwaNYyBaFXjInXyzbQNCssnMLu50sm1KGkP-MACsFL5_QWLnoRkAjWGmnypcgvtMKpZvhNpC1W4Eji_ktBvZ_g2MVL82SF8JpLAM6kwn=w600-h315-p-k"),
};

const dates = [
  {
    id:1,
    date:"المرة الأولى",
    title:"اول مرة اشوفها قدامي",
    preview:"أول لحظة شفتها فيها — البداية الحقيقية لكل حاجة.",
    heroImg: IMG.d1a,
    heroColor:"linear-gradient(135deg,#f9d5d8,#e8929a)",
    badge:"الفصل الأول",
    text:`قعدت معاها كتير عبال ما اعرف اخليها ننزل من اول ما انا مش بعرف اعمل كدة ل انت لو شايفني كدة ف لا انا مش كدة و مش هينفع نكمل و كلام كتير لحد ما نزلت معايا و كانت عسولة اوي و كنت مبسوط و انا شايفها اول مرة قدامي و هي كان باين عليها انها متلخبطة و مش عارفه تعمل ايه و اكيد برضو كانت خايفة بس كنت فاهم ليه كانت كدة و كان اليوم حلو اوي معاها.`,
    images:[IMG.d1a, IMG.d1b]
  },
  {
    id:2,
    date:"المرة التانية",
    title:"تاني مرة",
    preview:"بعد شهر — والوحشة كانت أكبر من اللي توقعته.",
    heroImg: IMG.d2a,
    heroColor:"linear-gradient(135deg,#f5e0c8,#d4956a)",
    badge:"الفصل التاني",
    text:`تاني مرة اشوفها و بعد شهر عن أول مرة وكانت وحشاني و حسيت اني محتاج وقت اكبر معاها كان اليوم حلو معاها و احنا مروحين وريتني المكان اللي قولتلها فيه بحبك و قولتهالها مرة كمان فيه مع اني كنت عايز اقولها قبلها ب تلت شهور قدامها مش في الكول بس نقول ايه الظلم وحش و كانت فاكرة اني عكس كدة 👎🏻`,
    images:[IMG.d2a, IMG.d2b, IMG.d2c]
  },
  {
    id:3,
    date:"عيد ميلادها",
    title:"عيد ميلادها",
    preview:"المرة التالتة — وواحدة من أحلى المرات.",
    heroImg: IMG.d3a,
    heroColor:"linear-gradient(135deg,#ccc5e8,#7a6dab)",
    badge:"الفصل التالت",
    text:`تالت مرة و من احلى المرات اللي شوفتها فيها لأني كنت بتلكك لاي مناسبة عشان افرحها و اجيبها هدية او اي حاجة تفرحها لاني كان نفسي ف حاجة حلوة الوقت ده و معنديش حاجة احلى من اني اشوفها مبسوطة و بتضحك و اسمعها و اشوف لمعة عنيها و هي مبسوطة اهه كنت عايز البسها الخاتم اللي في البوكس بس قولت خليها مفاجأة بقا تستكشف الهدية براحتها في البيت.`,
    images:[IMG.d3a, IMG.d3b]
  },
  {
    id:4,
    date:"المرة الرابعة",
    title:"اكتر مرة محستش فيها بالوقت",
    preview:"أطول يوم قضيناه سوا — واللي فات بأسرع ما يكون.",
    heroImg: IMG.d4a,
    heroColor:"linear-gradient(135deg,#f9e9a0,#d4a843)",
    badge:"الفصل الرابع",
    text:`كنت نازل المرة دي و كانت وحشاني اوي كان بقالي شوية مشوفتهاش بس متوقعتش ان اليوم معاها فيه هيبقى حلو اوي و في نفس الوقت وقته عدى بسرعة مع ان ده اكتر يوم قعدنا فيه سوا بس الوقت معاها بيجري بسرعة و قضينا يوم حلو و كنت عايز اخدها معايا وانا مروح استتقلت اني أودعها و حسيت لا هي حتة مني و مينفعش اسيبها تبعد عني و في كل نظرة لعينيها كنت بحس فعلا انها حتة مني بس طلعت بصورة بحبها اوي اليوم ده و هي اللي لبستها الجاكيت بتاعي فيه كانت كتكوتة موت فيه.`,
    images:[IMG.d4a, IMG.d4b, IMG.d4c]
  },
  {
    id:5,
    date:"المرة الخامسة",
    title:"احلى مرة قابلتها فيها",
    preview:"ممكن يتغير الوصف بعدين — لأن كل مرة بتبقى أحلى.",
    heroImg: IMG.d5a,
    heroColor:"linear-gradient(135deg,#b8e4d4,#5aa88e)",
    badge:"الفصل الخامس",
    text:`ممكن وصف اليوم ده يتغير بعدين لان كل يوم معاها بيبقى احلى من اللي قبله لأن كل مرة بتوحشني اكتر بحب اشوفها اكتر كل حاجة متغيرة عن المرة اللي قبلها بس الحاجة الوحيدة اللي متغيرتش من اول مرة هي التنشئة بتاعتها في اول ما بننزل بس الحمد لله في تغيير انها بقت بتفك اسرع و دي احلى مرة اشوفها فيها مع انها هي هي مريم بس بتحلو في عيني كل شوية و عيني كانت ملازمة عنيها و مفيش احلى منها و من مسكة ايدي لإديها حسيت بيها بكل حاجة جواها و حاجات كتير انا حسيتها و محدش يعرف يشرحها لحد ما روحتها و دي اكتر مرة مكنتش عايز أودعها و اكتر مرة حسيت ان مينفعش اسيبها تكون عايشة بعيد عن حضني او بعيدة عن عيني.`,
    images:[IMG.d5a, IMG.d5b, IMG.d5c]
  },
  {
    id:6,
    date:"الفصل الأخير والأجمل",
    title:"رسالة من القلب 💌",
    preview:"افتح وشوف — في حاجة خاصة بتستناكِ هنا.",
    heroColor:"linear-gradient(135deg,#f0b8cc,#c0687a)",
    badge:"الفصل السادس",
    special: true,
    text:`في الاخير كنت عايز اقولك بقالنا سنة و خمس شهور سوا و كل يوم بحبك اكتر من اليوم اللي قبله و بتوحشيني اكتر و بتحلوي اكتر في عيني و اكتر حاجة حاسسها معاكي ي مريم و ديما بحسها ان انتي حتة مني

و دا تاني عيد نحضره سوا و كل عيد و احنا سوا و كل عيد و انتي معايا و كل عيد و انتي بتاعتي و كل عيد و انتي اختي و صحبتي و بنتي و حبيبتي و حتة مني و كل عيد و انتي عيدي.

بحبك ♡`,
    images:[]
  }
];

(function(){
  const c = document.getElementById('petals');
  const s = ['🌸','🌺','✿','❀','🌹','🌷'];
  for(let i=0;i<22;i++){
    const p = document.createElement('div');
    p.className='petal';
    p.textContent = s[Math.floor(Math.random()*s.length)];
    p.style.left = Math.random()*100+'vw';
    p.style.fontSize = (0.7+Math.random()*0.8)+'rem';
    p.style.animationDuration = (8+Math.random()*14)+'s';
    p.style.animationDelay = (Math.random()*15)+'s';
    c.appendChild(p);
  }
})();

function showScreen(id){
  document.querySelectorAll('.screen').forEach(s=>s.classList.remove('active'));
  const t = document.getElementById(id);
  t.classList.add('active');
  if(t.scrollTo) t.scrollTo(0,0);
}

document.getElementById('pwd-input').addEventListener('keydown',e=>{
  if(e.key==='Enter') tryLogin();
});

function tryLogin(){
  const val = document.getElementById('pwd-input').value;
  const err = document.getElementById('login-error');
  if(val.trim()==='My Roma'){
    buildCards();
    showScreen('main-screen');
  } else {
    err.classList.add('show');
    document.getElementById('pwd-input').value='';
    document.getElementById('pwd-input').classList.add('shake');
    setTimeout(()=>{
      err.classList.remove('show');
      document.getElementById('pwd-input').classList.remove('shake');
    },3000);
  }
}

function buildCards(){
  const grid = document.getElementById('cards-grid');
  if(grid.children.length>0) return;
  dates.forEach((d,i)=>{
    const card = document.createElement('div');
    card.className = 'date-card' + (d.special?' special-card':'');

    let imgHtml = '';
    if(d.heroImg){
      imgHtml = `<img class="card-cover" src="${d.heroImg}" alt="" loading="lazy"><div class="card-img-overlay"></div>`;
    } else {
      imgHtml = `<span class="card-img-placeholder">💌</span>`;
    }

    let waveLabel = '';
    if(d.special){
      waveLabel = `<div class="wave-label"><span class="wave-emoji">👋</span> افتحيه — فيه مفاجأة!</div>`;
    }

    card.innerHTML = `
      <div class="card-img-wrap" style="background:${d.heroColor}">
        ${imgHtml}
        <span class="card-number">${String(i+1).padStart(2,'0')}</span>
      </div>
      <div class="card-body">
        ${waveLabel}
        <p class="card-date">${d.date}</p>
        <h3 class="card-title">${d.title}</h3>
        <p class="card-preview">${d.preview}</p>
        <span class="card-arrow">اقرأ أكتر <span>←</span></span>
      </div>
    `;
    if(d.special){
      card.addEventListener('click', triggerRoseExplosion);
    } else {
      card.addEventListener('click', ()=>openDetail(d));
    }
    grid.appendChild(card);
    setTimeout(()=>card.classList.add('revealed'), 120*i+80);
  });
}

function openDetail(d){
  const hero = document.getElementById('detail-hero');
  const oldImg = hero.querySelector('.hero-img');
  if(oldImg) oldImg.remove();

  hero.style.background = d.heroColor;
  if(d.heroImg){
    const img = document.createElement('img');
    img.className='hero-img';
    img.src = d.heroImg;
    img.alt='';
    hero.insertBefore(img, hero.firstChild);
  }
  document.getElementById('detail-badge').textContent = d.badge;
  document.getElementById('detail-eyebrow').textContent = d.date;
  document.getElementById('detail-title').textContent = d.title;
  document.getElementById('detail-body').textContent = d.text;

  const imgContainer = document.getElementById('detail-images');
  imgContainer.innerHTML='';
  if(d.images && d.images.length){
    d.images.forEach(src=>{
      const slot = document.createElement('div');
      slot.className='detail-img-slot';
      const im = document.createElement('img');
      im.src=src; im.alt=''; im.loading='lazy';
      im.addEventListener('click',()=>openLightbox(src));
      slot.appendChild(im);
      imgContainer.appendChild(slot);
    });
    imgContainer.style.display='grid';
  } else {
    imgContainer.style.display='none';
  }
  showScreen('detail-screen');
}

function goBack(){
  showScreen('main-screen');
}

function openLightbox(src){
  document.getElementById('lightbox-img').src=src;
  document.getElementById('lightbox').classList.add('open');
}
function closeLightbox(){
  document.getElementById('lightbox').classList.remove('open');
}

function triggerRoseExplosion(){
  const overlay = document.getElementById('rose-overlay');
  overlay.classList.remove('fade-out');
  overlay.classList.add('active');

  const roseSymbols = ['🌹','🌹','🌹','🌸','🌺','🥀','💐','❤️','💕','🌹'];
  for(let i=0; i<90; i++){
    const r = document.createElement('div');
    r.className='rose-particle';
    r.textContent = roseSymbols[Math.floor(Math.random()*roseSymbols.length)];
    const x = Math.random()*100;
    const y = Math.random()*100;
    const rot = (Math.random()*720-360)+'deg';
    r.style.cssText=`
      left:${x}vw; top:${y}vh;
      font-size:${1.2+Math.random()*2.5}rem;
      --rot:rotate(${rot});
      animation-duration:${0.8+Math.random()*1.2}s;
      animation-delay:${Math.random()*0.6}s;
    `;
    overlay.appendChild(r);
  }

  setTimeout(()=>{
    document.getElementById('rose-center').classList.add('show');
  }, 900);
}

function proceedToSixth(){
  const overlay = document.getElementById('rose-overlay');
  overlay.classList.add('fade-out');
  setTimeout(()=>{
    overlay.classList.remove('active','fade-out');
    document.getElementById('rose-center').classList.remove('show');
    overlay.querySelectorAll('.rose-particle').forEach(p=>p.remove());
    openDetail(dates[5]);
  }, 650);
}
</script>
</body>
</html>"""

class LoveStoryHandler(http.server.SimpleHTTPRequestHandler):
    """مستقبل الطلبات الخاص بالسيرفر لعرض كود الصفحة بترميز UTF-8 الصحيح"""
    def do_GET(self):
        if self.path == '/' or self.path == '/index.html':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(HTML_CONTENT.encode('utf-8'))
        else:
            self.send_error(404, "المحتوى غير موجود")

    def log_message(self, format, *args):
        # منع طباعة طلبات السيرفر المزعجة في شاشة الـ Terminal للحفاظ على مظهرها نظيفاً
        return

def run_local_server(port):
    with socketserver.TCPServer(("", port), LoveStoryHandler) as httpd:
        httpd.serve_forever()

def main():
    # اختيار منفذ (Port) عشوائي ومناسب لتشغيل السيرفر المحلي
    PORT = 8282
    
    # تشغيل السيرفر في نظام Thread منفصل خلف الكواليس حتى لا يعطل عمل الكود
    server_thread = threading.Thread(target=run_local_server, args=(PORT,))
    server_thread.daemon = True
    server_thread.start()

    # انتظار ثانية واحدة للتأكد من استقرار السيرفر
    time.sleep(1)

    # فتح المتصفح الافتراضي للجهاز تلقائياً على السيرفر المحلي
    print("🌹 [نجاح] تم تشغيل تطبيق بايثون بنجاح!")
    print(f"🔗 جاري فتح الرابط تلقائياً: http://localhost:{PORT}")
    webbrowser.open(f"http://localhost:{PORT}")
    
    print("\n---")
    print("[!] اترك نافذة البايثون هذه مفتوحة أثناء تصفح الموقع.")
    print("[!] لإغلاق السيرفر والتطبيق تماماً، اضغط على Ctrl + C هنا.")
    print("---")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n🌹 تم إغلاق السيرفر بنجاح. شكراً لك!")
        sys.exit(0)

if __name__ == "__main__":
    main()
