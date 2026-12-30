window.__scroller=()=>{let sc=document.querySelector('[role=group]'); while(sc&&!(sc.scrollHeight>sc.clientHeight+10&&getComputedStyle(sc).overflowY!=='visible')) sc=sc.parentElement; return sc;};
window.__tiles=()=>{const root=window.__scroller()||document; let ts=[...root.querySelectorAll('flow-grid-tile-container')]; if(!ts.length) ts=[...root.querySelectorAll('[role=group]')]; return ts.filter(t=>t.querySelector('img'));};
window.__isUpload=t=>{const s=t.textContent||''; return /\.(jpe?g|png|webp|gif|heic)\b/i.test(s)&&!s.includes('redo');};
window.__trashUploads=async(max=10)=>{
 const sleep=ms=>new Promise(r=>setTimeout(r,ms)); const done=[];
 for(let n=0;n<max;n++){
  const t=window.__tiles().find(window.__isUpload); if(!t){done.push('none-left');break;}
  t.scrollIntoView({block:'center'}); await sleep(300);
  const r=t.getBoundingClientRect();
  t.dispatchEvent(new MouseEvent('contextmenu',{bubbles:true,cancelable:true,clientX:r.x+r.width/2,clientY:r.y+r.height/2,button:2}));
  let mi=null; for(let w=0;w<20&&!mi;w++){await sleep(100); mi=[...document.querySelectorAll('[role=menuitem]')].reverse().find(m=>m.innerText.includes('Papierkorb'));}
  if(!mi){done.push('nomenu');break;}
  mi.click(); await sleep(900); done.push('ok');
 }
 const ts=window.__tiles(); return JSON.stringify({run:done.join(' '), total:ts.length, uploadsLeft:ts.filter(window.__isUpload).length, generated:ts.filter(t=>!window.__isUpload(t)).length});
};
'helpers';
