/* Original MUTCD-style sign illustrations for CT Permit Practice.
   Every sign is a simplified, standard-shape/standard-color depiction
   (not a scan or trace of any copyrighted artwork). Each has role="img"
   and an aria-label / <title> for screen readers. */
const SIGNS = {

hawk_red: `<svg viewBox="0 0 120 260" role="img" aria-label="Pedestrian HAWK signal showing two solid red lamps lit">
 <title>HAWK signal: solid red</title>
 <rect x="20" y="8" width="80" height="244" rx="14" fill="#2b2b2b"/>
 <circle cx="42" cy="46" r="20" fill="#E8493C"/>
 <circle cx="78" cy="46" r="20" fill="#E8493C"/>
 <circle cx="60" cy="118" r="20" fill="#F2C230"/>
 <rect x="30" y="168" width="60" height="70" rx="8" fill="#fff" stroke="#2b2b2b" stroke-width="3"/>
 <g fill="#2b2b2b"><circle cx="60" cy="188" r="7"/><rect x="52" y="198" width="16" height="26" rx="4"/></g>
</svg>`,

hawk_flash_red: `<svg viewBox="0 0 120 260" role="img" aria-label="Pedestrian HAWK signal with both red lamps flashing, shown as alternating brightness">
 <title>HAWK signal: flashing red</title>
 <rect x="20" y="8" width="80" height="244" rx="14" fill="#2b2b2b"/>
 <circle cx="42" cy="46" r="20" fill="#E8493C"/>
 <circle cx="42" cy="46" r="26" fill="none" stroke="#E8493C" stroke-width="3" opacity=".6"/>
 <circle cx="78" cy="46" r="20" fill="#1a1a1a"/>
 <circle cx="60" cy="118" r="20" fill="#332b14"/>
 <rect x="30" y="168" width="60" height="70" rx="8" fill="#fff" stroke="#2b2b2b" stroke-width="3"/>
 <g fill="#2b2b2b"><circle cx="60" cy="188" r="7"/><rect x="52" y="198" width="16" height="26" rx="4"/></g>
</svg>`,

octagon_shape: `<svg viewBox="0 0 180 180" role="img" aria-label="Plain red octagon, the eight-sided shape reserved only for stop signs">
 <title>Octagon shape</title>
 <polygon points="63,8 117,8 172,63 172,117 117,172 63,172 8,117 8,63" fill="#B0281E" stroke="#fff" stroke-width="4"/>
</svg>`,

triangle_shape: `<svg viewBox="0 0 200 180" role="img" aria-label="Downward-pointing red and white triangle, the shape reserved for yield signs">
 <title>Triangle shape</title>
 <polygon points="20,20 180,20 100,165" fill="#fff" stroke="#B0281E" stroke-width="14"/>
</svg>`,

diamond_shape: `<svg viewBox="0 0 180 180" role="img" aria-label="Plain yellow diamond, the shape used for warning signs">
 <title>Diamond shape</title>
 <rect x="35" y="35" width="110" height="110" fill="#F2C230" stroke="#2b2b2b" stroke-width="4" transform="rotate(45 90 90)"/>
</svg>`,

pentagon_shape: `<svg viewBox="0 0 180 180" role="img" aria-label="Plain fluorescent yellow-green pentagon, the five-sided shape used for school zone signs">
 <title>Pentagon shape</title>
 <polygon points="90,10 168,68 138,165 42,165 12,68" fill="#D6E24A" stroke="#2b2b2b" stroke-width="4"/>
</svg>`,

circle_shape: `<svg viewBox="0 0 180 180" role="img" aria-label="Plain yellow circle, the shape used for railroad crossing advance warning signs">
 <title>Circle shape</title>
 <circle cx="90" cy="90" r="80" fill="#F2C230" stroke="#2b2b2b" stroke-width="4"/>
</svg>`,

stop_sign: `<svg viewBox="0 0 180 180" role="img" aria-label="Red octagon stop sign with white STOP lettering">
 <title>Stop sign</title>
 <polygon points="63,8 117,8 172,63 172,117 117,172 63,172 8,117 8,63" fill="#B0281E" stroke="#fff" stroke-width="5"/>
 <text x="90" y="106" text-anchor="middle" font-family="Overpass,sans-serif" font-weight="800" font-size="44" fill="#fff">STOP</text>
</svg>`,

yield_sign_reg: `<svg viewBox="0 0 200 180" role="img" aria-label="Red and white downward-pointing triangle yield sign">
 <title>Yield sign</title>
 <polygon points="20,20 180,20 100,165" fill="#fff" stroke="#B0281E" stroke-width="14"/>
 <text x="100" y="115" text-anchor="middle" font-family="Overpass,sans-serif" font-weight="800" font-size="30" fill="#B0281E">YIELD</text>
</svg>`,

do_not_enter: `<svg viewBox="0 0 160 160" role="img" aria-label="Square red sign with a white horizontal bar, meaning do not enter">
 <title>Do Not Enter sign</title>
 <rect x="4" y="4" width="152" height="152" fill="#fff" stroke="#2b2b2b" stroke-width="3"/>
 <circle cx="80" cy="80" r="66" fill="#B0281E"/>
 <rect x="34" y="70" width="92" height="20" rx="3" fill="#fff"/>
</svg>`,

wrongway_reg: `<svg viewBox="0 0 240 150" role="img" aria-label="Red rectangular sign reading WRONG WAY">
 <title>Wrong Way sign</title>
 <rect x="4" y="4" width="232" height="142" rx="10" fill="#B0281E"/>
 <rect x="12" y="12" width="216" height="126" rx="6" fill="none" stroke="#fff" stroke-width="5"/>
 <text x="120" y="68" text-anchor="middle" font-family="Overpass,sans-serif" font-weight="800" font-size="38" fill="#fff">WRONG</text>
 <text x="120" y="118" text-anchor="middle" font-family="Overpass,sans-serif" font-weight="800" font-size="38" fill="#fff">WAY</text>
</svg>`,

no_uturn: `<svg viewBox="0 0 170 170" role="img" aria-label="White sign showing a U-turn arrow crossed out by a red circle and slash">
 <title>No U-Turn sign</title>
 <rect x="4" y="4" width="162" height="162" rx="10" fill="#fff" stroke="#2b2b2b" stroke-width="4"/>
 <path d="M60 120 V70 a30 30 0 0 1 60 0 v34" fill="none" stroke="#2b2b2b" stroke-width="12" stroke-linecap="round"/>
 <path d="M104 96 l24 8 -6 -26 z" fill="#2b2b2b"/>
 <circle cx="85" cy="85" r="66" fill="none" stroke="#B0281E" stroke-width="11"/>
 <line x1="35" y1="35" x2="135" y2="135" stroke="#B0281E" stroke-width="11"/>
</svg>`,

keep_right_reg: `<svg viewBox="0 0 160 200" role="img" aria-label="White rectangular sign with a black arrow curving down and to the right, meaning keep right of the obstruction ahead">
 <title>Keep Right sign</title>
 <rect x="4" y="4" width="152" height="192" rx="10" fill="#fff" stroke="#2b2b2b" stroke-width="4"/>
 <path d="M50 40 v70 q0 40 40 40 h20" fill="none" stroke="#2b2b2b" stroke-width="16" stroke-linecap="round"/>
 <path d="M96 132 l30 18 -30 18 z" fill="#2b2b2b"/>
</svg>`,

disabled_parking: `<svg viewBox="0 0 150 180" role="img" aria-label="Blue sign with a white wheelchair symbol marking accessible parking">
 <title>Disabled parking sign</title>
 <rect x="4" y="4" width="142" height="172" rx="10" fill="#fff" stroke="#2b2b2b" stroke-width="4"/>
 <rect x="20" y="20" width="110" height="140" rx="6" fill="#1461A8"/>
 <g fill="#fff">
  <circle cx="75" cy="62" r="11"/>
  <path d="M75 78 v26 h30 v10 H75 a12 12 0 0 1 -12 -12 v-24 z"/>
  <circle cx="70" cy="128" r="26" fill="none" stroke="#fff" stroke-width="8"/>
  <path d="M70 108 v20 l18 10" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/>
 </g>
</svg>`,

speed_limit_35: `<svg viewBox="0 0 140 180" role="img" aria-label="White rectangular sign reading SPEED LIMIT 35">
 <title>Speed Limit 35 sign</title>
 <rect x="4" y="4" width="132" height="172" rx="8" fill="#fff" stroke="#2b2b2b" stroke-width="5"/>
 <text x="70" y="42" text-anchor="middle" font-family="Overpass,sans-serif" font-weight="700" font-size="19" fill="#2b2b2b">SPEED</text>
 <text x="70" y="70" text-anchor="middle" font-family="Overpass,sans-serif" font-weight="700" font-size="19" fill="#2b2b2b">LIMIT</text>
 <text x="70" y="138" text-anchor="middle" font-family="Overpass,sans-serif" font-weight="800" font-size="64" fill="#2b2b2b">35</text>
</svg>`,

signal_ahead: `<svg viewBox="0 0 180 180" role="img" aria-label="Yellow diamond warning sign showing a traffic signal ahead">
 <title>Signal Ahead sign</title>
 <rect x="35" y="35" width="110" height="110" fill="#F2C230" stroke="#2b2b2b" stroke-width="4" transform="rotate(45 90 90)"/>
 <rect x="76" y="55" width="28" height="70" rx="6" fill="#2b2b2b"/>
 <circle cx="90" cy="70" r="8" fill="#E8493C"/>
 <circle cx="90" cy="90" r="8" fill="#F7C500"/>
 <circle cx="90" cy="110" r="8" fill="#2E8B4F"/>
</svg>`,

lane_reduction: `<svg viewBox="0 0 180 180" role="img" aria-label="Yellow diamond warning sign showing two lanes merging into one">
 <title>Lane Reduction sign</title>
 <rect x="35" y="35" width="110" height="110" fill="#F2C230" stroke="#2b2b2b" stroke-width="4" transform="rotate(45 90 90)"/>
 <g fill="none" stroke="#2b2b2b" stroke-width="9" stroke-linecap="round">
  <path d="M65 55 V95 Q65 118 90 128"/>
  <path d="M115 55 V128"/>
 </g>
 <path d="M90 122 l-14 10 18 6 z" fill="#2b2b2b"/>
</svg>`,

pedestrian_crossing: `<svg viewBox="0 0 180 180" role="img" aria-label="Yellow diamond warning sign showing a pedestrian walking symbol">
 <title>Pedestrian Crossing sign</title>
 <rect x="35" y="35" width="110" height="110" fill="#F2C230" stroke="#2b2b2b" stroke-width="4" transform="rotate(45 90 90)"/>
 <g fill="#2b2b2b">
  <circle cx="90" cy="62" r="10"/>
  <path d="M90 76 l-16 14 6 8 12 -8 4 20 -10 22 9 4 12 -24 10 22 9 -4 -10 -24 4 -20 12 8 6 -8z"/>
 </g>
</svg>`,

school_zone: `<svg viewBox="0 0 180 180" role="img" aria-label="Fluorescent yellow-green pentagon school zone sign showing two children walking">
 <title>School Zone sign</title>
 <polygon points="90,10 168,68 138,165 42,165 12,68" fill="#D6E24A" stroke="#2b2b2b" stroke-width="4"/>
 <g fill="#2b2b2b">
  <circle cx="70" cy="78" r="9"/>
  <path d="M70 90 l-12 12 5 7 9 -7 3 16 -8 18 8 4 9 -19 9 19 8 -4 -8 -18 3 -16 9 7 5 -7z"/>
  <circle cx="108" cy="86" r="9"/>
  <path d="M108 98 l-11 11 5 6 8 -6 3 15 -7 16 7 4 8 -17 8 17 7 -4 -7 -16 3 -15 8 6 5 -6z"/>
 </g>
</svg>`,

slippery_wet: `<svg viewBox="0 0 180 180" role="img" aria-label="Yellow diamond warning sign showing a car skidding, meaning the road is slippery when wet">
 <title>Slippery When Wet sign</title>
 <rect x="35" y="35" width="110" height="110" fill="#F2C230" stroke="#2b2b2b" stroke-width="4" transform="rotate(45 90 90)"/>
 <g fill="#2b2b2b">
  <rect x="58" y="80" width="64" height="26" rx="8" transform="rotate(-10 90 93)"/>
  <circle cx="68" cy="112" r="8" transform="rotate(-10 90 93)"/>
  <circle cx="112" cy="102" r="8" transform="rotate(-10 90 93)"/>
 </g>
 <g stroke="#2b2b2b" stroke-width="5" stroke-linecap="round">
  <line x1="44" y1="128" x2="66" y2="122"/>
  <line x1="44" y1="140" x2="70" y2="132"/>
 </g>
</svg>`,

stop_ahead: `<svg viewBox="0 0 180 180" role="img" aria-label="Yellow diamond warning sign showing a small stop-sign octagon, meaning a stop sign is ahead">
 <title>Stop Ahead sign</title>
 <rect x="35" y="35" width="110" height="110" fill="#F2C230" stroke="#2b2b2b" stroke-width="4" transform="rotate(45 90 90)"/>
 <polygon points="90,58 106,58 122,74 122,90 106,106 90,106 74,90 74,74" fill="#B0281E" stroke="#2b2b2b" stroke-width="3"/>
</svg>`,

divided_hwy_begins: `<svg viewBox="0 0 180 180" role="img" aria-label="Yellow diamond warning sign showing two lanes divided by a median, meaning a divided highway begins">
 <title>Divided Highway Begins sign</title>
 <rect x="35" y="35" width="110" height="110" fill="#F2C230" stroke="#2b2b2b" stroke-width="4" transform="rotate(45 90 90)"/>
 <ellipse cx="90" cy="112" rx="12" ry="30" fill="#2b2b2b"/>
 <g fill="none" stroke="#2b2b2b" stroke-width="9" stroke-linecap="round">
  <path d="M66 138 V96 q0 -18 -14 -26"/>
  <path d="M114 138 V96 q0 -18 14 -26"/>
 </g>
 <g fill="#2b2b2b">
  <path d="M50 66 l-12 14 20 2z"/>
  <path d="M130 66 l12 14 -20 2z"/>
 </g>
</svg>`,

curve_right: `<svg viewBox="0 0 180 180" role="img" aria-label="Yellow diamond warning sign showing an arrow curving to the right, meaning the road curves ahead">
 <title>Curve sign</title>
 <rect x="35" y="35" width="110" height="110" fill="#F2C230" stroke="#2b2b2b" stroke-width="4" transform="rotate(45 90 90)"/>
 <path d="M60 122 V90 q0 -30 30 -30 h20" fill="none" stroke="#2b2b2b" stroke-width="10" stroke-linecap="round"/>
 <path d="M104 48 l26 12 -26 12 z" fill="#2b2b2b"/>
</svg>`,

detour_sign: `<svg viewBox="0 0 220 130" role="img" aria-label="Orange rectangular sign reading DETOUR with an arrow">
 <title>Detour sign</title>
 <rect x="4" y="4" width="212" height="122" rx="8" fill="#E87722"/>
 <rect x="12" y="12" width="196" height="106" rx="5" fill="none" stroke="#2b2b2b" stroke-width="4"/>
 <text x="110" y="62" text-anchor="middle" font-family="Overpass,sans-serif" font-weight="800" font-size="32" fill="#2b2b2b">DETOUR</text>
 <path d="M60 88 h100" stroke="#2b2b2b" stroke-width="8" stroke-linecap="round"/>
 <path d="M150 78 l20 10 -20 10 z" fill="#2b2b2b"/>
</svg>`,

flag_person_reg: `<svg viewBox="0 0 200 200" role="img" aria-label="Orange diamond work-zone sign showing a flag person ahead">
 <title>Flag Person sign</title>
 <rect x="27" y="27" width="146" height="146" fill="#E87722" stroke="#2b2b2b" stroke-width="5" transform="rotate(45 100 100)"/>
 <g fill="#2b2b2b">
  <circle cx="92" cy="72" r="11"/>
  <rect x="84" y="86" width="16" height="42" rx="5"/>
  <rect x="80" y="126" width="9" height="34" rx="4" transform="rotate(12 84 126)"/>
  <rect x="94" y="126" width="9" height="34" rx="4" transform="rotate(-12 98 126)"/>
  <rect x="97" y="88" width="34" height="8" rx="4" transform="rotate(-38 97 92)"/>
  <rect x="120" y="42" width="4" height="34"/>
  <path d="M124 42h26l-7 9 7 9h-26z"/>
 </g>
</svg>`,

rr_round_warning: `<svg viewBox="0 0 180 180" role="img" aria-label="Round yellow warning sign with a black X and the letters RR, meaning a railroad crossing is ahead">
 <title>Railroad Crossing advance warning sign</title>
 <circle cx="90" cy="90" r="80" fill="#F2C230" stroke="#2b2b2b" stroke-width="4"/>
 <g stroke="#2b2b2b" stroke-width="10" stroke-linecap="round">
  <line x1="45" y1="50" x2="135" y2="130"/>
  <line x1="135" y1="50" x2="45" y2="130"/>
 </g>
 <text x="58" y="96" text-anchor="middle" font-family="Overpass,sans-serif" font-weight="800" font-size="30" fill="#2b2b2b">R</text>
 <text x="122" y="96" text-anchor="middle" font-family="Overpass,sans-serif" font-weight="800" font-size="30" fill="#2b2b2b">R</text>
</svg>`,

rr_crossbuck: `<svg viewBox="0 0 220 120" role="img" aria-label="White X-shaped crossbuck sign reading RAILROAD CROSSING, posted at the tracks">
 <title>Railroad Crossbuck sign</title>
 <g stroke="#2b2b2b" stroke-width="3">
  <rect x="4" y="50" width="212" height="20" rx="4" fill="#fff" transform="rotate(-18 110 60)"/>
  <rect x="4" y="50" width="212" height="20" rx="4" fill="#fff" transform="rotate(18 110 60)"/>
 </g>
 <text x="42" y="56" font-family="Overpass,sans-serif" font-weight="800" font-size="13" fill="#2b2b2b" transform="rotate(-18 42 56)">RAILROAD</text>
 <text x="118" y="72" font-family="Overpass,sans-serif" font-weight="800" font-size="13" fill="#2b2b2b" transform="rotate(18 118 72)">CROSSING</text>
</svg>`,

rr_gate: `<svg viewBox="0 0 220 170" role="img" aria-label="Railroad crossing with a lowered gate and flashing red lights beside the crossbuck">
 <title>Railroad gate and flashing lights</title>
 <rect x="10" y="6" width="10" height="150" fill="#2b2b2b"/>
 <circle cx="15" cy="26" r="10" fill="#E8493C"/>
 <circle cx="15" cy="52" r="10" fill="#1a1a1a"/>
 <g stroke="#2b2b2b" stroke-width="3">
  <rect x="-30" y="66" width="180" height="16" rx="3" fill="#fff" transform="rotate(-16 60 74)"/>
  <rect x="-30" y="66" width="180" height="16" rx="3" fill="#fff" transform="rotate(16 60 74)"/>
 </g>
 <g fill="#E87722">
  <rect x="24" y="110" width="170" height="18" rx="3" transform="rotate(-4 110 119)"/>
 </g>
 <g fill="#fff">
  <rect x="46" y="107" width="18" height="24" transform="rotate(-4 55 119)"/>
  <rect x="96" y="105" width="18" height="24" transform="rotate(-4 105 117)"/>
  <rect x="146" y="103" width="18" height="24" transform="rotate(-4 155 115)"/>
 </g>
</svg>`,

};
