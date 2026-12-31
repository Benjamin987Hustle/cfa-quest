// reels/motion_scenes.js
// Moteur d'illustrations vectorielles animées à 30 fps dans la DA "Système Surligneur"
// Personnages parlants (lip-sync sur la voix-off), banques, billets qui voyagent, courbes animées.

(function () {
  const C = {
    navy: '#101426',
    navySoft: '#1B2240',
    cream: '#F5F4EE',
    royal: '#2537D8',
    royalLight: '#4F63FF',
    yellow: '#FDE047',
    yellowDark: '#EAB308',
    white: '#FFFFFF',
    green: '#10B981',
    red: '#EF4444',
    skin: '#F6C7A3',
    skinDark: '#E0A882',
    hair: '#1E243B',
    muted: '#94A3B8',
  };

  function clamp01(x) { return Math.max(0, Math.min(1, x)); }
  function easeOutCubic(x) { x = clamp01(x); return 1 - Math.pow(1 - x, 3); }
  function easeOutBack(x) {
    x = clamp01(x);
    const c1 = 1.5, c3 = c1 + 1;
    return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
  }
  function lerp(a, b, p) { return a + (b - a) * p; }

  // Quadratic Bezier point
  function quadPt(x0, y0, cx, cy, x1, y1, t) {
    const u = 1 - t;
    return {
      x: u * u * x0 + 2 * u * t * cx + t * t * x1,
      y: u * u * y0 + 2 * u * t * cy + t * t * y1,
    };
  }

  // Reusable: Stylized editorial character with talking mouth, blinking eyes, breathing & gestures
  function drawCharacter(x, y, opts) {
    const {
      t = 0,
      speaking = false,
      mood = 'happy', // happy | worried | shocked | think | cool
      shirt = C.royal,
      scale = 1,
      flip = false,
      waveArm = false,
      pointRight = false,
      sweat = false,
    } = opts || {};

    const bob = Math.sin(t * 3.4) * 3.5;
    const blink = (t % 3.4) > 3.24 ? 0.12 : 1;
    const mouthOpen = speaking ? (0.35 + 0.65 * Math.abs(Math.sin(t * 21))) : 0;
    const armAngle = waveArm ? Math.sin(t * 6.5) * 16 - 25 : (pointRight ? -38 : Math.sin(t * 2.5) * 4);
    const flipStr = flip ? 'scale(-1,1)' : '';

    // Mouth SVG
    let mouthSvg = '';
    if (speaking) {
      const mh = 6 + mouthOpen * 15;
      mouthSvg = `<ellipse cx="0" cy="-76" rx="11" ry="${mh.toFixed(1)}" fill="#101426"/>
                  <ellipse cx="0" cy="${(-76 + mh * 0.45).toFixed(1)}" rx="6" ry="${(mh * 0.3).toFixed(1)}" fill="#F87171"/>`;
    } else if (mood === 'worried' || mood === 'shocked') {
      mouthSvg = mood === 'shocked'
        ? `<ellipse cx="0" cy="-74" rx="9" ry="12" fill="#101426"/>`
        : `<path d="M -11 -72 Q 0 -80 11 -72" fill="none" stroke="#101426" stroke-width="3.5" stroke-linecap="round"/>`;
    } else {
      mouthSvg = `<path d="M -12 -78 Q 0 -67 12 -78" fill="none" stroke="#101426" stroke-width="3.6" stroke-linecap="round"/>`;
    }

    // Eyebrows
    const browY = mood === 'shocked' ? -107 : (mood === 'worried' ? -103 : -104);
    const browL = mood === 'worried'
      ? `M -22 ${browY + 4} L -8 ${browY - 3}`
      : `M -22 ${browY} Q -15 ${browY - 4} -8 ${browY}`;
    const browR = mood === 'worried'
      ? `M 8 ${browY - 3} L 22 ${browY + 4}`
      : `M 8 ${browY} Q 15 ${browY - 4} 22 ${browY}`;

    const sweatSvg = sweat
      ? `<path d="M 38 ${-110 + (t * 28 % 22)} Q 45 ${-98 + (t * 28 % 22)} 38 ${-92 + (t * 28 % 22)} Q 31 ${-98 + (t * 28 % 22)} 38 ${-110 + (t * 28 % 22)} Z" fill="#38BDF8" opacity="${(1 - ((t * 28 % 22) / 22)).toFixed(2)}"/>`
      : '';

    return `
      <g transform="translate(${x}, ${(y + bob).toFixed(1)}) scale(${scale}) ${flipStr}">
        <!-- Ground shadow -->
        <ellipse cx="0" cy="88" rx="54" ry="12" fill="rgba(0,0,0,0.16)"/>
        <!-- Torso / Jacket -->
        <path d="M -46 82 C -46 22 -36 -18 0 -18 C 36 -18 46 22 46 82 Z" fill="${shirt}"/>
        <!-- Collar accent -->
        <path d="M -16 -16 L 0 12 L 16 -16 Z" fill="${C.white}"/>
        <path d="M -5 4 L 0 28 L 5 4 Z" fill="${C.yellow}"/>
        <!-- Left arm -->
        <path d="M -40 12 Q -62 38 -52 68" fill="none" stroke="${shirt}" stroke-width="18" stroke-linecap="round"/>
        <circle cx="-52" cy="70" r="10" fill="${C.skin}"/>
        <!-- Right arm (animated) -->
        <g transform="translate(38, 8) rotate(${armAngle.toFixed(1)})">
          <path d="M 0 0 Q 28 18 42 -6" fill="none" stroke="${shirt}" stroke-width="18" stroke-linecap="round"/>
          <circle cx="44" cy="-8" r="10" fill="${C.skin}"/>
        </g>
        <!-- Neck -->
        <rect x="-11" y="-36" width="22" height="24" rx="8" fill="${C.skinDark}"/>
        <!-- Head -->
        <circle cx="0" cy="-86" r="42" fill="${C.skin}"/>
        <!-- Hair -->
        <path d="M -42 -92 C -44 -132 -12 -142 18 -134 C 38 -128 45 -108 42 -90 C 32 -106 14 -114 -12 -112 C -26 -110 -36 -104 -42 -92 Z" fill="${C.hair}"/>
        <!-- Eyes -->
        <g transform="translate(-14, -92) scale(1, ${blink})">
          <circle cx="0" cy="0" r="5" fill="${C.navy}"/>
          <circle cx="1.5" cy="-1.5" r="1.6" fill="${C.white}"/>
        </g>
        <g transform="translate(14, -92) scale(1, ${blink})">
          <circle cx="0" cy="0" r="5" fill="${C.navy}"/>
          <circle cx="1.5" cy="-1.5" r="1.6" fill="${C.white}"/>
        </g>
        <!-- Eyebrows -->
        <path d="${browL}" fill="none" stroke="${C.hair}" stroke-width="3.2" stroke-linecap="round"/>
        <path d="${browR}" fill="none" stroke="${C.hair}" stroke-width="3.2" stroke-linecap="round"/>
        <!-- Cheeks -->
        <circle cx="-24" cy="-82" r="5" fill="#F87171" opacity="0.25"/>
        <circle cx="24" cy="-82" r="5" fill="#F87171" opacity="0.25"/>
        <!-- Mouth -->
        ${mouthSvg}
        ${sweatSvg}
      </g>
    `;
  }

  // Reusable: Speech bubble above character
  function drawSpeechBubble(x, y, text, opts) {
    const { bg = C.white, fg = C.navy, scale = 1, tailLeft = true } = opts || {};
    const w = Math.max(190, text.length * 16 + 44);
    const tx = tailLeft ? -w / 2 + 34 : w / 2 - 34;
    return `
      <g transform="translate(${x}, ${y}) scale(${scale.toFixed(3)})">
        <rect x="${-w / 2}" y="-34" width="${w}" height="64" rx="20" fill="${bg}" filter="url(#softShadow)"/>
        <polygon points="${tx - 10},28 ${tx + 12},28 ${tx - 4},46" fill="${bg}"/>
        <text x="0" y="6" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="25" font-weight="800" fill="${fg}">${text}</text>
      </g>
    `;
  }

  // Reusable: Classical Bank / Vault building
  function drawBank(x, y, label, opts) {
    const {
      accent = C.royal,
      bg = C.white,
      textCol = C.navy,
      badge = '',
      badgeBg = C.yellow,
      badgeFg = C.navy,
      locked = false,
      scale = 1,
      sublabel = '',
    } = opts || {};
    const cardH = sublabel ? 186 : 162;
    return `
      <g transform="translate(${x}, ${y}) scale(${scale.toFixed(3)})">
        <rect x="-116" y="-66" width="232" height="${cardH}" rx="24" fill="${bg}" filter="url(#softShadow)"/>
        <!-- Pediment roof -->
        <polygon points="-92,-24 0,-74 92,-24" fill="${accent}"/>
        <circle cx="0" cy="-42" r="9" fill="${C.yellow}"/>
        <!-- Columns -->
        <rect x="-74" y="-18" width="18" height="62" rx="4" fill="${accent}" opacity="0.22"/>
        <rect x="-28" y="-18" width="18" height="62" rx="4" fill="${accent}" opacity="0.22"/>
        <rect x="10" y="-18" width="18" height="62" rx="4" fill="${accent}" opacity="0.22"/>
        <rect x="56" y="-18" width="18" height="62" rx="4" fill="${accent}" opacity="0.22"/>
        <!-- Base -->
        <rect x="-86" y="42" width="172" height="12" rx="6" fill="${accent}"/>
        <!-- Label -->
        <text x="0" y="76" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="26" font-weight="800" fill="${textCol}">${label}</text>
        ${sublabel ? `<text x="0" y="102" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="600" fill="${C.muted}">${sublabel}</text>` : ''}
        ${badge ? `
          <g transform="translate(0, -96)">
            <rect x="-86" y="-22" width="172" height="40" rx="12" fill="${badgeBg}"/>
            <text x="0" y="5" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="21" font-weight="800" fill="${badgeFg}">${badge}</text>
          </g>
        ` : ''}
        ${locked ? `
          <g transform="translate(76, -52)">
            <circle cx="0" cy="0" r="24" fill="${C.red}"/>
            <rect x="-10" y="-2" width="20" height="15" rx="3" fill="${C.white}"/>
            <path d="M -6 -2 V -8 A 6 6 0 0 1 6 -8 V -2" fill="none" stroke="${C.white}" stroke-width="3.2"/>
          </g>
        ` : ''}
      </g>
    `;
  }

  // Reusable: Stylized House icon
  function drawHouse(x, y, label, opts) {
    const { scale = 1, roof = C.yellow, walls = C.white, textCol = C.white } = opts || {};
    return `
      <g transform="translate(${x}, ${y}) scale(${scale.toFixed(3)})">
        <rect x="-78" y="-12" width="156" height="104" rx="16" fill="${walls}" filter="url(#softShadow)"/>
        <polygon points="-98,-4 0,-84 98,-4" fill="${roof}"/>
        <rect x="-20" y="28" width="40" height="64" rx="8" fill="${C.royal}"/>
        <rect x="-60" y="16" width="28" height="28" rx="6" fill="${C.yellow}"/>
        <rect x="32" y="16" width="28" height="28" rx="6" fill="${C.yellow}"/>
        ${label ? `<text x="0" y="124" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="26" font-weight="800" fill="${textCol}">${label}</text>` : ''}
      </g>
    `;
  }

  // Reusable: Flying Dollar Bills stream along a quadratic Bezier curve
  function drawMoneyStream(x0, y0, cx, cy, x1, y1, t, opts) {
    const { count = 4, speed = 0.65, color = C.green, text = '$', dashColor = 'rgba(253,224,71,0.45)' } = opts || {};
    let svg = `<path d="M ${x0} ${y0} Q ${cx} ${cy} ${x1} ${y1}" fill="none" stroke="${dashColor}" stroke-width="5" stroke-dasharray="12 10" stroke-linecap="round"/>`;
    for (let i = 0; i < count; i++) {
      const p = ((t * speed + i / count) % 1);
      const pt = quadPt(x0, y0, cx, cy, x1, y1, p);
      const op = Math.sin(Math.PI * p);
      const rot = Math.sin(p * Math.PI * 2 + i) * 14;
      svg += `
        <g transform="translate(${pt.x.toFixed(1)}, ${pt.y.toFixed(1)}) rotate(${rot.toFixed(1)})" opacity="${op.toFixed(2)}">
          <rect x="-32" y="-18" width="64" height="36" rx="8" fill="${color}" stroke="${C.white}" stroke-width="2.5"/>
          <circle cx="0" cy="0" r="11" fill="rgba(255,255,255,0.22)"/>
          <text x="0" y="7" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="21" font-weight="800" fill="${C.white}">${text}</text>
        </g>
      `;
    }
    return svg;
  }

  // Reusable: Pill badge
  function drawBadge(x, y, text, bg, fg, scale = 1) {
    const w = Math.max(150, text.length * 16 + 44);
    return `
      <g transform="translate(${x}, ${y}) scale(${scale.toFixed(3)})">
        <rect x="${-w / 2}" y="-28" width="${w}" height="56" rx="16" fill="${bg}" filter="url(#softShadow)"/>
        <text x="0" y="9" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="26" font-weight="800" fill="${fg}">${text}</text>
      </g>
    `;
  }

  // Common SVG wrapper with defs
  function wrapSvg(inner) {
    return `
      <svg viewBox="0 0 900 620" width="900" height="620" xmlns="http://www.w3.org/2000/svg" style="overflow:visible;">
        <defs>
          <filter id="softShadow" x="-20%" y="-20%" width="140%" height="140%">
            <feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#0A0E1E" flood-opacity="0.16"/>
          </filter>
        </defs>
        ${inner}
      </svg>
    `;
  }

  // =========================================================================
  // SCENE ANIMATION LIBRARY (20 bespoke motion-design scenes across 4 Reels!)
  // =========================================================================
  const SCENES = {
    // ---------------- REEL 1 : CELIAPP ----------------
    celiapp_hook(t, dur, speaking) {
      const pCount = easeOutCubic((t - 0.15) / 1.4);
      const val = Math.round(lerp(0, 8000, pCount));
      const valStr = val.toLocaleString('fr-CA').replace(/\u202f/g, ' ') + ' $';
      const pulse = 1 + Math.sin(t * 5.2) * 0.03;
      const bubbleScale = easeOutBack((t - 0.25) / 0.35);
      return wrapSvg(`
        <!-- Glowing vault halo -->
        <circle cx="655" cy="310" r="${(155 + Math.sin(t * 3) * 8).toFixed(1)}" fill="rgba(253,224,71,0.08)"/>
        <!-- Talking character on left -->
        ${drawCharacter(195, 395, { t, speaking, mood: 'happy', shirt: C.royal, scale: 1.32, pointRight: true })}
        ${drawSpeechBubble(245, 165, 'Ouvre-le avant le 31 déc !', { bg: C.yellow, fg: C.navy, scale: bubbleScale })}
        <!-- Money flying from character to CELIAPP bank -->
        ${drawMoneyStream(285, 345, 455, 185, 575, 295, t, { count: 4, speed: 0.72, color: C.green, text: '$' })}
        <!-- CELIAPP Bank -->
        ${drawBank(675, 325, 'CELIAPP', { accent: C.royal, bg: C.white, textCol: C.navy, badge: '0 % D’IMPÔT', sublabel: 'Compte ouvert' })}
        <!-- Live ticking 8 000 $ counter pill -->
        ${drawBadge(675, 515, valStr + ' / an', C.yellow, C.navy, pulse)}
      `);
    },

    celiapp_double(t, dur, speaking) {
      const s2 = easeOutBack((t - 0.9) / 0.4);
      const s3 = easeOutBack((t - 2.4) / 0.4);
      return wrapSvg(`
        <!-- Step 1: Money goes IN -> Tax drops -->
        ${drawBank(195, 255, 'CELIAPP', { accent: C.royal, bg: C.white, textCol: C.navy, badge: '1. À L’ENTRÉE', sublabel: 'Déduction REER' })}
        <!-- Tax bill shrinking -->
        <g transform="translate(195, 495) scale(${(0.85 + 0.15 * easeOutCubic(t / 1.2)).toFixed(3)})">
          <rect x="-124" y="-36" width="248" height="72" rx="20" fill="${C.navy}"/>
          <text x="0" y="-4" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="22" font-weight="800" fill="${C.yellow}">IMPÔTS RÉDUITS</text>
          <text x="0" y="23" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="600" fill="${C.white}">Jusqu’à 8 000 $/an</text>
        </g>

        <!-- Center flowing money bridge -->
        ${drawMoneyStream(305, 250, 450, 140, 595, 250, t, { count: 4, speed: 0.65, color: C.green, text: '$', dashColor: 'rgba(37,55,216,0.35)' })}
        ${drawBadge(450, 112, 'CROISSANCE 0 % IMPÔT', C.royal, C.white, s2)}

        <!-- Step 2: House on right -->
        <g opacity="${clamp01((t - 0.4) / 0.5).toFixed(2)}">
          ${drawHouse(710, 250, '1re PROPRIÉTÉ', { scale: 1.05, roof: C.royal, walls: C.white, textCol: C.navy })}
          <g transform="translate(710, 495) scale(${s3.toFixed(3)})">
            <rect x="-132" y="-36" width="264" height="72" rx="20" fill="${C.yellow}"/>
            <text x="0" y="-4" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="22" font-weight="800" fill="${C.navy}">2. À LA SORTIE</text>
            <text x="0" y="23" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="700" fill="${C.navy}">Retrait 100 % libre</text>
          </g>
        </g>
      `);
    },

    celiapp_rap(t, dur, speaking) {
      const houseScale = 0.95 + Math.sin(t * 3.5) * 0.03;
      const repayBadge = easeOutBack((t - 2.2) / 0.4);
      return wrapSvg(`
        <!-- Top-left CELIAPP bank -->
        ${drawBank(180, 185, 'CELIAPP', { accent: C.navy, bg: C.white, textCol: C.navy, badge: '40 000 $ MAX', scale: 0.85 })}
        <!-- Bottom-left REER / RAP bank -->
        ${drawBank(180, 435, 'REER · RAP', { accent: C.navy, bg: C.white, textCol: C.navy, badge: '60 000 $ MAX', scale: 0.85 })}
        <!-- Dual money streams merging into the House! -->
        ${drawMoneyStream(275, 180, 465, 130, 610, 275, t, { count: 3, speed: 0.68, color: C.green, text: '$' })}
        ${drawMoneyStream(275, 430, 465, 445, 610, 330, t, { count: 3, speed: 0.68, color: C.yellowDark, text: '$' })}
        <!-- Big House on right -->
        ${drawHouse(725, 290, 'MISE DE FONDS', { scale: houseScale * 1.15, roof: C.yellow, walls: C.white, textCol: C.white })}
        <!-- Key difference pill centered -->
        ${drawBadge(450, 565, 'RAP : remboursable 15 ans · CELIAPP : non', C.navy, C.yellow, repayBadge)}
      `);
    },

    celiapp_transfer(t, dur, speaking) {
      const stamp = easeOutBack((t - 1.6) / 0.35);
      return wrapSvg(`
        <!-- Curious character in center-bottom -->
        ${drawCharacter(450, 465, { t, speaking, mood: 'happy', shirt: C.royal, scale: 1.05, waveArm: true })}
        <!-- Left CELIAPP bank -->
        ${drawBank(180, 255, 'CELIAPP', { accent: C.royal, bg: C.white, textCol: C.navy, badge: 'TON ÉPARGNE', scale: 0.92 })}
        <!-- Right REER bank -->
        ${drawBank(720, 255, 'TON REER', { accent: C.navy, bg: C.white, textCol: C.navy, badge: 'ESPACE INTACT', scale: 0.92 })}
        <!-- Smooth money transfer arc between the two banks -->
        ${drawMoneyStream(280, 230, 450, 75, 620, 230, t, { count: 5, speed: 0.65, color: C.green, text: '$', dashColor: 'rgba(37,55,216,0.4)' })}
        <!-- 0$ TAX stamp -->
        <g transform="translate(450, 145) rotate(-5) scale(${stamp.toFixed(3)})">
          <rect x="-130" y="-32" width="260" height="64" rx="16" fill="${C.yellow}" stroke="${C.navy}" stroke-width="4"/>
          <text x="0" y="9" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="28" font-weight="900" fill="${C.navy}">0 $ D’IMPÔT</text>
        </g>
      `);
    },

    celiapp_cta(t, dur, speaking) {
      const unlockP = easeOutCubic((t - 0.3) / 0.7);
      const count = Math.round(lerp(0, 8000, easeOutCubic((t - 0.4) / 1.3)));
      const countStr = count.toLocaleString('fr-CA').replace(/\u202f/g, ' ') + ' $';
      return wrapSvg(`
        ${drawCharacter(215, 385, { t, speaking, mood: 'happy', shirt: C.royal, scale: 1.3, waveArm: true })}
        ${drawSpeechBubble(240, 150, 'Même avec 1 $, ouvre-le !', { bg: C.white, fg: C.navy, scale: easeOutBack((t - 0.15) / 0.35) })}
        <!-- Smartphone mockup activating CELIAPP -->
        <g transform="translate(645, 315)">
          <rect x="-120" y="-200" width="240" height="400" rx="34" fill="${C.navySoft}" stroke="rgba(255,255,255,0.22)" stroke-width="4" filter="url(#softShadow)"/>
          <rect x="-42" y="-182" width="84" height="10" rx="5" fill="rgba(255,255,255,0.2)"/>
          <!-- Green checkmark unlocked -->
          <circle cx="0" cy="-78" r="46" fill="${C.green}" opacity="${(0.2 + 0.8 * unlockP).toFixed(2)}"/>
          <path d="M -18 -78 L -4 -64 L 22 -92" fill="none" stroke="${C.white}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
          <text x="0" y="6" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="24" font-weight="800" fill="${C.white}">CELIAPP ACTIF</text>
          <rect x="-94" y="34" width="188" height="66" rx="16" fill="${C.yellow}"/>
          <text x="0" y="76" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="34" font-weight="900" fill="${C.navy}">${countStr}</text>
          <text x="0" y="138" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="600" fill="${C.muted}">Droits activés</text>
        </g>
      `);
    },

    // ---------------- REEL 2 : ENRON ----------------
    enron_hook(t, dur, speaking) {
      const crashP = easeOutCubic((t - 0.25) / 1.8);
      const price = lerp(90, 0.26, crashP);
      const priceStr = price > 5 ? Math.round(price) + ' $' : '0,26 $';
      const dotX = lerp(420, 815, crashP);
      const dotY = crashP < 0.35 ? lerp(175, 195, crashP / 0.35) : lerp(195, 465, (crashP - 0.35) / 0.65);
      return wrapSvg(`
        <!-- Shocked employee character on left -->
        ${drawCharacter(175, 405, { t, speaking, mood: 'shocked', shirt: C.royal, scale: 1.25, sweat: true })}
        ${drawSpeechBubble(215, 165, 'Toute ma retraite…', { bg: C.white, fg: C.navy, scale: easeOutBack((t - 0.3) / 0.35) })}
        <!-- Live crashing stock chart card -->
        <g transform="translate(360, 110)">
          <rect x="0" y="0" width="500" height="410" rx="28" fill="${C.navySoft}" stroke="rgba(255,255,255,0.16)" stroke-width="2" filter="url(#softShadow)"/>
          <text x="34" y="54" font-family="Inter Display, Inter, sans-serif" font-size="24" font-weight="800" fill="${C.yellow}">ACTION ENRON (2001)</text>
          <text x="466" y="56" text-anchor="end" font-family="Inter Display, Inter, sans-serif" font-size="38" font-weight="900" fill="${crashP > 0.5 ? C.red : C.white}">${priceStr}</text>
          <!-- Grid lines -->
          <line x1="34" y1="120" x2="466" y2="120" stroke="rgba(255,255,255,0.08)" stroke-width="2"/>
          <line x1="34" y1="220" x2="466" y2="220" stroke="rgba(255,255,255,0.08)" stroke-width="2"/>
          <line x1="34" y1="320" x2="466" y2="320" stroke="rgba(255,255,255,0.08)" stroke-width="2"/>
          <!-- Crash path -->
          <path d="M 48 110 L 140 125 L 210 135 L 285 215 L 365 315 L 455 355" fill="none" stroke="${C.red}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="620" stroke-dashoffset="${Math.round(620 * (1 - crashP))}"/>
          <circle cx="${(dotX - 360).toFixed(1)}" cy="${(dotY - 110).toFixed(1)}" r="13" fill="${C.yellow}" stroke="${C.red}" stroke-width="5"/>
          <text x="34" y="388" font-family="Inter, sans-serif" font-size="20" font-weight="600" fill="${C.muted}">−70 milliards $ évaporés en 48 jours</text>
        </g>
      `);
    },

    enron_illusion(t, dur, speaking) {
      const drop = (t * 0.7) % 1;
      const bagY = lerp(240, 445, drop);
      return wrapSvg(`
        <!-- Front stage: Green "PROFITS" screen -->
        <g transform="translate(80, 120)">
          <rect x="0" y="0" width="350" height="270" rx="26" fill="${C.white}" filter="url(#softShadow)"/>
          <text x="30" y="52" font-family="Inter Display, Inter, sans-serif" font-size="24" font-weight="800" fill="${C.green}">CE QU’ILS MONTRENT</text>
          <path d="M 34 210 L 115 170 L 195 145 L 295 85" fill="none" stroke="${C.green}" stroke-width="9" stroke-linecap="round"/>
          <polygon points="295,85 270,84 288,108" fill="${C.green}"/>
          <text x="30" y="246" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="${C.navy}">« Profits records ! »</text>
        </g>
        <!-- Character pointing -->
        ${drawCharacter(225, 485, { t, speaking, mood: 'happy', shirt: C.navy, scale: 0.95, pointRight: true })}
        <!-- Backstage: Hidden debt falling into shell boxes -->
        <g transform="translate(500, 120)">
          <rect x="0" y="0" width="350" height="430" rx="26" fill="${C.navy}" filter="url(#softShadow)"/>
          <text x="30" y="52" font-family="Inter Display, Inter, sans-serif" font-size="23" font-weight="800" fill="${C.yellow}">EN COULISSES</text>
          <!-- Falling red debt bag -->
          <g transform="translate(175, ${(bagY - 120).toFixed(1)})">
            <rect x="-74" y="-26" width="148" height="52" rx="14" fill="${C.red}"/>
            <text x="0" y="8" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="22" font-weight="800" fill="${C.white}">DETTES −$$</text>
          </g>
          <!-- Shell company box -->
          <rect x="42" y="285" width="266" height="106" rx="18" fill="${C.navySoft}" stroke="${C.yellow}" stroke-width="3" stroke-dasharray="10 6"/>
          <text x="175" y="334" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="24" font-weight="800" fill="${C.white}">SOCIÉTÉS ÉCRANS</text>
          <text x="175" y="366" text-anchor="middle" font-family="Inter, sans-serif" font-size="19" font-weight="600" fill="${C.muted}">Cachées hors bilan</text>
        </g>
      `);
    },

    enron_timeline(t, dur, speaking) {
      const p = clamp01((t - 0.15) / Math.max(2.5, dur - 1.2));
      const items = [
        { date: 'AOÛT 2000', title: 'Sommet à ~90 $', sub: '70 G$ de valorisation', col: C.royal, at: 0.0 },
        { date: 'OCT. 2001', title: 'Perte surprise −600 M$', sub: 'La SEC ouvre une enquête', col: C.yellowDark, at: 0.35 },
        { date: '2 DÉC. 2001', title: 'Faillite (Chapitre 11)', sub: 'Action sous 1 $ · 20 000 emplois', col: C.red, at: 0.72 },
      ];
      const lineH = Math.round(350 * p);
      return wrapSvg(`
        <!-- Vertical animated progress rail -->
        <line x1="120" y1="120" x2="120" y2="470" stroke="rgba(16,20,38,0.12)" stroke-width="8" stroke-linecap="round"/>
        <line x1="120" y1="120" x2="120" y2="${120 + lineH}" stroke="${C.red}" stroke-width="8" stroke-linecap="round"/>
        ${items.map((it, idx) => {
          const ip = easeOutBack((p - it.at) / 0.25);
          const y = 120 + idx * 175;
          const isLast = idx === 2;
          return `
            <g transform="translate(0, ${y})" opacity="${clamp01(ip).toFixed(2)}">
              <circle cx="120" cy="0" r="${(18 * Math.min(1, ip)).toFixed(1)}" fill="${it.col}" stroke="${C.white}" stroke-width="5"/>
              <g transform="translate(175, -56) scale(${(0.92 + 0.08 * Math.min(1, ip)).toFixed(3)})">
                <rect x="0" y="0" width="665" height="114" rx="24" fill="${isLast ? C.navy : C.white}" filter="url(#softShadow)"/>
                <rect x="24" y="24" width="164" height="40" rx="10" fill="${isLast ? C.yellow : 'rgba(37,55,216,0.10)'}"/>
                <text x="106" y="51" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="21" font-weight="800" fill="${isLast ? C.navy : C.royal}">${it.date}</text>
                <text x="212" y="51" font-family="Inter Display, Inter, sans-serif" font-size="29" font-weight="800" fill="${isLast ? C.white : C.navy}">${it.title}</text>
                <text x="212" y="86" font-family="Inter, sans-serif" font-size="23" font-weight="500" fill="${isLast ? C.muted : '#475569'}">${it.sub}</text>
              </g>
            </g>
          `;
        }).join('')}
      `);
    },

    enron_lesson(t, dur, speaking) {
      const fall = easeOutCubic((t - 0.5) / 0.8);
      const tilt = fall * 32;
      return wrapSvg(`
        <!-- Left: 1 single stock crashing -->
        <g transform="translate(220, 300)">
          <rect x="-155" y="-185" width="310" height="370" rx="28" fill="rgba(16,20,38,0.28)" stroke="rgba(255,255,255,0.18)" stroke-width="2"/>
          <text x="0" y="-128" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="23" font-weight="800" fill="#FCA5A5">1 SEULE ACTION</text>
          <g transform="translate(0, ${(fall * 55).toFixed(1)}) rotate(${tilt.toFixed(1)})">
            <rect x="-64" y="-56" width="128" height="112" rx="20" fill="${C.red}"/>
            <text x="0" y="10" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="36" font-weight="900" fill="${C.white}">−99 %</text>
          </g>
          <text x="0" y="148" text-anchor="middle" font-family="Inter, sans-serif" font-size="22" font-weight="600" fill="rgba(255,255,255,0.8)">Tout est détruit</text>
        </g>

        <!-- Right: Diversified portfolio intact -->
        <g transform="translate(650, 300)">
          <rect x="-185" y="-185" width="370" height="370" rx="28" fill="${C.white}" filter="url(#softShadow)"/>
          <text x="0" y="-128" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="23" font-weight="800" fill="${C.royal}">PORTEFEUILLE DIVERSIFIÉ</text>
          ${Array.from({ length: 9 }, (_, i) => {
            const col = i % 3, row = Math.floor(i / 3);
            const bx = -100 + col * 74, by = -80 + row * 68;
            const isDead = i === 4;
            return `<rect x="${bx}" y="${by}" width="54" height="48" rx="12" fill="${isDead ? C.red : C.green}" opacity="${isDead ? (1 - fall * 0.6).toFixed(2) : '0.92'}"/>`;
          }).join('')}
          <text x="0" y="148" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="24" font-weight="800" fill="${C.navy}">1 faillite ≠ ta ruine</text>
        </g>
      `);
    },

    enron_cta(t, dur, speaking) {
      const glow = 1 + Math.sin(t * 4.5) * 0.04;
      return wrapSvg(`
        ${drawCharacter(225, 390, { t, speaking, mood: 'happy', shirt: C.royal, scale: 1.28, waveArm: true })}
        <!-- Shield of diversification -->
        <g transform="translate(640, 305) scale(${glow.toFixed(3)})">
          <path d="M 0 -170 L 138 -115 V 18 C 138 106 78 164 0 198 C -78 164 -138 106 -138 18 V -115 Z" fill="${C.royal}" stroke="${C.yellow}" stroke-width="8" filter="url(#softShadow)"/>
          <path d="M -38 8 L -8 38 L 48 -28" fill="none" stroke="${C.yellow}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>
          <text x="0" y="122" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="22" font-weight="800" fill="${C.white}">DIVERSIFICATION</text>
        </g>
      `);
    },

    // ---------------- REEL 3 : ORDRE DES COMPTES ----------------
    ordre_hook(t, dur, speaking) {
      const activeIdx = Math.floor(t * 1.4) % 3;
      return wrapSvg(`
        <!-- Character looking at 3 bank doors -->
        ${drawCharacter(145, 425, { t, speaking, mood: 'worried', shirt: C.royal, scale: 1.15, pointRight: true })}
        ${drawSpeechBubble(205, 195, 'Lequel choisir ?', { bg: C.yellow, fg: C.navy, scale: easeOutBack((t - 0.2) / 0.35) })}
        <!-- 3 Envelopes / Banks -->
        ${drawBank(405, 255, 'CELIAPP', { accent: C.royal, bg: activeIdx === 0 ? C.yellow : C.white, badge: '8 000 $/an', scale: 0.72 })}
        ${drawBank(590, 255, 'CELI', { accent: C.royal, bg: activeIdx === 1 ? C.yellow : C.white, badge: '7 500 $ (2027)', scale: 0.72 })}
        ${drawBank(775, 255, 'REER', { accent: C.royal, bg: activeIdx === 2 ? C.yellow : C.white, badge: '33 810 $ max', scale: 0.72 })}
        <!-- Money stream going toward the 3 doors -->
        ${drawMoneyStream(230, 395, 420, 440, 590, 365, t, { count: 4, speed: 0.7, color: C.green, text: '$' })}
        ${drawBadge(590, 515, 'Même épargne ≠ même impôt', C.navySoft, C.yellow, 1)}
      `);
    },

    ordre_celiapp(t, dur, speaking) {
      return wrapSvg(`
        ${drawCharacter(185, 395, { t, speaking, mood: 'happy', shirt: C.royal, scale: 1.2, pointRight: true })}
        ${drawMoneyStream(265, 340, 415, 200, 520, 285, t, { count: 4, speed: 0.7, color: C.green, text: '$', dashColor: 'rgba(37,55,216,0.35)' })}
        ${drawBank(620, 290, 'CELIAPP', { accent: C.royal, bg: C.white, badge: '1re PROPRIÉTÉ', sublabel: '8 000 $/an · 40 000 $ vie', scale: 1.05 })}
        ${drawBadge(620, 510, 'Déduction + Retrait 0 % impôt', C.yellow, C.navy, easeOutBack((t - 0.6) / 0.4))}
      `);
    },

    ordre_celi(t, dur, speaking) {
      const p2027 = easeOutBack((t - 1.5) / 0.4);
      return wrapSvg(`
        <!-- Bidirectional flow: deposit AND free withdrawal -->
        ${drawBank(450, 280, 'CELI', { accent: C.royal, bg: C.white, badge: '0 % SUR LES GAINS', sublabel: 'Retraits libres en tout temps', scale: 1.12 })}
        ${drawMoneyStream(120, 220, 260, 120, 345, 240, t, { count: 3, speed: 0.65, color: C.green, text: '$', dashColor: 'rgba(16,185,129,0.4)' })}
        ${drawMoneyStream(555, 295, 685, 385, 815, 265, t, { count: 3, speed: 0.65, color: C.royal, text: '$', dashColor: 'rgba(37,55,216,0.4)' })}
        <text x="160" y="340" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="23" font-weight="800" fill="${C.navy}">TU DÉPOSES</text>
        <text x="745" y="375" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="23" font-weight="800" fill="${C.royal}">TU RETIRES LIBRE</text>
        <!-- 2026 -> 2027 bump -->
        <g transform="translate(450, 515) scale(${p2027.toFixed(3)})">
          <rect x="-255" y="-40" width="510" height="80" rx="22" fill="${C.navy}"/>
          <text x="0" y="10" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="30" font-weight="800" fill="${C.yellow}">2026 : 7 000 $  →  2027 : 7 500 $</text>
        </g>
      `);
    },

    ordre_reer(t, dur, speaking) {
      return wrapSvg(`
        <!-- High tax today -> RRSP bridge -> Lower tax at retirement -->
        <g transform="translate(185, 265)">
          <rect x="-135" y="-110" width="270" height="220" rx="26" fill="rgba(16,20,38,0.28)" stroke="rgba(255,255,255,0.2)" stroke-width="2"/>
          <text x="0" y="-56" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="22" font-weight="800" fill="${C.yellow}">AUJOURD’HUI</text>
          <text x="0" y="10" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="40" font-weight="900" fill="${C.white}">IMPÔT ÉLEVÉ</text>
          <text x="0" y="58" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="600" fill="rgba(255,255,255,0.85)">Tu déduis ton REER</text>
        </g>
        ${drawMoneyStream(320, 265, 450, 140, 580, 265, t, { count: 4, speed: 0.62, color: C.green, text: '$' })}
        <g transform="translate(715, 265)">
          <rect x="-135" y="-110" width="270" height="220" rx="26" fill="${C.white}" filter="url(#softShadow)"/>
          <text x="0" y="-56" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="22" font-weight="800" fill="${C.royal}">À LA RETRAITE</text>
          <text x="0" y="10" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="38" font-weight="900" fill="${C.navy}">IMPÔT + BAS</text>
          <text x="0" y="58" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="600" fill="#475569">Tu paies moins d’impôt</text>
        </g>
        ${drawBadge(450, 500, 'Plafond ARC 2026 : 18 % (max 33 810 $)', C.yellow, C.navy, 1)}
      `);
    },

    ordre_cta(t, dur, speaking) {
      const idx = Math.floor(t * 2.2) % 3;
      const boxes = [
        { x: 185, name: 'CELIAPP', role: '1re maison' },
        { x: 450, name: 'CELI', role: 'Flexibilité' },
        { x: 715, name: 'REER', role: 'Retraite' },
      ];
      return wrapSvg(`
        ${boxes.map((b, i) => {
          const active = i === idx;
          return `
            <g transform="translate(${b.x}, ${active ? 265 : 290}) scale(${active ? 1.08 : 0.96})">
              <rect x="-112" y="-120" width="224" height="240" rx="28" fill="${active ? C.yellow : C.navySoft}" stroke="${active ? C.yellow : 'rgba(255,255,255,0.18)'}" stroke-width="3" filter="url(#softShadow)"/>
              <text x="0" y="-22" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="36" font-weight="900" fill="${active ? C.navy : C.white}">${b.name}</text>
              <text x="0" y="28" text-anchor="middle" font-family="Inter, sans-serif" font-size="24" font-weight="700" fill="${active ? C.navy : C.muted}">${b.role}</text>
              <circle cx="0" cy="82" r="14" fill="${active ? C.navy : C.royal}"/>
              <path d="M -6 82 L -1 87 L 8 77" fill="none" stroke="${C.white}" stroke-width="3.5" stroke-linecap="round"/>
            </g>
          `;
        }).join('')}
        ${drawBadge(450, 520, 'Vérifie tes droits dans Mon dossier ARC', C.white, C.navy, 1)}
      `);
    },

    // ---------------- REEL 4 : KRACH 2008 ----------------
    krach_hook(t, dur, speaking) {
      const p = easeOutCubic((t - 0.15) / 1.7);
      const val = Math.round(lerp(100000, 43000, p));
      const valStr = val.toLocaleString('fr-CA').replace(/\u202f/g, ' ') + ' $';
      const btnPulse = 1 + Math.sin(t * 6) * 0.04;
      return wrapSvg(`
        <!-- Sweating worried character on left -->
        ${drawCharacter(175, 400, { t, speaking, mood: 'worried', shirt: C.royal, scale: 1.26, sweat: true })}
        <!-- Portfolio plunging card -->
        <g transform="translate(365, 105)">
          <rect x="0" y="0" width="495" height="315" rx="28" fill="${C.navySoft}" stroke="rgba(239,68,68,0.45)" stroke-width="2.5" filter="url(#softShadow)"/>
          <text x="32" y="52" font-family="Inter Display, Inter, sans-serif" font-size="22" font-weight="800" fill="${C.muted}">TON PORTEFEUILLE · 2008</text>
          <text x="32" y="122" font-family="Inter Display, Inter, sans-serif" font-size="60" font-weight="900" fill="${p > 0.3 ? C.red : C.white}">${valStr}</text>
          <path d="M 34 175 L 130 165 L 210 210 L 315 245 L 455 282" fill="none" stroke="${C.red}" stroke-width="8" stroke-linecap="round" stroke-dasharray="520" stroke-dashoffset="${Math.round(520 * (1 - p))}"/>
          <rect x="330" y="84" width="132" height="44" rx="12" fill="rgba(239,68,68,0.22)"/>
          <text x="396" y="114" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="28" font-weight="900" fill="#FCA5A5">−57 %</text>
        </g>
        <!-- Two choice buttons pulsing -->
        <g transform="translate(485, 505) scale(${btnPulse.toFixed(3)})">
          <rect x="-112" y="-36" width="224" height="72" rx="18" fill="${C.red}"/>
          <text x="0" y="10" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="28" font-weight="900" fill="${C.white}">VENDRE</text>
        </g>
        <g transform="translate(745, 505) scale(${(2 - btnPulse).toFixed(3)})">
          <rect x="-112" y="-36" width="224" height="72" rx="18" fill="${C.yellow}"/>
          <text x="0" y="10" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="28" font-weight="900" fill="${C.navy}">TENIR</text>
        </g>
      `);
    },

    krach_double_loss(t, dur, speaking) {
      const p = clamp01((t - 0.3) / 2.2);
      const rocketX = lerp(495, 815, easeOutCubic(p));
      const rocketY = lerp(385, 140, easeOutCubic(p));
      return wrapSvg(`
        <!-- Left card: Locks the loss -->
        <g transform="translate(45, 110)">
          <rect x="0" y="0" width="380" height="410" rx="28" fill="${C.white}" filter="url(#softShadow)"/>
          <text x="30" y="54" font-family="Inter Display, Inter, sans-serif" font-size="23" font-weight="800" fill="${C.red}">1. PERTE VERROUILLÉE</text>
          ${drawCharacter(190, 260, { t, speaking: false, mood: 'worried', shirt: C.navy, scale: 0.95, sweat: true })}
          <rect x="52" y="340" width="276" height="48" rx="12" fill="rgba(239,68,68,0.12)"/>
          <text x="190" y="372" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="23" font-weight="800" fill="${C.red}">Vendu au creux (−57 %)</text>
        </g>

        <!-- Right card: Misses the rebound -->
        <g transform="translate(465, 110)">
          <rect x="0" y="0" width="390" height="410" rx="28" fill="${C.navy}" filter="url(#softShadow)"/>
          <text x="30" y="54" font-family="Inter Display, Inter, sans-serif" font-size="23" font-weight="800" fill="${C.yellow}">2. REBOND RATÉ</text>
          <path d="M 34 310 Q 170 285 350 95" fill="none" stroke="${C.green}" stroke-width="9" stroke-linecap="round" stroke-dasharray="460" stroke-dashoffset="${Math.round(460 * (1 - p))}"/>
          <circle cx="${(rocketX - 465).toFixed(1)}" cy="${(rocketY - 110).toFixed(1)}" r="15" fill="${C.yellow}"/>
          <text x="30" y="372" font-family="Inter, sans-serif" font-size="22" font-weight="600" fill="${C.white}">La reprise part sans lui</text>
        </g>
      `);
    },

    krach_recovery(t, dur, speaking) {
      const p = clamp01((t - 0.1) / Math.max(2.6, dur - 1.0));
      const pts = [
        [95, 295],  // Oct 2007 (1565)
        [245, 445], // Mar 2009 (676)
        [515, 290], // Mar 2013 (1569)
        [815, 125], // End 2019 (3230)
      ];
      const pathD = `M ${pts[0][0]} ${pts[0][1]} L ${pts[1][0]} ${pts[1][1]} L ${pts[2][0]} ${pts[2][1]} L ${pts[3][0]} ${pts[3][1]}`;
      return wrapSvg(`
        <rect x="40" y="70" width="820" height="475" rx="30" fill="${C.white}" filter="url(#softShadow)"/>
        <text x="80" y="122" font-family="Inter Display, Inter, sans-serif" font-size="24" font-weight="800" fill="${C.royal}">S&amp;P 500 · HISTORIQUE RÉEL (2007 → 2019)</text>
        <!-- Reference peak dashed line -->
        <line x1="80" y1="295" x2="825" y2="295" stroke="rgba(16,20,38,0.16)" stroke-width="3" stroke-dasharray="10 8"/>
        <!-- Animated S&P 500 curve -->
        <path d="${pathD}" fill="none" stroke="${C.royal}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="920" stroke-dashoffset="${Math.round(920 * (1 - p))}"/>
        <!-- Key milestones appearing in sync -->
        <g opacity="${clamp01(p * 4).toFixed(2)}">
          <circle cx="95" cy="295" r="11" fill="${C.navy}"/>
          <text x="95" y="268" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="21" font-weight="800" fill="${C.navy}">2007 · 1 565</text>
        </g>
        <g opacity="${clamp01((p - 0.2) * 4).toFixed(2)}">
          <circle cx="245" cy="445" r="13" fill="${C.red}"/>
          <rect x="148" y="464" width="194" height="44" rx="12" fill="${C.red}"/>
          <text x="245" y="493" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="21" font-weight="800" fill="${C.white}">MARS 2009 · 676</text>
        </g>
        <g opacity="${clamp01((p - 0.5) * 4).toFixed(2)}">
          <circle cx="515" cy="290" r="13" fill="${C.royal}"/>
          <rect x="415" y="314" width="205" height="44" rx="12" fill="${C.navy}"/>
          <text x="517" y="343" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="21" font-weight="800" fill="${C.yellow}">2013 · SOMMET</text>
        </g>
        <g opacity="${clamp01((p - 0.8) * 5).toFixed(2)}">
          <circle cx="815" cy="125" r="15" fill="${C.green}"/>
          <rect x="645" y="148" width="195" height="48" rx="14" fill="${C.yellow}"/>
          <text x="742" y="180" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="23" font-weight="900" fill="${C.navy}">2019 · +370 %</text>
        </g>
      `);
    },

    krach_lesson(t, dur, speaking) {
      const waveOffset = (t * 80) % 160;
      return wrapSvg(`
        <!-- Calm investor resting above volatile market waves -->
        <g opacity="0.28">
          <path d="M ${-160 + waveOffset} 470 Q ${-80 + waveOffset} 410 ${0 + waveOffset} 470 T ${160 + waveOffset} 470 T ${320 + waveOffset} 470 T ${480 + waveOffset} 470 T ${640 + waveOffset} 470 T ${800 + waveOffset} 470 T ${960 + waveOffset} 470" fill="none" stroke="${C.yellow}" stroke-width="8"/>
        </g>
        ${drawCharacter(245, 365, { t, speaking, mood: 'happy', shirt: C.navy, scale: 1.25, waveArm: true })}
        <!-- Emergency fund cushion + Long term card -->
        <g transform="translate(625, 295)">
          <rect x="-195" y="-145" width="390" height="290" rx="28" fill="${C.white}" filter="url(#softShadow)"/>
          <rect x="-155" y="-105" width="310" height="92" rx="18" fill="${C.cream}"/>
          <text x="0" y="-65" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="24" font-weight="800" fill="${C.royal}">1. FONDS D’URGENCE</text>
          <text x="0" y="-34" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="600" fill="#475569">Évite de vendre au creux</text>
          <rect x="-155" y="14" width="310" height="92" rx="18" fill="${C.yellow}"/>
          <text x="0" y="54" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="24" font-weight="800" fill="${C.navy}">2. HORIZON 5–10+ ANS</text>
          <text x="0" y="85" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="${C.navy}">Laisse le temps agir</text>
        </g>
      `);
    },

    krach_cta(t, dur, speaking) {
      const p = easeOutCubic(Math.min(1, t / 1.5));
      return wrapSvg(`
        ${drawCharacter(230, 385, { t, speaking, mood: 'happy', shirt: C.royal, scale: 1.28, pointRight: true })}
        <!-- Crossed out PANIC button + rising green curve -->
        <g transform="translate(635, 290)">
          <rect x="-185" y="-165" width="370" height="330" rx="30" fill="${C.navySoft}" stroke="rgba(255,255,255,0.18)" stroke-width="2.5" filter="url(#softShadow)"/>
          <path d="M -135 90 Q -40 40 20 55 T 135 -95" fill="none" stroke="${C.green}" stroke-width="10" stroke-linecap="round" stroke-dasharray="380" stroke-dashoffset="${Math.round(380 * (1 - p))}"/>
          <circle cx="135" cy="-95" r="13" fill="${C.yellow}" opacity="${p.toFixed(2)}"/>
          <g transform="translate(0, 128)">
            <rect x="-130" y="-28" width="260" height="52" rx="14" fill="${C.yellow}"/>
            <text x="0" y="7" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="24" font-weight="900" fill="${C.navy}">GARDER LE CAP</text>
          </g>
        </g>
      `);
    },
  };

  window.renderMotionScene = function (sceneName, localT, sceneDur, isSpeaking) {
    const fn = SCENES[sceneName];
    if (!fn) return '';
    return fn(localT, sceneDur, isSpeaking);
  };
})();
