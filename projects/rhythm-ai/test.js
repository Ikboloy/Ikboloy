const {test}=require('node:test');const assert=require('node:assert/strict');const {recommend,summary}=require('./core');
test('fixed condition ignores energy and past',()=>assert.equal(recommend([],1,'fixed').minutes,50));
test('cold start and low energy adjustment',()=>{assert.equal(recommend([],3,'adaptive').minutes,50);assert.equal(recommend([],1,'adaptive').minutes,40);});
test('personalization uses valid completed breaks only',()=>{const h=[30,40,50,900].map(workMinutes=>({type:'break',workMinutes}));h.push({type:'end',workMinutes:90});assert.equal(recommend(h,3,'adaptive').minutes,40);});
test('bounds prevent extreme timing',()=>{assert.equal(recommend(Array(3).fill({type:'break',workMinutes:15}),1,'adaptive').minutes,25);assert.equal(recommend(Array(3).fill({type:'break',workMinutes:120}),5,'adaptive').minutes,75);});
test('unanswered prompts stay in denominator',()=>{assert.deepEqual(summary([{id:'p',type:'prompt',arm:'fixed'}],'fixed'),{shown:1,accepted:0,declined:0,unanswered:1});});
test('responses attributed by prompt, not other condition',()=>{assert.equal(summary([{id:'p',type:'prompt',arm:'fixed'},{type:'response',promptId:'p',choice:'accept'}],'fixed').accepted,1);assert.equal(summary([{id:'p',type:'prompt',arm:'adaptive'},{type:'response',promptId:'p',choice:'accept'}],'fixed').accepted,0);});
