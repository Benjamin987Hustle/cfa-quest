// reels/kinetic_scenes.js
// 8 illustrations vectorielles minimalistes et dynamiques (1080x1920) — zéro look PowerPoint !

(function () {
  const C = {
    navy: '#0D1122',
    navySoft: '#1B2447',
    cream: '#F5F4EE',
    royal: '#2537D8',
    royalLight: '#4C60FF',
    yellow: '#FDE047',
    yellowGlow: '#FEF08A',
    white: '#FFFFFF',
    green: '#10B981',
    greenLight: '#34D399',
    red: '#EF4444',
    muted: '#94A3B8',
    inkSoft: '#334155',
  };

  function clamp01(x) { return Math.max(0, Math.min(1, x)); }
  function easeOutCubic(x) { x = clamp01(x); return 1 - Math.pow(1 - x, 3); }
  function easeOutExpo(x) { x = clamp01(x); return x === 1 ? 1 : 1 - Math.pow(2, -10 * x); }
  function easeOutBack(x) {
    x = clamp01(x);
    const c1 = 1.65, c3 = c1 + 1;
    return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
  }
  function lerp(a, b, p) { return a + (b - a) * p; }

  function quadPt(x0, y0, cx, cy, x1, y1, t) {
    const u = 1 - t;
    return {
      x: u * u * x0 + 2 * u * t * cx + t * t * x1,
      y: u * u * y0 + 2 * u * t * cy + t * t * y1,
    };
  }

  function wrap(inner) {
    return `
      <svg viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <filter id="sh" x="-25%" y="-25%" width="150%" height="150%">
            <feDropShadow dx="0" dy="14" stdDeviation="18" flood-color="#060914" flood-opacity="0.22"/>
          </filter>
          <filter id="glowY" x="-40%" y="-40%" width="180%" height="180%">
            <feGaussianBlur stdDeviation="24" result="b"/>
            <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
          </filter>
          <linearGradient id="cardGrad" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#1E2B6B"/>
            <stop offset="100%" stop-color="#0D1122"/>
          </linearGradient>
          <linearGradient id="shineGrad" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0%" stop-color="rgba(255,255,255,0)"/>
            <stop offset="50%" stop-color="rgba(255,255,255,0.22)"/>
            <stop offset="100%" stop-color="rgba(255,255,255,0)"/>
          </linearGradient>
        </defs>
        ${inner}
      </svg>
    `;
  }

  // Decorative subtle floating dots/sparkles for life & depth
  function ambientShapes(t, color) {
    const pts = [
      { x: 140, y: 310, r: 10, s: 1.4 },
      { x: 930, y: 360, r: 14, s: 1.1 },
      { x: 120, y: 1220, r: 12, s: 1.6 },
      { x: 950, y: 1180, r: 9, s: 1.3 },
    ];
    return pts.map((p, i) => {
      const dy = Math.sin(t * p.s + i * 2) * 16;
      return `<circle cx="${p.x}" cy="${(p.y + dy).toFixed(1)}" r="${p.r}" fill="${color}" opacity="0.16"/>`;
    }).join('');
  }

  // 4-point editorial sparkle star
  function star(x, y, r, color, rot = 0, op = 1) {
    return `
      <g transform="translate(${x}, ${y}) rotate(${rot.toFixed(1)})" opacity="${op.toFixed(2)}">
        <path d="M 0 ${-r} Q 0 0 ${r} 0 Q 0 0 0 ${r} Q 0 0 ${-r} 0 Q 0 0 0 ${-r} Z" fill="${color}"/>
      </g>
    `;
  }

  const BEATS = {
    // =========================================================================
    // BEAT 1 (0–2.2s) : ULTRA-FLASHY HOOK + LIGHTBULB "DING!"
    // =========================================================================
    hook_ding(t, dur) {
      // Lightbulb switches ON right at t = 0.44s (synced to real DING! bell chime)
      const dingT = Math.max(0, t - 0.44);
      const isLit = t >= 0.44;
      const litP = easeOutExpo(dingT / 0.35);
      const ringR = 120 + easeOutCubic(dingT / 0.65) * 230;
      const ringOp = isLit ? Math.max(0, 1 - dingT / 0.65) * 0.65 : 0;
      const bulbScale = isLit ? (1 + Math.exp(-dingT * 8) * 0.22 * Math.sin(dingT * 28)) : (0.92 + 0.08 * easeOutCubic(t / 0.35));

      const titlePop = easeOutBack(t / 0.26);
      const numPop = easeOutBack((t - 0.14) / 0.30);
      const subPop = easeOutBack((t - 0.30) / 0.28);
      const dingPop = isLit ? easeOutBack(dingT / 0.24) : 0;

      // 12 radiating golden light rays around the bulb
      let rays = '';
      if (isLit) {
        for (let i = 0; i < 12; i++) {
          const ang = (i * 30) * Math.PI / 180;
          const r1 = 152;
          const r2 = 152 + 64 * litP + Math.sin(t * 14 + i) * 10;
          const x1 = 540 + Math.cos(ang) * r1;
          const y1 = 510 + Math.sin(ang) * r1;
          const x2 = 540 + Math.cos(ang) * r2;
          const y2 = 510 + Math.sin(ang) * r2;
          rays += `<line x1="${x1.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${x2.toFixed(1)}" y2="${y2.toFixed(1)}" stroke="${C.yellow}" stroke-width="11" stroke-linecap="round" opacity="${(0.9 * litP).toFixed(2)}"/>`;
        }
      }

      return wrap(`
        <!-- Shockwave ring on DING! -->
        <circle cx="540" cy="510" r="${ringR.toFixed(1)}" fill="none" stroke="${C.yellow}" stroke-width="8" opacity="${ringOp.toFixed(2)}"/>
        <!-- Soft radial yellow halo behind lit bulb -->
        <circle cx="540" cy="510" r="${(210 * litP).toFixed(1)}" fill="${C.yellow}" opacity="${(0.16 * litP).toFixed(2)}" filter="url(#glowY)"/>

        <!-- Light rays -->
        ${rays}

        <!-- Minimalist Crisp Lightbulb -->
        <g transform="translate(540, 510) scale(${bulbScale.toFixed(3)})">
          <!-- Bulb glass -->
          <path d="M 0 -116 C -68 -116 -112 -64 -112 -4 C -112 36 -90 66 -64 92 C -54 102 -48 114 -46 128 H 46 C 48 114 54 102 64 92 C 90 66 112 36 112 -4 C 112 -64 68 -116 0 -116 Z"
            fill="${isLit ? C.yellow : '#263056'}" stroke="${isLit ? C.white : '#4A5785'}" stroke-width="7" filter="url(#sh)"/>
          <!-- Inner filament -->
          <path d="M -26 68 L -18 -8 Q 0 -30 18 -8 L 26 68" fill="none" stroke="${isLit ? C.navy : '#64748B'}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
          <!-- Specular shine -->
          <path d="M -72 -42 Q -62 -78 -24 -86" fill="none" stroke="${C.white}" stroke-width="9" stroke-linecap="round" opacity="${isLit ? '0.85' : '0.25'}"/>
          <!-- Screw base -->
          <rect x="-46" y="134" width="92" height="22" rx="10" fill="#CBD5E1"/>
          <rect x="-40" y="162" width="80" height="20" rx="10" fill="#94A3B8"/>
          <path d="M -26 184 Q 0 206 26 184 Z" fill="#64748B"/>
        </g>

        <!-- "DING!" comic-editorial pop pill -->
        <g transform="translate(768, 372) rotate(11) scale(${dingPop.toFixed(3)})">
          <rect x="-86" y="-36" width="172" height="72" rx="22" fill="${C.white}" filter="url(#sh)"/>
          <text x="0" y="12" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="38" font-weight="900" fill="${C.navy}">DING !</text>
        </g>

        <!-- Sparkles around headline -->
        ${isLit ? star(185, 860, 32 * litP, C.yellow, t * 70, 0.9) : ''}
        ${isLit ? star(905, 1140, 28 * litP, C.yellow, -t * 60, 0.85) : ''}
        ${isLit ? star(865, 620, 20 * litP, C.white, t * 90, 0.75) : ''}

        <!-- HUGE FLASHY KINETIC TITLE -->
        <g transform="translate(540, 900) scale(${titlePop.toFixed(3)})">
          <text x="0" y="0" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="108" font-weight="900" letter-spacing="-3" fill="${C.white}">ÉCONOMISE</text>
        </g>

        <g transform="translate(540, 1068) rotate(-2) scale(${numPop.toFixed(3)})">
          <rect x="-355" y="-92" width="710" height="176" rx="30" fill="${C.yellow}" filter="url(#sh)"/>
          <text x="0" y="42" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="136" font-weight="900" letter-spacing="-4" fill="${C.navy}">+1 000 $</text>
        </g>

        <g transform="translate(540, 1255) scale(${subPop.toFixed(3)})">
          <text x="0" y="0" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="68" font-weight="800" letter-spacing="-1.5" fill="${C.white}">avec cette astuce !</text>
        </g>
      `);
    },

    // =========================================================================
    // BEAT 2 : REVEAL THE SLEEK CELIAPP CARD (Cream)
    // =========================================================================
    reveal_celiapp(t, dur) {
      const cardPop = easeOutBack(t / 0.38);
      const tilt = Math.sin(t * 2.4) * 2.8;
      const shineX = lerp(-420, 520, (t * 0.55) % 1);
      const badge1 = easeOutBack((t - 0.55) / 0.32);
      const badge2 = easeOutBack((t - 0.95) / 0.32);

      return wrap(`
        ${ambientShapes(t, C.royal)}
        <!-- Big clean title above card -->
        <g transform="translate(540, 390)" opacity="${easeOutCubic(t / 0.25).toFixed(2)}">
          <text x="0" y="0" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="40" font-weight="800" letter-spacing="4" fill="${C.royal}">LE COMPTE SECRET AU CANADA</text>
          <text x="0" y="106" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="112" font-weight="900" letter-spacing="-3" fill="${C.navy}">Le CELIAPP</text>
        </g>

        <!-- Sleek modern metallic debit/account card -->
        <g transform="translate(540, 810) rotate(${tilt.toFixed(2)}) scale(${cardPop.toFixed(3)})">
          <clipPath id="cardClip"><rect x="-350" y="-210" width="700" height="420" rx="40"/></clipPath>
          <rect x="-350" y="-210" width="700" height="420" rx="40" fill="url(#cardGrad)" filter="url(#sh)"/>
          <!-- Animated diagonal metallic sheen -->
          <g clip-path="url(#cardClip)">
            <rect x="${shineX.toFixed(1)}" y="-240" width="180" height="500" transform="skewX(-22)" fill="url(#shineGrad)"/>
            <circle cx="290" cy="-160" r="190" fill="${C.royal}" opacity="0.28"/>
            <circle cx="-260" cy="190" r="160" fill="${C.yellow}" opacity="0.14"/>
          </g>
          <!-- Golden chip -->
          <rect x="-286" y="-135" width="96" height="72" rx="14" fill="${C.yellow}"/>
          <line x1="-286" y1="-99" x2="-190" y2="-99" stroke="${C.navy}" stroke-width="3" opacity="0.35"/>
          <line x1="-238" y1="-135" x2="-238" y2="-63" stroke="${C.navy}" stroke-width="3" opacity="0.35"/>
          <!-- Small minimalist house emblem top-right -->
          <g transform="translate(260, -104)">
            <circle cx="0" cy="0" r="44" fill="rgba(255,255,255,0.12)"/>
            <polygon points="-24,2 0,-20 24,2" fill="${C.yellow}"/>
            <rect x="-16" y="2" width="32" height="22" rx="4" fill="${C.white}"/>
          </g>
          <text x="-286" y="54" font-family="Inter Display, Inter, sans-serif" font-size="68" font-weight="900" letter-spacing="2" fill="${C.white}">CELIAPP</text>
          <text x="-286" y="122" font-family="Inter, sans-serif" font-size="30" font-weight="600" fill="rgba(255,255,255,0.75)">1re propriété · Canada / Québec</text>
        </g>

        <!-- Clean stat pills popping below card -->
        <g transform="translate(310, 1185) scale(${badge1.toFixed(3)})">
          <rect x="-195" y="-56" width="390" height="112" rx="28" fill="${C.white}" filter="url(#sh)"/>
          <text x="0" y="-4" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="48" font-weight="900" fill="${C.royal}">8 000 $</text>
          <text x="0" y="34" text-anchor="middle" font-family="Inter, sans-serif" font-size="25" font-weight="700" fill="${C.inkSoft}">par année</text>
        </g>
        <g transform="translate(770, 1185) scale(${badge2.toFixed(3)})">
          <rect x="-195" y="-56" width="390" height="112" rx="28" fill="${C.yellow}" filter="url(#sh)"/>
          <text x="0" y="-4" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="48" font-weight="900" fill="${C.navy}">40 000 $</text>
          <text x="0" y="34" text-anchor="middle" font-family="Inter, sans-serif" font-size="25" font-weight="700" fill="${C.navy}">à vie</text>
        </g>
      `);
    },

    // =========================================================================
    // BEAT 3 : TAX BILL SLICED IN HALF (Royal Blue)
    // =========================================================================
    tax_slice(t, dur) {
      const sliceP = easeOutExpo((t - 0.55) / 0.45);
      const dropP = easeOutCubic((t - 0.95) / 0.55);
      const refundPop = easeOutBack((t - 1.1) / 0.35);

      return wrap(`
        ${ambientShapes(t, C.yellow)}
        <text x="540" y="370" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="38" font-weight="800" letter-spacing="3" fill="${C.yellow}">AVANTAGE N° 1 · COMME UN REER</text>
        <text x="540" y="470" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="82" font-weight="900" letter-spacing="-2.5" fill="${C.white}">Tes impôts chutent</text>

        <!-- Clean minimalist Tax Receipt being sliced! -->
        <g transform="translate(540, 815)">
          <!-- Upper half of receipt -->
          <g transform="translate(${(-10 * dropP).toFixed(1)}, ${(-16 * dropP).toFixed(1)}) rotate(${(-2.5 * dropP).toFixed(1)})">
            <path d="M -215 -210 H 215 V 18 L -215 62 Z" fill="${C.white}" filter="url(#sh)"/>
            <text x="-165" y="-138" font-family="Inter Display, Inter, sans-serif" font-size="34" font-weight="900" fill="${C.navy}">FACTURE IMPÔT</text>
            <rect x="-165" y="-96" width="210" height="18" rx="9" fill="#E2E8F0"/>
            <rect x="-165" y="-58" width="310" height="18" rx="9" fill="#E2E8F0"/>
            <rect x="-165" y="-20" width="160" height="18" rx="9" fill="#E2E8F0"/>
          </g>
          <!-- Lower half detaching & falling away -->
          <g transform="translate(${(26 * dropP).toFixed(1)}, ${(78 * dropP).toFixed(1)}) rotate(${(8 * dropP).toFixed(1)})" opacity="${(1 - dropP * 0.35).toFixed(2)}">
            <path d="M -215 68 L 215 24 V 195 L 180 172 L 145 195 L 110 172 L 75 195 L 40 172 L 5 195 L -30 172 L -65 195 L -100 172 L -135 195 L -170 172 L -215 195 Z" fill="#E2E8F0" filter="url(#sh)"/>
            <text x="0" y="138" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="44" font-weight="900" fill="${C.red}">− DÉDUIT</text>
          </g>

          <!-- Bright glowing yellow slice beam -->
          <line x1="-290" y1="86" x2="${lerp(-290, 290, sliceP).toFixed(1)}" y2="${lerp(86, 12, sliceP).toFixed(1)}" stroke="${C.yellow}" stroke-width="14" stroke-linecap="round" opacity="${sliceP > 0.01 ? (1 - dropP * 0.6).toFixed(2) : '0'}" filter="url(#glowY)"/>
        </g>

        <!-- Big tax refund badge popping in -->
        <g transform="translate(540, 1185) scale(${refundPop.toFixed(3)})">
          <rect x="-330" y="-66" width="660" height="132" rx="30" fill="${C.yellow}" filter="url(#sh)"/>
          <text x="0" y="-6" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="52" font-weight="900" fill="${C.navy}">+1 000 $ à 3 000 $*</text>
          <text x="0" y="38" text-anchor="middle" font-family="Inter, sans-serif" font-size="25" font-weight="700" fill="${C.navy}">d'économie d'impôt selon ton revenu</text>
        </g>
      `);
    },

    // =========================================================================
    // BEAT 4 : GROWING MONEY PLANT (Cream)
    // =========================================================================
    money_plant(t, dur) {
      const grow = easeOutCubic(t / 1.4);
      const leaf1 = easeOutBack((t - 0.35) / 0.35);
      const leaf2 = easeOutBack((t - 0.60) / 0.35);
      const coin1 = easeOutBack((t - 0.85) / 0.35);
      const coin2 = easeOutBack((t - 1.10) / 0.35);
      const coin3 = easeOutBack((t - 1.35) / 0.35);
      const sway = Math.sin(t * 3.0) * 3;

      return wrap(`
        ${ambientShapes(t, C.green)}
        <text x="540" y="365" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="38" font-weight="800" letter-spacing="3" fill="${C.royal}">TES PLACEMENTS GRANDISSENT</text>
        <text x="540" y="468" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="82" font-weight="900" letter-spacing="-2.5" fill="${C.navy}">0 % d'impôt</text>
        <text x="540" y="535" text-anchor="middle" font-family="Inter, sans-serif" font-size="36" font-weight="600" fill="${C.inkSoft}">sur tous les gains à l'intérieur</text>

        <!-- Minimalist growing plant with golden $ coins -->
        <g transform="translate(540, 1080)">
          <!-- Animated stem growing up -->
          <g transform="rotate(${sway.toFixed(1)})">
            <path d="M 0 0 Q -12 -140 0 ${(-330 * grow).toFixed(1)}" fill="none" stroke="${C.green}" stroke-width="18" stroke-linecap="round"/>
            <!-- Left leaf -->
            <g transform="translate(-4, -145) scale(${leaf1.toFixed(3)})">
              <path d="M 0 0 C -95 -10 -150 -85 -115 -135 C -55 -140 -10 -80 0 0 Z" fill="${C.green}"/>
              <path d="M 0 0 Q -65 -55 -98 -108" fill="none" stroke="${C.greenLight}" stroke-width="5" stroke-linecap="round"/>
            </g>
            <!-- Right leaf -->
            <g transform="translate(4, -210) scale(${leaf2.toFixed(3)})">
              <path d="M 0 0 C 95 -10 150 -85 115 -135 C 55 -140 10 -80 0 0 Z" fill="${C.green}"/>
              <path d="M 0 0 Q 65 -55 98 -108" fill="none" stroke="${C.greenLight}" stroke-width="5" stroke-linecap="round"/>
            </g>
            <!-- Blooming Golden $ Coins -->
            <g transform="translate(0, -355) scale(${coin1.toFixed(3)})">
              <circle cx="0" cy="0" r="64" fill="${C.yellow}" stroke="${C.navy}" stroke-width="6" filter="url(#sh)"/>
              <text x="0" y="22" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="66" font-weight="900" fill="${C.navy}">$</text>
            </g>
            <g transform="translate(-145, -315) scale(${(coin2 * 0.72).toFixed(3)})">
              <circle cx="0" cy="0" r="56" fill="${C.yellow}" stroke="${C.navy}" stroke-width="6" filter="url(#sh)"/>
              <text x="0" y="19" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="56" font-weight="900" fill="${C.navy}">$</text>
            </g>
            <g transform="translate(148, -325) scale(${(coin3 * 0.72).toFixed(3)})">
              <circle cx="0" cy="0" r="56" fill="${C.yellow}" stroke="${C.navy}" stroke-width="6" filter="url(#sh)"/>
              <text x="0" y="19" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="56" font-weight="900" fill="${C.navy}">$</text>
            </g>
          </g>

          <!-- Clean minimalist pot -->
          <polygon points="-130,0 130,0 100,145 -100,145" fill="${C.navy}" filter="url(#sh)"/>
          <rect x="-152" y="-26" width="304" height="44" rx="16" fill="${C.royal}"/>
          <text x="0" y="92" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="34" font-weight="900" fill="${C.yellow}">CELIAPP</text>
        </g>
      `);
    },

    // =========================================================================
    // BEAT 5 : MINIMALIST HOUSE + GOLDEN KEY UNLOCK (Navy)
    // =========================================================================
    house_key(t, dur) {
      const keySlide = easeOutCubic((t - 0.15) / 0.85);
      const keyX = lerp(190, 445, keySlide);
      const unlocked = t > 0.95;
      const sealPop = unlocked ? easeOutBack((t - 0.95) / 0.35) : 0;

      return wrap(`
        ${ambientShapes(t, C.yellow)}
        <text x="540" y="365" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="38" font-weight="800" letter-spacing="3" fill="${C.yellow}">AVANTAGE N° 2 · COMME UN CELI</text>
        <text x="540" y="465" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="78" font-weight="900" letter-spacing="-2" fill="${C.white}">Retrait 100 % libre</text>

        <!-- Glowing halo when unlocked -->
        <circle cx="620" cy="830" r="${unlocked ? (250 + Math.sin(t * 6) * 10).toFixed(1) : '0'}" fill="${C.yellow}" opacity="0.12" filter="url(#glowY)"/>

        <!-- Clean Geometric House -->
        <g transform="translate(635, 855)">
          <rect x="-185" y="-40" width="370" height="260" rx="28" fill="${C.white}" filter="url(#sh)"/>
          <polygon points="-235,-24 0,-215 235,-24" fill="${C.royal}"/>
          <!-- Door -->
          <rect x="-48" y="65" width="96" height="155" rx="18" fill="${C.navy}"/>
          <circle cx="24" cy="148" r="10" fill="${C.yellow}"/>
          <!-- Glowing windows -->
          <rect x="-140" y="25" width="66" height="66" rx="14" fill="${unlocked ? C.yellow : '#CBD5E1'}"/>
          <rect x="74" y="25" width="66" height="66" rx="14" fill="${unlocked ? C.yellow : '#CBD5E1'}"/>
        </g>

        <!-- Sleek Golden Key gliding into the house -->
        <g transform="translate(${keyX.toFixed(1)}, 960) rotate(${unlocked ? '0' : (Math.sin(t * 6) * 5).toFixed(1)})">
          <circle cx="-115" cy="0" r="54" fill="none" stroke="${C.yellow}" stroke-width="20" filter="url(#sh)"/>
          <rect x="-64" y="-12" width="176" height="24" rx="12" fill="${C.yellow}"/>
          <rect x="52" y="10" width="20" height="36" rx="8" fill="${C.yellow}"/>
          <rect x="86" y="10" width="20" height="26" rx="8" fill="${C.yellow}"/>
        </g>

        <!-- 0$ TAX Seal popping above roof -->
        <g transform="translate(635, 625) scale(${sealPop.toFixed(3)})">
          <rect x="-185" y="-42" width="370" height="84" rx="24" fill="${C.yellow}" filter="url(#sh)"/>
          <text x="0" y="13" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="38" font-weight="900" fill="${C.navy}">0 $ D’IMPÔT</text>
        </g>
      `);
    },

    // =========================================================================
    // BEAT 6 : TWO TILES SNAPPING TOGETHER (CELIAPP + RAP = 100 000 $)
    // =========================================================================
    rap_magnet(t, dur) {
      const snap = easeOutBack(t / 0.55);
      const lx = lerp(110, 315, Math.min(1, snap));
      const rx = lerp(970, 765, Math.min(1, snap));
      const totalPop = easeOutBack((t - 0.58) / 0.36);

      return wrap(`
        ${ambientShapes(t, C.yellow)}
        <text x="540" y="370" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="38" font-weight="800" letter-spacing="3" fill="${C.yellow}">LE COMBO MÉCONNU</text>
        <text x="540" y="472" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="82" font-weight="900" letter-spacing="-2.5" fill="${C.white}">Cumule avec le RAP</text>

        <!-- Left tile: CELIAPP -->
        <g transform="translate(${lx.toFixed(1)}, 765)">
          <rect x="-195" y="-125" width="390" height="250" rx="34" fill="${C.white}" filter="url(#sh)"/>
          <text x="0" y="-34" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="34" font-weight="800" fill="${C.royal}">CELIAPP</text>
          <text x="0" y="38" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="62" font-weight="900" fill="${C.navy}">40 000 $</text>
          <text x="0" y="86" text-anchor="middle" font-family="Inter, sans-serif" font-size="24" font-weight="700" fill="${C.green}">Jamais remboursé</text>
        </g>

        <!-- Right tile: RAP -->
        <g transform="translate(${rx.toFixed(1)}, 765)">
          <rect x="-195" y="-125" width="390" height="250" rx="34" fill="${C.navy}" filter="url(#sh)"/>
          <text x="0" y="-34" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="34" font-weight="800" fill="${C.yellow}">RAP (REER)</text>
          <text x="0" y="38" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="62" font-weight="900" fill="${C.white}">60 000 $</text>
          <text x="0" y="86" text-anchor="middle" font-family="Inter, sans-serif" font-size="24" font-weight="600" fill="${C.muted}">Remboursable 15 ans</text>
        </g>

        <!-- Plus badge dead center -->
        <g transform="translate(540, 765) scale(${totalPop.toFixed(3)})">
          <circle cx="0" cy="0" r="48" fill="${C.yellow}" stroke="${C.royal}" stroke-width="8" filter="url(#sh)"/>
          <text x="0" y="18" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="58" font-weight="900" fill="${C.navy}">+</text>
        </g>

        <!-- Huge combined result -->
        <g transform="translate(540, 1110) scale(${totalPop.toFixed(3)})">
          <rect x="-385" y="-82" width="770" height="164" rx="34" fill="${C.yellow}" filter="url(#sh)"/>
          <text x="0" y="-4" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="78" font-weight="900" letter-spacing="-2" fill="${C.navy}">= 100 000 $*</text>
          <text x="0" y="48" text-anchor="middle" font-family="Inter, sans-serif" font-size="27" font-weight="700" fill="${C.navy}">en cotisations combinées par personne (+ gains)</text>
        </g>
      `);
    },

    // =========================================================================
    // BEAT 7 : PAPER AIRPLANE TRANSFER CELIAPP -> REER (Cream)
    // =========================================================================
    plane_transfer(t, dur) {
      const flyP = clamp01((t - 0.2) / 1.45);
      const pt = quadPt(255, 830, 540, 505, 825, 830, flyP);
      // Angle tangent along curve
      const pt2 = quadPt(255, 830, 540, 505, 825, 830, Math.min(1, flyP + 0.02));
      const ang = Math.atan2(pt2.y - pt.y, pt2.x - pt.x) * 180 / Math.PI;
      const stamp = easeOutBack((t - 1.15) / 0.35);

      return wrap(`
        ${ambientShapes(t, C.royal)}
        <text x="540" y="370" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="38" font-weight="800" letter-spacing="3" fill="${C.royal}">ET SI TU N’ACHÈTES JAMAIS ?</text>
        <text x="540" y="472" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="82" font-weight="900" letter-spacing="-2.5" fill="${C.navy}">Aucun piège.</text>

        <!-- Dotted flight arc -->
        <path d="M 255 830 Q 540 505 825 830" fill="none" stroke="${C.royal}" stroke-width="8" stroke-dasharray="18 16" stroke-linecap="round" opacity="0.35"/>

        <!-- Left sleek CELIAPP box -->
        <g transform="translate(230, 910)">
          <rect x="-155" y="-105" width="310" height="210" rx="34" fill="${C.white}" filter="url(#sh)"/>
          <text x="0" y="-8" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="46" font-weight="900" fill="${C.navy}">CELIAPP</text>
          <text x="0" y="46" text-anchor="middle" font-family="Inter, sans-serif" font-size="26" font-weight="600" fill="${C.inkSoft}">Capital + gains</text>
        </g>

        <!-- Right sleek REER box -->
        <g transform="translate(850, 910)">
          <rect x="-155" y="-105" width="310" height="210" rx="34" fill="${C.navy}" filter="url(#sh)"/>
          <text x="0" y="-8" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="48" font-weight="900" fill="${C.yellow}">REER</text>
          <text x="0" y="46" text-anchor="middle" font-family="Inter, sans-serif" font-size="25" font-weight="600" fill="${C.white}">Espace intact</text>
        </g>

        <!-- Paper airplane flying along curve -->
        <g transform="translate(${pt.x.toFixed(1)}, ${pt.y.toFixed(1)}) rotate(${ang.toFixed(1)})">
          <polygon points="58,0 -44,-36 -22,0 -44,36" fill="${C.yellow}" stroke="${C.navy}" stroke-width="6" stroke-linejoin="round" filter="url(#sh)"/>
          <line x1="-22" y1="0" x2="52" y2="0" stroke="${C.navy}" stroke-width="5"/>
        </g>

        <!-- Zero-tax transfer stamp -->
        <g transform="translate(540, 1180) scale(${stamp.toFixed(3)})">
          <rect x="-320" y="-58" width="640" height="116" rx="28" fill="${C.yellow}" stroke="${C.navy}" stroke-width="5" filter="url(#sh)"/>
          <text x="0" y="15" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="44" font-weight="900" fill="${C.navy}">0 $ D’IMPÔT AU TRANSFERT</text>
        </g>
      `);
    },

    // =========================================================================
    // BEAT 8 : CALENDAR 31 DÉC + PADLOCK UNLOCKING + SAVE CTA (Navy)
    // =========================================================================
    calendar_unlock(t, dur) {
      const openP = easeOutBack((t - 0.35) / 0.45);
      const count = Math.round(lerp(0, 8000, easeOutCubic((t - 0.45) / 1.0)));
      const countStr = count.toLocaleString('fr-CA').replace(/\u202f/g, ' ') + ' $';
      const ctaPulse = 1 + Math.sin(t * 5.5) * 0.035;

      return wrap(`
        ${ambientShapes(t, C.yellow)}
        <text x="540" y="365" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="38" font-weight="800" letter-spacing="3" fill="${C.yellow}">LA RÈGLE À NE PAS RATER</text>
        <text x="540" y="468" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="78" font-weight="900" letter-spacing="-2" fill="${C.white}">Ouvre-le cette année</text>

        <!-- Clean Desk Calendar "31 DÉC" on left -->
        <g transform="translate(320, 800)">
          <rect x="-175" y="-175" width="350" height="350" rx="40" fill="${C.white}" filter="url(#sh)"/>
          <path d="M -175 -135 Q -175 -175 -135 -175 H 135 Q 175 -175 175 -135 V -68 H -175 Z" fill="${C.red}"/>
          <!-- Calendar rings -->
          <rect x="-105" y="-204" width="26" height="58" rx="13" fill="${C.yellow}"/>
          <rect x="79" y="-204" width="26" height="58" rx="13" fill="${C.yellow}"/>
          <text x="0" y="-102" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="38" font-weight="900" fill="${C.white}">DÉCEMBRE</text>
          <text x="0" y="78" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="146" font-weight="900" letter-spacing="-5" fill="${C.navy}">31</text>
        </g>

        <!-- Sleek Padlock unlocking on right -->
        <g transform="translate(765, 815)">
          <!-- Animated shackle lifting & pivoting open -->
          <g transform="translate(0, ${(-38 * openP).toFixed(1)}) rotate(${(18 * openP).toFixed(1)}, 64, -85)">
            <path d="M -68 -80 V -150 A 68 68 0 0 1 68 -150 V -80" fill="none" stroke="${C.yellow}" stroke-width="26" stroke-linecap="round"/>
          </g>
          <!-- Padlock body -->
          <rect x="-135" y="-92" width="270" height="236" rx="40" fill="${C.royal}" stroke="${C.yellow}" stroke-width="7" filter="url(#sh)"/>
          <text x="0" y="16" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="56" font-weight="900" fill="${C.yellow}">${countStr}</text>
          <text x="0" y="66" text-anchor="middle" font-family="Inter, sans-serif" font-size="25" font-weight="700" fill="${C.white}">droits activés</text>
        </g>

        <!-- Punchy Save Bookmark CTA -->
        <g transform="translate(540, 1175) scale(${ctaPulse.toFixed(3)})">
          <rect x="-310" y="-54" width="620" height="108" rx="28" fill="${C.yellow}" filter="url(#sh)"/>
          <path d="M -230 -18 H -202 V 20 L -216 10 L -230 20 Z" fill="${C.navy}"/>
          <text x="20" y="14" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="40" font-weight="900" fill="${C.navy}">Enregistre ce Reel !</text>
        </g>
      `);
    },
  };

  window.renderKineticBeat = function (visualName, localT, dur, globalT) {
    const fn = BEATS[visualName];
    if (!fn) return '';
    return fn(localT, dur, globalT);
  };
})();
