// Personaje Zoquete. Devuelve SVG centrado en (0,0); cabeza de unos 470x480.
const INK='#25100A';
let _id=0;
function zoquete(o={}){
  const {lid=.45,lidR=lid,px=0,py=0,brow=0,browL=brow,browR=brow,mouth='smirk',open=.5,leaf=0,sweat=0,blush=1,arms=null,armL=[-60,150],armR=[60,150],hand='none'}=o;
  const u='z'+(_id++);
  const eye=(cx,l,k)=>{const r=74,y=-52;const ly=y-r+2*r*l;return `
   <clipPath id="${u}e${k}"><circle cx="${cx}" cy="${y}" r="${r}"/></clipPath>
   <circle cx="${cx}" cy="${y}" r="${r}" fill="#fff"/>
   <g clip-path="url(#${u}e${k})">
     <path d="M${cx-r} ${y+30}q${r} 60 ${2*r} 0v60h${-2*r}z" fill="#CFE0F5"/>
     <circle cx="${cx+px*30}" cy="${y+12+py*28}" r="35" fill="${INK}"/>
     <circle cx="${cx+px*30+12}" cy="${y-2+py*28}" r="12" fill="#fff"/><circle cx="${cx+px*30-12}" cy="${y+26+py*28}" r="6" fill="#fff" opacity=".8"/>
     <rect x="${cx-r-5}" y="${y-r-10}" width="${2*r+10}" height="${Math.max(0,ly-(y-r)+10)}" fill="#C8651B"/>
     <rect x="${cx-r-5}" y="${ly-9}" width="${2*r+10}" height="${l>0.02?13:0}" fill="${INK}"/>
   </g><circle cx="${cx}" cy="${y}" r="${r}" fill="none" stroke="${INK}" stroke-width="13"/>`};
  const br=(cx,a,s)=>`<g transform="translate(${cx} ${-140-Math.max(0,a*s)*.4}) rotate(${a})"><path d="M-82 14Q-88-16-60-22L-34-30-22-22 4-34 20-26 58-30Q88-20 80 12L52 20 34 14 8 22-12 16-46 24Z" fill="#5A2A12" stroke="${INK}" stroke-width="11" stroke-linejoin="round"/><path d="M-56-4 -20-8M4-10 48-12" stroke="#8A4A22" stroke-width="7" stroke-linecap="round"/></g>`;
  const M={
   smirk:`<path d="M-96 104Q-10 140 104 74" fill="none" stroke="${INK}" stroke-width="17" stroke-linecap="round"/><path d="M88 58q28 6 26 32" fill="none" stroke="${INK}" stroke-width="13" stroke-linecap="round"/><path d="M12 119l42-14 5 32q-20 15-39 6z" fill="#fff" stroke="${INK}" stroke-width="10" stroke-linejoin="round"/>`,
   flat:`<path d="M-80 118Q0 104 84 116" fill="none" stroke="${INK}" stroke-width="17" stroke-linecap="round"/>`,
   sad:`<path d="M-70 142Q0 84 76 138" fill="none" stroke="${INK}" stroke-width="17" stroke-linecap="round"/>`,
   talk:(()=>{const h=20+open*78;return `<clipPath id="${u}m"><path d="M-88 88Q0 ${70} 94 82Q104 ${88+h} 4 ${98+h}Q-92 ${92+h}-88 88Z"/></clipPath><g clip-path="url(#${u}m)"><rect x="-110" y="50" width="230" height="170" fill="#6B1020"/><ellipse cx="10" cy="${108+h}" rx="62" ry="40" fill="#FF5E6C"/><rect x="-30" y="62" width="70" height="${22+open*20}" rx="9" fill="#fff"/></g><path d="M-88 88Q0 ${70} 94 82Q104 ${88+h} 4 ${98+h}Q-92 ${92+h}-88 88Z" fill="none" stroke="${INK}" stroke-width="14" stroke-linejoin="round"/>`})(),
   laugh:`<clipPath id="${u}m"><path d="M-112 66Q0 96 120 56Q118 184 6 190Q-104 186-112 66Z"/></clipPath><g clip-path="url(#${u}m)"><rect x="-130" y="40" width="270" height="170" fill="#6B1020"/><ellipse cx="10" cy="186" rx="80" ry="46" fill="#FF5E6C"/><path d="M-120 50H130V92Q0 122-120 98z" fill="#fff"/><path d="M-36 60v52M34 60v52" stroke="#CFE0F5" stroke-width="7"/></g><path d="M-112 66Q0 96 120 56Q118 184 6 190Q-104 186-112 66Z" fill="none" stroke="${INK}" stroke-width="15" stroke-linejoin="round"/>`,
   o:`<ellipse cx="6" cy="124" rx="${28+open*14}" ry="${30+open*24}" fill="#6B1020" stroke="${INK}" stroke-width="14"/>`}[mouth];
  const lf=(s)=>`<path d="M0 0C${s*20}-62 ${s*92}-84 ${s*142}-54 ${s*120}-2 ${s*60} 24 0 0Z" fill="url(#${u}l)" stroke="${INK}" stroke-width="12" stroke-linejoin="round"/><path d="M${s*14}-6Q${s*60}-36 ${s*112}-44" fill="none" stroke="#3E8E12" stroke-width="7" stroke-linecap="round"/>`;
  const limb=(x,y,to,f)=>`<path d="M${x} ${y}Q${x+to[0]*.2+f*50} ${y+to[1]*.65} ${x+to[0]} ${y+to[1]}" fill="none" stroke="${INK}" stroke-width="38" stroke-linecap="round"/><path d="M${x} ${y}Q${x+to[0]*.2+f*50} ${y+to[1]*.65} ${x+to[0]} ${y+to[1]}" fill="none" stroke="#C8651B" stroke-width="16" stroke-linecap="round"/><circle cx="${x+to[0]}" cy="${y+to[1]}" r="36" fill="#fff" stroke="${INK}" stroke-width="12"/>`;
  const legs=arms?`<g><path d="M-80 215v88M80 215v88" stroke="${INK}" stroke-width="38" stroke-linecap="round"/><path d="M-80 215v88M80 215v88" stroke="#C8651B" stroke-width="16"/><path d="M-150 336q0-46 54-46h42v46z M60 336v-46h40q56 0 56 46z" fill="#E23B2E" stroke="${INK}" stroke-width="12" stroke-linejoin="round"/></g>`:'';
  return `<defs>
   <linearGradient id="${u}f" x1="0" y1="0" x2=".5" y2="1"><stop offset="0" stop-color="#FFC268"/><stop offset=".5" stop-color="#F59A38"/><stop offset="1" stop-color="#DB7420"/></linearGradient>
   <linearGradient id="${u}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B9591A"/><stop offset="1" stop-color="#8B3B0F"/></linearGradient>
   <linearGradient id="${u}t" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFE3AE"/><stop offset="1" stop-color="#FFD08A"/></linearGradient>
   <linearGradient id="${u}l" x1="0" y1="1" x2=".3" y2="0"><stop offset="0" stop-color="#5DBB1E"/><stop offset="1" stop-color="#B6F03C"/></linearGradient>
   <clipPath id="${u}c"><rect x="-210" y="-200" width="420" height="425" rx="44"/></clipPath>
   <clipPath id="${u}tc"><path d="M-196-196L-128-266H262L200-196Z"/></clipPath></defs>
  ${legs}
  ${arms?limb(-200,70,armL,-1):''}
  <g transform="translate(40 -238) rotate(${leaf})"><path d="M0 14Q-8-30 2-62" fill="none" stroke="${INK}" stroke-width="30" stroke-linecap="round"/><path d="M0 14Q-8-30 2-62" fill="none" stroke="#5DBB1E" stroke-width="12" stroke-linecap="round"/><g transform="translate(2 -62)"><g transform="rotate(${leaf*.8})">${lf(1)}</g><g transform="scale(.74) rotate(${-leaf*.8+8})">${lf(-1)}</g></g></g>
  <path d="M-200-186L-134-262Q-126-270-114-270H252Q276-270 276-246V150Q276 162 268 172L204 214Z" fill="url(#${u}s)" stroke="${INK}" stroke-width="17" stroke-linejoin="round"/>
  <g clip-path="url(#${u}tc)"><rect x="-210" y="-280" width="490" height="90" fill="url(#${u}t)"/><g fill="none" stroke="#D98B3C" stroke-width="7"><ellipse cx="36" cy="-232" rx="36" ry="7"/><ellipse cx="36" cy="-232" rx="86" ry="17"/><ellipse cx="36" cy="-232" rx="146" ry="29"/><ellipse cx="36" cy="-232" rx="212" ry="42"/></g></g>
  <ellipse cx="40" cy="-228" rx="26" ry="7" fill="${INK}" opacity=".55"/><path d="M40-226Q36-240 40-254" stroke="#5DBB1E" stroke-width="12" stroke-linecap="round" fill="none"/>
  <g stroke="#6E2C0A" stroke-width="7" stroke-linecap="round" fill="none"><path d="M236-190V-60M254-130V60M234 0V130M254 100V140"/></g>
  <rect x="-210" y="-200" width="420" height="425" rx="44" fill="url(#${u}f)"/>
  <g clip-path="url(#${u}c)"><g fill="none" stroke="#C9691C" stroke-width="8" stroke-linecap="round" opacity=".75"><path d="M-176-210Q-150-60-182 40T-170 230M-140 60Q-150 150-128 232M172-206Q150-130 176-60T168 60M186 120Q160 160 180 232M-60 176Q-40 200-52 232M70 196Q60 214 72 232"/><ellipse cx="150" cy="150" rx="22" ry="30"/><ellipse cx="150" cy="150" rx="7" ry="11" fill="#A84E12"/></g>
   <path d="M-210-200H210V-176Q0-196-184-168Q-196 0-186 225H-210Z" fill="#FFE2A6" opacity=".75"/><path d="M-210 225V196Q0 214 186 190Q196 60 192-200H210V225Z" fill="#A84E12" opacity=".5"/></g>
  <rect x="-210" y="-200" width="420" height="425" rx="44" fill="none" stroke="${INK}" stroke-width="18"/>
  ${blush?`<ellipse cx="-150" cy="62" rx="34" ry="20" fill="#FF6A3D" opacity=".55"/><ellipse cx="160" cy="56" rx="30" ry="20" fill="#FF6A3D" opacity=".55"/>`:''}
  ${eye(-86,lid,'a')}${eye(86,lidR,'b')}
  <path d="M-20 22Q-24-12 6-12Q36-12 32 22Q28 44 6 44Q-16 44-20 22Z" fill="#E07B22" stroke="${INK}" stroke-width="11"/><path d="M-6 8q4-10 14-8" stroke="#FFD796" stroke-width="8" stroke-linecap="round" fill="none"/>
  ${br(-88,browL,1)}${br(88,-browR,-1)}
  ${mouth==='talk'||mouth==='laugh'?M:M}
  ${sweat?`<path d="M-176-${130-sweat*40}q-30 46 0 56q30-10 0-56z" fill="#8FE0FF" stroke="${INK}" stroke-width="9" stroke-linejoin="round"/>`:''}
  ${arms?limb(196,70,armR,1):''}`;
}
if(typeof module!=='undefined')module.exports={zoquete,INK};
