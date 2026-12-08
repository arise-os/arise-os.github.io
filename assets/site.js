"use strict";
(()=>{
 const root=document.documentElement,theme=document.getElementById("theme"),menu=document.getElementById("menu"),nav=document.getElementById("nav"),en=root.lang==="en";
 if(!theme||!menu||!nav)return;
 let current="green";try{if(localStorage.getItem("arise-theme")==="violet")current="violet"}catch{}
 function setTheme(value){current=value;root.dataset.theme=value;theme.setAttribute("aria-pressed",String(value==="violet"));for(const image of document.querySelectorAll("img.themed")){const src=image.dataset[value];if(src&&image.getAttribute("src")!==src)image.setAttribute("src",src)}const icon=document.querySelector('link[rel="icon"]');if(icon)icon.href=icon.href.replace(/mark-(green|violet)\.png$/,"mark-"+value+".png");try{localStorage.setItem("arise-theme",value)}catch{}}
 function setMenu(open,focus=false){menu.setAttribute("aria-expanded",String(open));menu.setAttribute("aria-label",en?(open?"Close menu":"Open menu"):(open?"Fechar menu":"Abrir menu"));nav.classList.toggle("open",open);if(focus)menu.focus()}
 setTheme(current);setMenu(false);root.classList.add("js");
 theme.addEventListener("click",()=>setTheme(current==="green"?"violet":"green"));
 menu.addEventListener("click",()=>setMenu(menu.getAttribute("aria-expanded")!=="true"));
 nav.addEventListener("click",e=>{if(e.target.closest("a")){setMenu(false)}});
 document.addEventListener("keydown",e=>{if(e.key==="Escape"&&menu.getAttribute("aria-expanded")==="true")setMenu(false,true)});
 document.addEventListener("click",e=>{if(menu.getAttribute("aria-expanded")==="true"&&!nav.contains(e.target)&&!menu.contains(e.target))setMenu(false)});
 window.addEventListener("resize",()=>{if(window.innerWidth>850)setMenu(false)});
 const language=document.querySelector("a.language");language?.addEventListener("click",()=>{if(location.hash&&/^#[a-z0-9-]+$/i.test(location.hash))language.hash=location.hash;else language.hash=""});
})();
