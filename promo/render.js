const {chromium}=require('playwright');
(async()=>{
 const mode=process.argv[2];
 const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+require('path').join(__dirname,'short.html')); await p.evaluate(()=>document.fonts.ready);
 if(mode==='stills'){
  for(const t of [3.5,7.5,12.5,19.5,23.8,28]){await p.evaluate(t=>render(t),t);await p.screenshot({path:`/tmp/still_${t}.jpg`,type:'jpeg',quality:80});}
 } else {
  const fps=30,dur=+mode; const fs=require('fs');
  for(let i=0;i<fps*dur;i++){await p.evaluate(t=>render(t),i/fps);await p.screenshot({path:`/tmp/frames/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
 }
 await b.close();})();
