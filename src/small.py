import json, sys
exec(open('data.py').read())
mode=sys.argv[1]  # 'card' = 5x3 pages, 'sheet' = letter with 3 per page
css='''
@page { size: %s; margin: 0 }
* { box-sizing: border-box; margin: 0; padding: 0 }
body { font-family: 'Inter', sans-serif; color: #0b1b33; -webkit-print-color-adjust: exact; print-color-adjust: exact }
.sheet { width: 8.5in; height: 11in; page-break-after: always; padding: .5in 1.75in; display: flex; flex-direction: column }
.sheet .card { border: 1px dashed #9aa8b8; margin-top: -1px }
.card { position: relative; width: 5in; height: 3in; padding: .16in .2in .3in; overflow: hidden; page-break-after: always }
.sheet .card { page-break-after: auto }
.head { display: flex; align-items: center; gap: 7px; margin-bottom: 2px }
.num { background: #0b1b33; color: #3ee6b0; font-weight: 800; font-size: 11px; min-width: 20px; height: 20px; padding: 0 4px; border-radius: 5px; display: grid; place-items: center }
.kick { font-family: 'JetBrains Mono', monospace; font-size: 8.5px; letter-spacing: .12em; color: #0f8a62; font-weight: 700 }
h2 { font-family: 'Inter Display','Inter',sans-serif; font-weight: 800; font-size: 15.5px; line-height: 1.1; margin: 2px 0 4px; letter-spacing: -.01em }
.body p { font-size: 10px; line-height: 1.32; margin: 3px 0 }
.body ol { font-size: 10px; line-height: 1.32; margin: 3px 0 3px 14px }
li { margin: 1px 0 }
code { font-family: 'JetBrains Mono', monospace; font-size: 9px; background: #eef2f6; padding: 0 2px; border-radius: 3px }
pre { font-family: 'JetBrains Mono', monospace; font-size: 8.9px; line-height: 1.38; background: #0b1b33; color: #e9f7f1; padding: 5px 7px; border-radius: 5px; margin: 3px 0; white-space: pre-wrap; border-left: 3px solid #3ee6b0 }
.warn, .ok { font-size: 9.6px; line-height: 1.3; padding: 3px 7px; border-radius: 4px; margin: 4px 0; font-weight: 600 }
.warn { background: #fff4dc; border-left: 3px solid #e0a020 }
.ok { background: #e3f8ef; border-left: 3px solid #1fb889 }
table { width: 100%%; border-collapse: collapse; font-size: 9.4px; line-height: 1.3; margin: 3px 0 }
th { text-align: left; vertical-align: top; padding: 3px 6px 3px 0; width: 30%%; font-weight: 700; border-top: 1px solid #d6dde6 }
td { vertical-align: top; padding: 3px 0; border-top: 1px solid #d6dde6 }
.foot { position: absolute; left: .2in; right: .2in; bottom: .1in; font-size: 7px; color: #7b8ba0; border-top: 1px solid #d6dde6; padding-top: 3px; display: flex; justify-content: space-between }
''' % ('5in 3in' if mode=='card' else '8.5in 11in')
js='''
const D=%s, MODE=%s;
const root=document.getElementById('root');
function mk(c,cont){const el=document.createElement('div');el.className='card';
 el.innerHTML=`<div class="head"><span class="num"></span><span class="kick">${c.kick}${cont?' · CONTINUED':''}</span></div><h2>${c.title}</h2><div class="body"></div><div class="foot"><span>Private Travel Router · Pocket Cards</span><span>Bros Who Know Stuff</span></div>`;return el}
function over(el){const f=el.querySelector('.foot').getBoundingClientRect().top;const b=el.querySelector('.body');const last=b.lastElementChild;return last && last.getBoundingClientRect().bottom>f-3}
const cards=[]; // {el,id}
for(const c of D){let el=mk(c,false);root.appendChild(el);let body=el.querySelector('.body');cards.push({el,id:c.id});
 const queue=[...c.blocks];
 while(queue.length){const h=queue.shift();const tmp=document.createElement('div');tmp.innerHTML=h;let node=tmp.firstElementChild;body.appendChild(node);
  if(over(el)){
    // try splitting a list/table by items
    if((node.tagName==='OL'||node.tagName==='TABLE')){const items=[...node.querySelectorAll(node.tagName==='OL'?'li':'tr')];
      const rest=[];while(over(el)&&items.length>1){const it=items.pop();rest.unshift(it.outerHTML);it.remove()}
      if(rest.length){const start=node.tagName==='OL'?(items.length+1+(+node.getAttribute('start')||1)-1):0;
        queue.unshift(node.tagName==='OL'?`<ol start="${start}">${rest.join('')}</ol>`:`<table>${rest.join('')}</table>`)}
    }
    if(over(el)){node.remove();if(body.children.length===0){body.appendChild(node);console.log('TOO BIG '+c.id)} else queue.unshift(h.startsWith('<ol')||h.startsWith('<table')?node.outerHTML:h);}
    if(queue.length){el=mk(c,true);root.appendChild(el);body=el.querySelector('.body');cards.push({el,id:c.id})}
  }}
}
const first={};cards.forEach((c,i)=>{if(!(c.id in first))first[c.id]=i+1;c.el.querySelector('.num').textContent=i+1});
for(const c of cards){c.el.innerHTML=c.el.innerHTML.replace(/\\{(\\w+)\\}/g,(m,k)=>first[k]||m)}
if(MODE==='sheet'){const els=cards.map(c=>c.el);root.innerHTML='';for(let i=0;i<els.length;i+=3){const s=document.createElement('div');s.className='sheet';els.slice(i,i+3).forEach(e=>s.appendChild(e));root.appendChild(s)}}
const bad=[...document.querySelectorAll('.card')].filter(over).length;
document.title=cards.length+' cards, overflow '+bad;
''' % (json.dumps(out), json.dumps(mode))
open(f'small-{mode}.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div id="root"></div><script>{js}</script></body></html>')
