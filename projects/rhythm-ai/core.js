(function(root){
'use strict';
const median = xs => {const a=[...xs].sort((a,b)=>a-b);return a.length%2?a[(a.length-1)/2]:(a[a.length/2-1]+a[a.length/2])/2;};
function recommend(history, energy, arm){
 if(arm==='fixed') return {minutes:50,reason:'Qat’iy usul: har 50 daqiqada.',samples:0};
 const past=history.filter(x=>x.type==='break'&&Number.isFinite(x.workMinutes)&&x.workMinutes>=15&&x.workMinutes<=120).slice(-10).map(x=>x.workMinutes);
 const base=past.length>=3?median(past):50;
 const minutes=Math.round(Math.max(25,Math.min(75,base+(energy<=2?-10:0))));
 return {minutes, samples:past.length,reason:(past.length>=3?'Oxirgi tanaffuslaringiz medianasi':'Ma’lumot kam: boshlang‘ich 50 daqiqa')+(energy<=2?' − past energiya uchun 10 daqiqa.':'.')};
}
function summary(events,arm){const shown=events.filter(x=>x.type==='prompt'&&x.arm===arm);const answers=events.filter(x=>x.type==='response'&&shown.some(p=>p.id===x.promptId));return {shown:shown.length,accepted:answers.filter(x=>x.choice==='accept').length,declined:answers.filter(x=>x.choice==='decline').length,unanswered:shown.length-answers.length};}
const api={recommend,summary};if(typeof module!=='undefined')module.exports=api;else root.Rhythm=api;
})(typeof globalThis!=='undefined'?globalThis:this);
