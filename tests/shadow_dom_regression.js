// Web-component forms (SmartRecruiters' spl-input, Dec 2026): controls live in open shadow roots. Snapply must
// look inside them when it finds fields, file inputs and questions, and the live check must count them.
// Full browser check: tests/fixtures/shadow_form.html via scripts/e2e/run.sh --urls (all 6 fields filled, CV attached).
const assert=require('assert');const fs=require('fs');const X=f=>fs.readFileSync(__dirname+'/../extension/'+f,'utf8');
const manifest=JSON.parse(X('manifest.json'));
const iso=manifest.content_scripts.find(c=>c.js.includes('content.js')).js;
assert.ok(iso.indexOf('deep_dom.js')===0,'deep_dom.js loads before the other content scripts');
assert.ok(/semanticElements\(\)\{return window\.SnapplyDeep\.all\('input,select,textarea'\)/.test(X('content.js')),'fields are found inside shadow roots');
assert.ok(!/document\.querySelectorAll\('input\[type="file"\]'\)/.test(X('content.js')),'file inputs are found inside shadow roots');
assert.ok(/SnapplyDeep\.all\('input\[type="radio"\]'\)/.test(X('page_questions.js')),'radio questions are found inside shadow roots');
assert.ok(/e\.shadowRoot/.test(fs.readFileSync(__dirname+'/../scripts/e2e/live.mjs','utf8')),'the live check counts shadow-root fields');
// The helper itself, on a tiny fake DOM: one light input, one inside a shadow root.
const inner={querySelectorAll:s=>s==='*'?[]:[{id:'deep'}]};
const host={id:'host',shadowRoot:inner};
const doc={querySelectorAll:s=>s==='*'?[host]:[{id:'light'}]};
global.window={};global.document=doc;eval(X('deep_dom.js'));
assert.deepStrictEqual(window.SnapplyDeep.all('input').map(e=>e.id),['light','deep']);
// Place-suggestion location boxes (Greenhouse "Location (City)", Ashby "What is your location?") get the CV's city.
const resolver=X('option_resolver.js'),popup=X('popup.js');
assert.ok(/memory\.location_city=\{value:city/.test(popup),'the CV city is offered to location boxes');
assert.ok(/function resolveLocationInput/.test(resolver)&&/first\(o\)===want/.test(resolver),'a suggestion is picked only when its first part is exactly the city');
assert.ok(/employer\|company\|office\|preferred\|work location\|job location\|relocat/.test(resolver),'job, office and relocation location questions are not answered with the home city');
console.log('shadow DOM regression passed');
