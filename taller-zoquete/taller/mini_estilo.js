// Estilo de miniatura: de dia, colores vivos, una cara enorme en el centro, vecinos a los lados y volumen de muñeco.
// Se pega al final de una escena3d.js que ya tenga zq, CARA, pinta y act2.
const FILTRO=`<filter id="vol" x="-25%" y="-25%" width="150%" height="150%" color-interpolation-filters="sRGB">
<feColorMatrix in="SourceGraphic" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 2.2 2.2 2.2 0 -.72" result="m0"/><feGaussianBlur in="m0" stdDeviation="17" result="m1"/><feGaussianBlur in="m0" stdDeviation="5" result="m2"/><feComposite in="m1" in2="m2" operator="arithmetic" k2=".72" k3=".28" result="alt"/>
<feDiffuseLighting in="alt" surfaceScale="30" diffuseConstant="1.18" lighting-color="#FFF6E6" result="dif"><feDistantLight azimuth="236" elevation="56"/></feDiffuseLighting>
<feComposite in="SourceGraphic" in2="dif" operator="arithmetic" k1="1.12" k2=".04" result="col"/>
<feSpecularLighting in="alt" surfaceScale="26" specularConstant=".62" specularExponent="22" lighting-color="#fff" result="sp0"><feDistantLight azimuth="232" elevation="50"/></feSpecularLighting><feComposite in="sp0" in2="SourceAlpha" operator="in" result="sp"/>
<feComposite in="col" in2="sp" operator="arithmetic" k2="1" k3=".5" result="luz"/>
<feMorphology in="SourceAlpha" operator="dilate" radius="6" result="g0"/><feFlood flood-color="#120603"/><feComposite in2="g0" operator="in" result="borde"/>
<feGaussianBlur in="g0" stdDeviation="16" result="s0"/><feOffset in="s0" dx="10" dy="16" result="s1"/><feFlood flood-color="#1A0A20" flood-opacity=".55"/><feComposite in2="s1" operator="in" result="som"/>
<feMerge><feMergeNode in="som"/><feMergeNode in="borde"/><feMergeNode in="luz"/></feMerge></filter>`;
const TM=(s,x,y,z)=>`<g transform="translate(${x} ${y})" font-family="B" font-size="${z}" text-anchor="middle"><text y="${z*.07}" fill="#000" stroke="#000" stroke-width="${z*.27}" stroke-linejoin="round" opacity=".55">${s.replace(/fill="[^"]*"/g,'')}</text><text fill="#fff" stroke="#000" stroke-width="${z*.24}" stroke-linejoin="round" paint-order="stroke">${s}</text></g>`;
// cara de susto: pupilas pequeñas, cejas de miedo y boca abierta con dientes y lengua
CARA.grito=()=>`<clipPath id="gri"><path d="M6 64C96 64 112 214 6 216-100 214-84 64 6 64Z"/></clipPath><path d="M6 64C96 64 112 214 6 216-100 214-84 64 6 64Z" fill="#7A0F1E"/><g clip-path="url(#gri)"><rect x="-90" y="50" width="200" height="46" fill="#fff"/><ellipse cx="8" cy="216" rx="58" ry="40" fill="#FF5E6C"/></g><path d="M6 64C96 64 112 214 6 216-100 214-84 64 6 64Z" fill="none" ${st(15)}/>`;
CARA.bigotin=()=>`<g transform="translate(0 -26) scale(1 .8)">${CARA.bigote()}</g>`;
const susto=(q,r=21)=>zq(q).replace(/r="35" fill/g,`r="${r}" fill`).replace(/r="12" fill="#fff"/g,`r="${r*.34}" fill="#fff"`).replace(/<circle cx="[^"]*" cy="[^"]*" r="6" fill="#fff"\/>/g,'');
const pon=(svg,x,y,s,r=0)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})"><g filter="url(#vol)">${svg}</g></g>`;
