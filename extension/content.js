const FIELD_RULES=[
 // "First and last name" must not be read as "last name".
 {key:'full_name',re:/first\s*(?:and|&|\+)\s*last\s*names?|^(?:applicant|candidate)'?s?\s+(?:full\s+)?name\b/i},
 {key:'headline',re:/^headline\b|^professional\s+headline\b/i},{key:'application_source',re:/how did you (?:first )?hear about (?:us|this (?:position|role|job|vacancy|opportunity)|the (?:position|role|job|vacancy))|how did you hear\b|application source|source of application|where (?:did )?you (?:hear|heard|see|saw|find|found)\b|where .*heard about/i},{key:'first_name',re:/^known as\b|preferred (?:first )?name/i},{key:'first_name',re:/first\s*name|forename|given\s*name/i},{key:'last_name',re:/last\s*name|surname|family\s*name/i},
 {key:'full_name',re:/^(?:(?:full|legal|your)\s*){1,2}name\b|^name\s*[✱*]?$/i},{key:'linkedin',re:/linked\s*in/i},{key:'github',re:/git\s*hub/i},{key:'website',re:/portfolio|personal\s*(?:web)?site|^(?:other\s+)?website|blog\b/i},{key:'location',re:/^(?!.*\b(?:city|town)\b)(?:.*current\s+location|location\b)|where\s+are\s+you\s+(?:currently\s+)?(?:based|located)|city\s*,\s*country/i},{key:'email',re:/e-?mail/i},{key:'phone_country_code',re:/country\s+phone\s+code/i},{key:'country',re:/^country(?:\s*code)?$/i},{key:'phone_device_type',re:/phone\s+device\s+type/i},{key:'phone_extension',re:/phone\s+extension/i},{key:'phone',re:/^(?!.*extension)(?!.*device).*?(?:phone\s*number|mobile(?:\s*number)?|telephone(?:\s*number)?|phone)$|^(?:preferred\s+|main\s+)?contact\s*(?:tel(?:ephone)?\s*)?(?:number|no\.?)$|^(?:mobile|tel|telephone|phone)(?:\s*(?:no\.?|number))?(?:\s*\(mobile\))?$/i},{key:'resume',re:/resume|cv|curriculum vitae/i},{key:'title',re:/^title(?:\s*\*)?|honou?rific|salutation/i},{key:'address',re:/address\s*(line)?\s*1|street\s*address/i},{key:'address_line2',re:/address\s*(line)?\s*2/i},{key:'address_line3',re:/address\s*(line)?\s*3/i},{key:'address_full',re:/^(?:(?:home|postal|current|residential|full|your|permanent)\s+)?address(?:\s*\([^)]*\))?$/i},
 {key:'region',re:/^region\b|^county\b/i},{key:'city',re:/\bcity\b|\btown\b/i},{key:'postcode',re:/post\s*code|postal\s*code/i},{key:'right_to_work',re:/right\s+to\s+work|work\s+authori[sz]ation/i},
 {key:'sponsorship',re:/sponsor|sponsorship|visa sponsorship/i},{key:'notice_period',re:/notice\s+period|available\s+to\s+start|when\s+(?:can|could|would)\s+you\s+start|earliest\s+start|availability\s+to\s+start/i},{key:'salary_expectation',re:/salary|compensation|pay expectation/i},
 {key:'supporting_statement',re:/supporting\s+statement|personal\s+statement|why.*role|why.*apply|why.*work|why.*company|motivation|suitability|relevant experience/i},
 {key:'recent_nhs_experience',re:/recent\s+nhs\s+experience|nhs\s+experience/i},{key:'employer',re:/employer|company|organisation|organization/i},{key:'job_title',re:/job\s*title|\bposition\b|\brole\b/i},
 {key:'start_date',re:/start\s*date|date\s*from|from\s*date/i},{key:'end_date',re:/end\s*date|date\s*to|to\s*date/i},
 {key:'education',re:/university|college|institution|education/i},{key:'qualification',re:/\bdegree\b|qualification/i}
];
function visible(el){const s=getComputedStyle(el);return s.display!=='none'&&s.visibility!=='hidden'&&el.offsetParent!==null}
function structuralHelper(el){if(el.matches('.select2-focusser,.select2-input,.select2-offscreen'))return true;return !!(window.JobCopilotGreenhouse?.isGreenhouse?.()&&window.JobCopilotGreenhouse?.isReactSelectHelper?.(el))}
function semanticElements(){return window.SnapplyDeep.all('input,select,textarea').filter(visible).filter(el=>!el.disabled&&!structuralHelper(el))}
// The caption of the question a control sits in, for forms whose labels are not linked to the
// control (Lever custom questions, many hand-built forms): nearest question container's label text.
// A container holding several separate questions (often the whole form) has no single caption.
function manyQuestions(box){const keys=new Set();for(const c of box.querySelectorAll('input:not([type=hidden]),select,textarea')){keys.add((c.type==='radio'||c.type==='checkbox')&&c.name?'g:'+c.name:c);if(keys.size>3)return true}return false}
function containerLabel(el){
  const tidy=s=>String(s||'').replace(/\s+/g,' ').replace(/\s*[✱*]\s*$/,'').replace(/\(required\)/i,'').trim();
  for(const sel of ['.application-question','[data-qa*="question"]','fieldset','[role="group"]','[role="radiogroup"]','.form-group','.field','[class*="question"]','[class*="field"]']){
    const box=el.closest(sel);if(!box)continue;
    if(manyQuestions(box))continue;
    for(const c of box.querySelectorAll('.application-label .text,.application-label,legend,label,[class*="label"],[class*="title"],h3,h4,h5')){
      if(c.contains(el)||c.querySelector('input,select,textarea'))continue;
      const t=tidy(c.innerText||c.textContent);if(t&&t.length<=300)return t;
    }
  }
  return '';
}
// Hint text such as "Type here..." or "hello@example.com" is not part of a field's label when a real label exists.
const GENERIC_PLACEHOLDER=/^(?:type|enter|start typing|select|choose|search|please|e\.?g\.?|example|your answer)\b|(?:\.\.\.|…)$|@|^https?:/i;
function textFor(el){const direct=[];if(el.id){const l=document.querySelector(`label[for="${CSS.escape(el.id)}"]`);if(l)direct.push(l.innerText)}const wrapped=el.closest('label');if(wrapped)direct.push(wrapped.innerText);const lb=el.getAttribute('aria-labelledby');if(lb)lb.split(/\s+/).forEach(id=>{const t=document.getElementById(id);if(t&&t!==el)direct.push(t.innerText||t.textContent)});['aria-label','placeholder'].forEach(x=>{const v=el.getAttribute(x);if(!v)return;if(x==='placeholder'&&direct.length&&GENERIC_PLACEHOLDER.test(v.trim()))return;direct.push(v)});const clean=[...new Set(direct.map(x=>String(x||'').replace(/\s+/g,' ').trim()).filter(Boolean))];if(clean.length)return clean.join(' ');const cap=containerLabel(el);if(cap&&el.type!=='radio'&&el.type!=='checkbox')return cap;const seen=el.type!=='radio'&&el.type!=='checkbox'&&window.snapplyVisualLabel?.(el);if(seen)return seen;const fallback=[];['name','id'].forEach(x=>{if(el.getAttribute(x))fallback.push(el.getAttribute(x))});const g=el.closest('fieldset,.form-group,.field,.question,.control-group,[class*=employment],[class*=education]');if(g){const l=g.querySelector(':scope > legend,:scope > .label,:scope > .question-text,:scope > h3,:scope > h4');if(l)fallback.push(l.innerText)}return [...new Set(fallback)].join(' ').replace(/\s+/g,' ').trim()}
// Same job page whatever the site adds to the address (?gh_src=…, #app, a trailing slash).
function snapplySamePage(a,b){try{const x=new URL(a),y=new URL(b);return x.origin===y.origin&&x.pathname.replace(/\/+$/,'')===y.pathname.replace(/\/+$/,'')}catch(_){return a===b}}
function canonical(label,el=null){
  const wd=window.JobCopilotWorkday?.canonicalFrom?.(el); if(wd) return wd;
  const text=String(label||'').replace(/\s+/g,' ').replace(/\s*\(required\)\s*$/i,'').replace(/\s*[✱*]+\s*$/,'').replace(/^\s*[✱*]+\s*/,'').replace(/\s*\([^)]{20,}\)?\s*/g,' ').trim().split(' ').map(t=>/[._]|^[A-Z][a-z]+[A-Z]/.test(t)?t.replace(/([a-z])([A-Z])/g,'$1 $2').replace(/[._\[\]]+/g,' ').trim():t).join(' ');
  const id=String(el?.id||'').trim().toLowerCase();
  const name=String(el?.getAttribute?.('name')||'').trim().toLowerCase();
  const ac=String(el?.getAttribute?.('autocomplete')||'').trim().toLowerCase();
  const idn=id.replace(/-/g,'_'),namen=name.replace(/-/g,'_');
  // Ashby's built-in fields keep stable names whatever the employer calls them ("Preferred Full Name").
  const ASHBY={_systemfield_name:'full_name',_systemfield_email:'email',_systemfield_phone:'phone',_systemfield_location:'location'};
  if(ASHBY[namen])return ASHBY[namen];
  if(['first_name','firstname','given_name'].includes(idn)||['first_name','firstname','given_name'].includes(namen)) return 'first_name';
  if(['last_name','lastname','surname','family_name'].includes(idn)||['last_name','lastname','surname','family_name'].includes(namen)) return 'last_name';

  // Prefer stable semantic DOM hints over nearby row text. This is important on
  // Greenhouse where the Country React combobox can expose a label such as
  // 'Country* country Phone' because Phone sits in the same visual row.
  if(id==='first_name'||name==='first_name'||ac==='given-name') return 'first_name';
  if(id==='last_name'||name==='last_name'||ac==='family-name') return 'last_name';
  if(id==='email'||name==='email'||ac==='email') return 'email';
  // Second phone numbers (alternative/home/other) are optional: never copy the main number into them.
  if(/\b(?:alternative|alternate|secondary|additional|other|home|evening|work|landline)\b.{0,20}\b(?:phone|telephone|tel|number|mobile)\b/i.test(text)||/phone__home|phone_home|alt(?:ernative)?_?phone|secondary_?phone/i.test(id+' '+name)) return 'phone_secondary';
  // A region/county list often reuses autocomplete="country-name"; it is not the country.
  if(/(^|_)(sub)?option_country$|region|county/.test(id+' '+name)||/^region\b|^county\b/i.test(text)) return 'region';
  if(ac==='tel-country-code'||/country-?code.*phone/.test(id+' '+name)) return 'phone_country_code';
  if(ac==='tel-national'||ac==='tel-local'||/phone-?number/.test(id+' '+name)) return 'phone';
  if(id==='country'||name==='country'||ac==='country'||ac==='country-name') return 'country';
  if(/phone.*extension/.test(id)||/phone.*extension/.test(name)) return 'phone_extension';
  if(/phone.*device.*type/.test(id)||/phone.*device.*type/.test(name)) return 'phone_device_type';
  if(id==='phone'||name==='phone'||ac==='tel') return 'phone';
  if(id==='resume'||name==='resume') return 'resume';

  // Greenhouse often renders honorific choices as checkbox labels like
  // 'Ms question_123[] ... Title *' rather than a field literally named Title.
  if(/\btitle\s*\*?\b/i.test(text)&&/question_\d+/i.test(text)) return 'title';
  const ruled=FIELD_RULES.find(r=>r.re.test(text))?.key;
  if(ruled) return ruled;
  // Fields the rules do not recognise: use what the AI field map learned for this site.
  const hint=el&&window.__snapplyHints?.[fieldSig(el,text)];
  return hint&&HINT_KEYS.has(hint)?hint:'unknown';
}
// Profile keys an AI hint may map a field to ('question'/'ignore' stay unknown and are asked).
const HINT_KEYS=new Set(['full_name','location','linkedin','github','website','first_name','last_name','email','phone','phone_country_code','phone_secondary','title','address','address_line2','address_line3','city','region','postcode','country','application_source','notice_period','salary_expectation','right_to_work','sponsorship','supporting_statement']);
// A field's identity on a site, stable across visits (ids often carry a changing numeric suffix).
function fieldSig(el,label){
  const norm=x=>String(x||'').toLowerCase().replace(/\s+/g,' ').trim();
  return [el.tagName.toLowerCase(),norm(el.getAttribute('name')),norm(el.id).replace(/[_-]?\d+$/,''),norm(label).replace(/\(required\)|\*/g,'').trim().slice(0,140)].join('|');
}
function groupInfo(el){let g=el.closest('fieldset,.form-group,.field,.question,.control-group,.row,[class*=employment],[class*=education]');let text=(g?.innerText||'').slice(0,300);let kind=/employment|work experience|work history/i.test(text)?'employment':/education|qualification|university|college/i.test(text)?'education':'generic';return {key:g?(g.id||g.getAttribute('data-testid')||String(g.className)||'group'):'root',kind}}
function scan(){return semanticElements().map((el,i)=>{const gi=groupInfo(el),label=textFor(el);return {index:i,tag:el.tagName.toLowerCase(),type:el.type||'',name:el.getAttribute('name')||'',id:el.id||'',label,canonical:canonical(label,el),required:el.required||el.getAttribute('aria-required')==='true',options:el.tagName==='SELECT'?[...el.options].map(o=>({text:o.text.trim(),value:o.value})).filter(o=>o.text):[],valuePresent:el.type==='checkbox'||el.type==='radio'?el.checked:!!el.value,group:gi.key,groupKind:gi.kind}})}
function fire(el){el.dispatchEvent(new Event('input',{bubbles:true}));el.dispatchEvent(new Event('change',{bubbles:true}))}
function setNativeValue(el,value){
  const wanted=String(value);
  const isTextLike=(el instanceof HTMLInputElement || el instanceof HTMLTextAreaElement);
  if(!isTextLike){ el.value=wanted; fire(el); return; }

  // React/Workday-safe value commit. Workday can render a DOM value while its
  // internal form model is still empty. Bypass any element-level value tracker,
  // then emit the full input/change/blur lifecycle that controlled inputs expect.
  const proto=el instanceof HTMLTextAreaElement?HTMLTextAreaElement.prototype:HTMLInputElement.prototype;
  const ownSetter=Object.getOwnPropertyDescriptor(el,'value')?.set;
  const protoSetter=Object.getOwnPropertyDescriptor(proto,'value')?.set;
  const setter=(ownSetter && protoSetter && ownSetter!==protoSetter)?protoSetter:(protoSetter||ownSetter);

  try{ el.scrollIntoView({block:'center'}); }catch(_){ }
  try{ el.focus(); }catch(_){ }

  // Clear first so frameworks observe a real transition even when the visible
  // DOM already contains the desired value from a previous failed fill.
  try{
    if(setter) setter.call(el,''); else el.value='';
    el.dispatchEvent(new InputEvent('input',{bubbles:true,composed:true,inputType:'deleteContentBackward',data:null}));
  }catch(_){
    try{el.value='';el.dispatchEvent(new Event('input',{bubbles:true,composed:true}));}catch(__){ }
  }

  try{
    if(setter) setter.call(el,wanted); else el.value=wanted;
  }catch(_){ el.value=wanted; }

  // beforeinput is informational; input is the event React/Workday should use
  // to update controlled state. change/focusout then commit the field.
  try{el.dispatchEvent(new InputEvent('beforeinput',{bubbles:true,composed:true,inputType:'insertText',data:wanted}));}catch(_){ }
  try{el.dispatchEvent(new InputEvent('input',{bubbles:true,composed:true,inputType:'insertText',data:wanted}));}catch(_){el.dispatchEvent(new Event('input',{bubbles:true,composed:true}));}
  el.dispatchEvent(new Event('change',{bubbles:true,composed:true}));
  try{el.dispatchEvent(new FocusEvent('focusout',{bubbles:true,composed:true,relatedTarget:null}));}catch(_){ }
  try{el.blur();}catch(_){el.dispatchEvent(new Event('blur',{bubbles:false}));}
}

function choose(el,value){const wanted=String(value).trim().toLowerCase();if(el.tagName==='SELECT'){const opts=[...el.options].filter(x=>x.value!=='');let o=opts.find(x=>[x.value,x.text].some(v=>String(v).trim().toLowerCase()===wanted));if(!o&&wanted.length>=3){const esc=wanted.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');const near=opts.filter(x=>new RegExp(`^${esc}\\b|\\b${esc}\\s*\\(`,'i').test(x.text.trim()));if(near.length===1)o=near[0]}if(!o)return false;el.value=o.value;fire(el);return true}if(el.type==='radio'||el.type==='checkbox'){const label=textFor(el).toLowerCase(),own=String(el.value||'').toLowerCase();if(label.includes(wanted)||own===wanted||(value===true&&['yes','true','1','on'].includes(own))||(value===false&&['no','false','0'].includes(own))){el.click();return true}return false}el.focus();setNativeValue(el,value);return String(el.value)===String(value)}
// A phone box with a fixed +44 in front ("the +44 represents the 0 of your mobile number") takes the
// number without its leading 0 or country code.
function phoneForField(key,label,value){
  if(key!=='phone'||!value||!/\+\s?44/.test(label)||!/represents? the (?:first |leading )?0|without (?:the )?(?:first |leading )?0|(?:omit|drop|remove|leave out) the (?:first |leading )?0|no leading 0/i.test(label))return value;
  return String(value).trim().replace(/^\+44\s?(?:\(0\)\s?)?|^0/,'');
}
function flatProfile(p){const loc=p.location||[p.city,p.country].filter(Boolean).join(', ');return {full_name:p.full_name||[p.first_name,p.last_name].filter(Boolean).join(' '),location:loc,linkedin:p.linkedin,github:p.github,website:p.website,application_source:p.application_source,first_name:p.first_name,last_name:p.last_name,email:p.email,country:p.country,phone_country_code:p.phone_country_code||p.country,phone:p.phone,phone_device_type:p.phone_device_type,phone_extension:p.phone_extension,address:p.address||p.address_line1,address_full:[p.address||p.address_line1,p.address_line2,p.city,p.postcode].filter(Boolean).join(', '),address_line2:p.address_line2,address_line3:p.address_line3,city:p.city,region:p.region||p.city,postcode:p.postcode,title:p.title,recent_nhs_experience:p.recent_nhs_experience,right_to_work:p.right_to_work,sponsorship:p.sponsorship,notice_period:p.notice_period,salary_expectation:p.salary_expectation}}
// A single "Current job title" / "Current employer" box (not a history row) takes the CV's current job.
function currentJobValue(key,label,profile){
  const jobs=profile?.experience||[];const job=jobs.find(j=>/present|current|now/i.test(j.dates||''))||jobs[0];
  // Workable's "Headline" box: the current role, e.g. "Operations Manager at Acme Lettings".
  if(key==='headline')return job?.role?[job.role,job.employer].filter(Boolean).join(' at '):undefined;
  // A single "College/University" box (BambooHR and other short forms; not an education history section):
  // the CV's most recent place of study. Pages with several education text boxes are left to the history fillers
  // (a "Highest education" list next to it is fine).
  if(key==='education'&&/^\s*(?:college|university|school|institution)(?:\s*(?:\/|or|and)\s*(?:college|university|school|institution))?\b/i.test(label||'')){
    const edu=(profile?.education||[])[0];
    if(!edu?.institution)return undefined;
    try{if(semanticElements().filter(el=>el.tagName!=='SELECT'&&canonical(textFor(el),el)==='education').length!==1)return undefined}catch(_){return undefined}
    return edu.institution;
  }
  if(!['job_title','employer'].includes(key)||!/\b(current|currently|most recent|present)\b/i.test(label||''))return undefined;
  return job?(key==='job_title'?job.role:job.employer)||undefined:undefined;
}
function confidenceFor(key,value,el){if(key==='unknown'||value===undefined||value===null||value==='')return 'ASK_USER';if(key==='country'&&el?.tagName==='INPUT'&&el.tagName!=='SELECT')return 'MEDIUM';if(['supporting_statement','salary_expectation','notice_period','resume','title','application_source','phone_device_type'].includes(key))return 'MEDIUM';return 'HIGH'}
function currentField(original){
 if(original.isConnected!==false)return original;
 if(original.id){const byId=document.getElementById(original.id);if(byId&&visible(byId))return byId}
 const name=original.getAttribute?.('name');
 if(name){
   const matches=semanticElements().filter(el=>el.getAttribute('name')===name&&el.tagName===original.tagName);
   if(matches.length===1)return matches[0];
 }
 return null;
}
// Contact fields about an employer, college or school ("Employer or college address 1", TRAC's
// "employment-emptelephonenumber") belong to that organisation, never to the applicant.
const CONTACT_KEYS=new Set(['address','address_full','address_line2','address_line3','city','region','postcode','phone','phone_secondary','email','country','location']);
function ABOUT_SOMEONE_ELSE(label,el,key){
  if(!CONTACT_KEYS.has(key))return false;
  return /\b(employer|employer's|college|company|organi[sz]ation|school|university|business|practice|agency|manager's|supervisor)\b/i.test(label)||/(^|[._-])emp(address|town|county|country|postcode|telephone|phone)|employer/i.test(`${el.id||''} ${el.name||''}`);
}
function fill(profile){
 const simple=flatProfile(profile),els=semanticElements(),out=[];
 const decisions=new Map(reviewPlan(profile).map(item=>[item.index,item.decision]));
 for(let index=0;index<els.length;index++){
   const el=els[index];
   const label=textFor(el),key=canonical(label,el),value=phoneForField(key,label,simple[key]??currentJobValue(key,label,profile)),questionType=classifyQuestion(label);
   // Never put the applicant's own details into rows about other people or other jobs
   // (TRAC referee/employer/education rows: "Referee's first name", "City / Town", "Telephone").
   if(/\.(gmrow|grrow)_\d+\./.test(el.id||'')||/referee|reference|next of kin|emergency contact/i.test(label)||ABOUT_SOMEONE_ELSE(label,el,key)){out.push({label,key,questionType,decision:'SKIP',confidence:'SKIP',filled:false,reason:'Third-party or history row'});continue}
   // Review Plan is the policy source for both the UI and the actual fill action.
   // Confidence alone cannot override its sensitive, eligibility or option reviews.
   const decision=decisions.get(index)||'REVIEW';
   const confidence=decision==='HIGH'?confidenceFor(key,value,el):'REVIEW';
   let filled=false;
   const live=currentField(el);
   // A React rerender may replace controls after each change. Never fill a
   // detached element or a replacement with a different semantic label.
   // Upload boxes are handled by the attach step; one field that refuses a value must not stop the rest.
   if(confidence==='HIGH'&&live&&live.type!=='file'&&canonical(textFor(live),live)===key&&!((live.type==='radio'||live.type==='checkbox')?live.checked:live.value)){try{filled=choose(live,value)}catch(_){filled=false}}
   out.push({label,key,questionType,decision,confidence,filled,group:groupInfo(live||el)});
 }
 return out;
}
function repeatedPlan(profile){const fields=scan();const employment=fields.filter(f=>['employer','job_title','start_date','end_date'].includes(f.canonical));const education=fields.filter(f=>['education','qualification','start_date','end_date'].includes(f.canonical)&&f.groupKind==='education');return {employmentRecords:profile.experience||[],educationRecords:profile.education||[],detectedEmploymentFields:employment,detectedEducationFields:education,note:'Plan only: repeated blocks are not auto-filled until block identity is unambiguous.'}}
chrome.runtime.onMessage.addListener((m,_s,send)=>{if(m.type==='SCAN_FORM')send({url:location.href,title:document.title,fields:scan()});if(m.type==='FILL_FORM')send({results:fill(m.profile||{})});if(m.type==='PLAN_REPEATED')send(repeatedPlan(m.profile||{}));return true});

function classifyQuestion(label){
 if(/two.factor|authenticator|verification code|backup code|password|secret question/i.test(label)) return 'AUTH_NEVER_FILL';
 if(/ethnic|race|religion|sexual orientation|disability|gender|date of birth|marital/i.test(label)) return 'SENSITIVE_REVIEW';
 if(/sponsor|right to work|eligible to work|qualification required|registration required|driving licen[cs]e/i.test(label)) return 'KILLER_REVIEW';
 // Legal declarations: a wrong answer can disqualify the applicant, so never fill without the user.
 if(/\bbarred\b|regulated activity|criminal|conviction|caution|\bdbs\b|disclosure and barring|safeguarding concern|dismissed/i.test(label)) return 'KILLER_REVIEW';
 if(/supporting statement|competency|describe|give an example|why.*apply|suitability|relevant experience/i.test(label)) return 'EVIDENCE_TEXT';
 return 'STANDARD';
}
function reviewPlan(profile){
 const fields=scan();
 const simple=flatProfile(profile);
 const confirmed=profile?.__confirmed_memory||{};
 const seenChoiceGroups=new Set();
 return fields.map(f=>{
   const q=classifyQuestion(f.label), value=simple[f.canonical]??currentJobValue(f.canonical,f.label,profile);
   // Collapse repeated Greenhouse honorific checkbox choices into one review item.
   if(f.canonical==='title'){
     const groupKey=f.name||String(f.id||'').replace(/_\d+$/,'')||'title';
     if(seenChoiceGroups.has(groupKey)) return null;
     seenChoiceGroups.add(groupKey);
   }
   let decision='ASK_USER', reason='No verified profile value.';
   if(q==='AUTH_NEVER_FILL'){decision='BLOCKED';reason='Authentication/2FA/password fields are never filled.'}
   else if(q==='SENSITIVE_REVIEW'){decision='REVIEW';reason='Sensitive/EDI data requires explicit user action.'}
   else if(q==='KILLER_REVIEW'){decision=value!==undefined&&value!==''?'REVIEW':'ASK_USER';reason='Eligibility/killer-style field requires confirmation before fill.'}
   else if(q==='EVIDENCE_TEXT'){decision='REVIEW';reason='Generate only from evidence-backed claims, then user reviews.'}
   else if(f.canonical==='resume'){decision='REVIEW';reason='CV upload is user-controlled in V1; never silently attach a file.'}
   else if(f.canonical==='title'){decision=value!==undefined&&value!==''?'REVIEW':'ASK_USER';reason=value!==undefined&&value!==''?'User-confirmed honorific is available; verify exact option before fill.':'Honorific/title is not inferred from name or CV.'}
   else if(f.canonical==='country'&&f.tag==='input'&&value!==undefined&&value!==''){decision='REVIEW';reason=confirmed.country?'Saved in Application Memory; custom combobox requires exact option confirmation.':'Country value is available; custom combobox requires exact option confirmation.'}
   else if(f.canonical==='recent_nhs_experience'&&value!==undefined&&value!==''){decision='REVIEW';reason=confirmed.recent_nhs_experience?'Saved in Application Memory; verify the exact site option before fill.':'NHS experience answer is available; verify the site option before fill.'}
   else if(value!==undefined&&value!==''){decision='HIGH';reason='Verified deterministic Master Profile value.'}
   return {...f,questionType:q,decision,proposedValue:value,confirmedFromMemory:!!confirmed[f.canonical],reason};
 }).filter(Boolean);
}
function dynamicScan(){
 const ats=detectedATS();
 const pageType=window.JobCopilotCIPHR?.isCiphr?.()?window.JobCopilotCIPHR.pageType():(window.JobCopilotGenericATS?.pageType?.()||'APPLICATION');
 return {ats,pageType,fields:scan()};
}
// Additive listener for V0.6 commands.
chrome.runtime.onMessage.addListener((m,_s,send)=>{
 if(m.type==='REVIEW_PLAN') send({ats:detectedATS(),pageType:window.JobCopilotCIPHR?.isCiphr?.()?window.JobCopilotCIPHR.pageType():(window.JobCopilotGenericATS?.pageType?.()||'APPLICATION'),items:reviewPlan(m.profile||{})});
 if(m.type==='DYNAMIC_SCAN') send(dynamicScan());
 return true;
});

// V0.7: universal evidence-question extraction. Site-specific adapters only normalize DOM quirks.
function activeAdapter(){
 if(window.JobCopilotCIPHR?.isCiphr?.()) return {name:'CIPHR', impl:window.JobCopilotCIPHR};
 if(window.JobCopilotGreenhouse?.isGreenhouse?.()) return {name:'GREENHOUSE', impl:window.JobCopilotGreenhouse};
 return {name:'GENERIC', impl:window.JobCopilotGenericATS};
}
function characterLimit(el,label){
 const direct=Number(el.maxLength); if(Number.isFinite(direct)&&direct>0) return direct;
 const box=(activeAdapter().impl.questionContext?.(el)) || (activeAdapter().impl.questionContainer?.(el)?.innerText||'') || label;
 const m=String(box).match(/(?:maximum|max\.?|up to|limit(?: of)?)\s*(\d{2,5})\s*(?:characters|chars)/i);
 return m?Number(m[1]):null;
}
function evidenceQuestions(){
 const adapter=activeAdapter();
 return semanticElements().filter(el=>el.tagName==='TEXTAREA'||(el.tagName==='INPUT'&&el.type==='text')).map((el,index)=>{
   const label=textFor(el); const qt=classifyQuestion(label);
   if(qt!=='EVIDENCE_TEXT') return null;
   return {index,label,canonical:canonical(label,el),questionType:qt,character_limit:characterLimit(el,label),required:el.required||el.getAttribute('aria-required')==='true',ats:adapter.name};
 }).filter(Boolean);
}
chrome.runtime.onMessage.addListener((m,_s,send)=>{
 if(m.type==='EVIDENCE_QUESTIONS') send({ats:activeAdapter().name,pageType:activeAdapter().impl.pageType?.()||'APPLICATION',questions:evidenceQuestions()});
 return true;
});

// V0.8 commands: active-page job extraction + conservative repeated block fill.
chrome.runtime.onMessage.addListener((m,_s,send)=>{
 if(m.type==='EXTRACT_JOB') send(window.JobCopilotJobExtractor?.extract?.()||{error:'Job extractor unavailable'});
 if(m.type==='EXTRACT_POSTING'){Promise.resolve(window.JobCopilotJobExtractor?.posting?.()||{error:'Job extractor unavailable'}).then(send).catch(e=>send({error:e.message}))}
 if(m.type==='REPEATED_BLOCK_PLAN') send({items:window.JobCopilotRepeated?.plan?.(m.profile||[])||[]});
 if(m.type==='FILL_REPEATED_SAFE'){Promise.resolve(window.JobCopilotRepeated?.fill?.(m.profile||[])||[]).then(results=>send({results})).catch(e=>send({error:e.message}));return true}
 return true;
});

// V0.10: insert an already-reviewed generated answer into the exact detected evidence field.
// Never submits the form and never overwrites non-empty user content without explicit force=true.
function evidenceQuestionElements(){
  return semanticElements().filter(el=>el.tagName==='TEXTAREA'||(el.tagName==='INPUT'&&el.type==='text')).filter(el=>classifyQuestion(textFor(el))==='EVIDENCE_TEXT');
}
function insertGeneratedAnswer(payload){
  const els=evidenceQuestionElements();
  const idx=Number(payload?.question_index ?? 0); const el=els[idx];
  if(!el) return {ok:false,reason:'Target evidence field not found'};
  const expected=String(payload?.question||'').replace(/\s+/g,' ').trim();
  const actual=textFor(el).replace(/\s+/g,' ').trim();
  if(expected && actual && expected!==actual) return {ok:false,reason:'Question changed since generation; re-scan required',expected,actual};
  if(el.value && !payload?.force) return {ok:false,reason:'Field already contains user content; refusing overwrite'};
  const answer=String(payload?.answer||'').trim(); if(!answer) return {ok:false,reason:'Empty answer'};
  if(el.maxLength>0 && answer.length>el.maxLength) return {ok:false,reason:`Answer exceeds field maxLength ${el.maxLength}`};
  el.focus(); el.value=answer; el.dispatchEvent(new Event('input',{bubbles:true})); el.dispatchEvent(new Event('change',{bubbles:true}));
  return {ok:true,inserted_chars:answer.length,label:actual,index:idx};
}
chrome.runtime.onMessage.addListener((m,_s,send)=>{if(m.type==='INSERT_GENERATED_ANSWER')send(insertGeneratedAnswer(m));return true});

// V0.11: universal adapter registry + queue-safe per-question insertion.
function detectedATS(){
  try{return window.JobCopilotAdapterRegistry?.detect?.()||activeAdapter().name||'GENERIC'}catch(_){return 'GENERIC'}
}
function answerTargets(){return evidenceQuestionElements().map((el,index)=>({index,label:textFor(el),character_limit:characterLimit(el,textFor(el)),required:el.required||el.getAttribute('aria-required')==='true'}))}
function insertQueueAnswer(payload){
  const els=evidenceQuestionElements(); const idx=Number(payload?.question_index ?? -1); const el=els[idx];
  if(!el)return {ok:false,reason:'Target evidence field not found',index:idx};
  const expected=String(payload?.question||'').replace(/\s+/g,' ').trim(); const actual=textFor(el).replace(/\s+/g,' ').trim();
  if(expected&&actual&&expected!==actual)return {ok:false,reason:'Question changed since queue creation; re-scan required',expected,actual};
  const answer=String(payload?.answer||'').trim(); if(!answer)return {ok:false,reason:'Empty reviewed answer'};
  if(el.maxLength>0&&answer.length>el.maxLength)return {ok:false,reason:`Reviewed answer exceeds maxLength ${el.maxLength}`};
  if(el.value&&!payload?.force)return {ok:false,reason:'Field already contains content; refusing overwrite'};
  el.focus();el.value=answer;fire(el);return {ok:true,index:idx,label:actual,inserted_chars:answer.length};
}
chrome.runtime.onMessage.addListener((m,_s,send)=>{
 if(m.type==='ATS_DETECT')send({ats:detectedATS(),url:location.href});
 if(m.type==='ANSWER_TARGETS')send({ats:detectedATS(),questions:answerTargets()});
 if(m.type==='INSERT_QUEUE_ANSWER')send(insertQueueAnswer(m));
 return true;
});


// V0.13 browser-readiness diagnostics. No form submission, authentication handling or hidden-field mutation.
function browserReadiness(){
  const fields=scan();
  const auth=fields.filter(f=>classifyQuestion(f.label)==='AUTH_NEVER_FILL');
  const sensitive=fields.filter(f=>classifyQuestion(f.label)==='SENSITIVE_REVIEW');
  const repeated=window.JobCopilotRepeated?._strategyRoots?.()?.roots||[];
  const evidence=evidenceQuestions();
  return {
    ok:true,
    ats:detectedATS(),
    url:location.href,
    title:document.title,
    field_count:fields.length,
    evidence_question_count:evidence.length,
    repeated_root_count:repeated.length,
    auth_fields:auth.map(x=>x.label),
    sensitive_fields:sensitive.map(x=>x.label),
    can_safe_fill:fields.some(f=>['first_name','last_name','email','phone','address','city','postcode'].includes(f.canonical)),
    notes:[
      auth.length?'Authentication/2FA detected and will remain user-controlled.':'No authentication field detected on this page.',
      repeated.length?'Repeated employment/education structure detected.':'No repeated employment/education row detected on this page.'
    ]
  };
}
chrome.runtime.onMessage.addListener((m,_s,send)=>{if(m.type==='BROWSER_READINESS')send(browserReadiness());return true});

// V0.14: export a privacy-safe structural fixture from a real ATS page.
// This deliberately excludes field values, passwords, uploaded filenames and user-written answers.
chrome.runtime.onMessage.addListener((m,_s,send)=>{
  if(m.type==='CAPTURE_LIVE_FIXTURE'){
    try{send(window.JobCopilotLiveFixture?.capture?.()||{error:'Live fixture capture unavailable'});}
    catch(e){send({error:e.message});}
  }
  return true;
});

// V0.19: apply only explicitly user-confirmed memory values to option controls.
chrome.runtime.onMessage.addListener((m,_s,send)=>{
  if(m.type==='FILL_CONFIRMED_OPTIONS'){
    Promise.resolve(window.JobCopilotOptionResolver?.applyConfirmed?.(m.memory||{})||{ok:false,reason:'Option resolver unavailable'})
      .then(send).catch(e=>send({ok:false,error:e.message}));
    return true;
  }
  return true;
});


// V0.20: required-field completeness + guided resolution.
// This is ATS-agnostic and never submits the application.
function isRequiredElement(el){
  // Passwords (e.g. TRAC's "re-enter your password" lock) are the user's to type and are never application questions.
  if(el.type==='password'||/password/i.test(`${el.name||''} ${el.id||''}`)) return false;
  if(el.required||el.getAttribute('aria-required')==='true') return true;
  const label=textFor(el);
  return /\*/.test(label) && !/optional/i.test(label);
}
function groupChoiceElements(el){
  const key=canonical(textFor(el),el);
  if(!['title'].includes(key)) return [el];
  return semanticElements().filter(x=>canonical(textFor(x),x)===key && ['checkbox','radio'].includes(x.type));
}
function customControlLooksSelected(el,key){
  if(el.value && String(el.value).trim()) return true;
  if(window.JobCopilotWorkday?.multiselectSelection?.(el).length) return true;
  // React-select (Greenhouse): the chosen option is rendered next to an empty search input.
  if(el.matches?.('input.select__input')&&el.closest('.select__control')?.querySelector('.select__single-value,.select__multi-value')) return true;
  if(key==='country'){
    const box=el.closest('.select,[class*=select],.field,.form-group')||el.parentElement;
    const txt=String(box?.innerText||'').replace(/\s+/g,' ').trim();
    // Greenhouse country control shows a flag and dial code after a selection.
    if(/\+\d{1,4}/.test(txt) && !/^Country\*?$/i.test(txt)) return true;
  }
  const aria=el.getAttribute('aria-valuetext')||el.getAttribute('aria-label')||'';
  return !!String(aria).trim() && !/^select/i.test(String(aria).trim());
}
function elementComplete(el){
  const key=canonical(textFor(el),el);
  if(el.type==='file') return !!(el.files&&el.files.length);
  if(el.type==='checkbox'||el.type==='radio'){
    const group=groupChoiceElements(el); return group.some(x=>x.checked);
  }
  if(el.tagName==='SELECT') return !!String(el.value||'').trim();
  return customControlLooksSelected(el,key);
}
function requiredStatus(profile){
  const plan=reviewPlan(profile||{});
  const semantic=semanticElements();
  const bySignature=[];
  const seen=new Set();
  for(const item of plan){
    const el=semantic[item.index]; if(!el||!isRequiredElement(el)) continue;
    const key=item.canonical||'unknown';
    const groupSig=(key==='title')?'title-choice-group':`${key}:${item.id||item.name||item.index}`;
    if(seen.has(groupSig)) continue; seen.add(groupSig);
    const complete=elementComplete(el);
    let status='USER_REQUIRED',reason=item.reason||'Required field needs a confirmed answer.';
    if(complete){status='COMPLETE';reason='Required field already has a value.'}
    else if(item.questionType==='SENSITIVE_REVIEW'){status='SENSITIVE_REVIEW';reason='Sensitive field requires explicit user action.'}
    else if(item.canonical==='resume'){status='FILE_REQUIRED';reason='Browser file upload remains user-controlled. Use the site Attach button.'}
    else if(item.decision==='HIGH'){status='AUTO_READY';reason='Verified deterministic profile value is available.'}
    else if(item.confirmedFromMemory){status='OPTION_READY';reason='Confirmed Application Memory value is available.'}
    else if(item.decision==='REVIEW'){status='REVIEW';}
    bySignature.push({index:item.index,id:el.id||'',name:el.name||'',label:item.label,canonical:key,status,reason,decision:item.decision,proposedValue:item.proposedValue});
  }
  // Workday renders some required dropdowns (e.g. Phone Device Type) as non-input controls.
  for(const v of (window.JobCopilotWorkday?.virtualControls?.()||[])){
    if(!v.required) continue;
    const sig=`virtual:${v.canonical}:${v.label}`; if(seen.has(sig)) continue; seen.add(sig);
    const complete=window.JobCopilotWorkday.complete(v.el);
    const mem=(profile?.__confirmed_memory||{})[v.canonical];
    bySignature.push({index:-1,label:v.label,canonical:v.canonical,status:complete?'COMPLETE':mem?'OPTION_READY':'USER_REQUIRED',reason:complete?'Required custom control already has a value.':mem?'Confirmed Application Memory value is available.':'Required Workday custom control needs a confirmed answer.',decision:mem?'REVIEW':'ASK_USER',proposedValue:mem?.value||null,virtual:true});
  }
  // Workday questionnaire dropdowns are buttons, not inputs, so they are counted here.
  for(const q of (window.JobCopilotPageQuestions?.questions?.()||[])){
    if(q.control!=='workday_listbox'||!q.required)continue;
    const sig=`question:${q.qid}`; if(seen.has(sig)) continue; seen.add(sig);
    bySignature.push({index:-1,id:q.qid,label:q.label,canonical:'question',status:q.value?'COMPLETE':'USER_REQUIRED',reason:q.value?'Required question already answered.':'Required question needs your answer.',decision:q.value?'HIGH':'ASK_USER'});
  }
  const filled=bySignature.filter(x=>x.status==='COMPLETE').length;
  return {ok:true,ats:detectedATS(),required_total:bySignature.length,filled_required:filled,missing_count:bySignature.length-filled,items:bySignature};
}
function guideNextMissing(profile){
  const d=requiredStatus(profile||{});
  const priority=['AUTO_READY','OPTION_READY','FILE_REQUIRED','SENSITIVE_REVIEW','REVIEW','USER_REQUIRED'];
  const target=priority.map(p=>d.items.find(x=>x.status===p)).find(Boolean);
  if(!target) return {ok:false,reason:'All detected required fields are complete.',required:d};
  const el=target.virtual?(window.JobCopilotWorkday?.virtualControls?.().find(v=>v.canonical===target.canonical)?.el):semanticElements()[target.index];
  if(!el) return {ok:false,reason:'Target field is no longer present; re-scan the page.',target};
  try{el.scrollIntoView({behavior:'smooth',block:'center'});}catch(_){el.scrollIntoView();}
  const prev=el.style.outline,prevOffset=el.style.outlineOffset;
  el.style.outline='3px solid #f59e0b';el.style.outlineOffset='3px';
  try{el.focus({preventScroll:true});}catch(_){try{el.focus()}catch(__){}}
  setTimeout(()=>{el.style.outline=prev;el.style.outlineOffset=prevOffset},3500);
  return {ok:true,...target,required_total:d.required_total,missing_count:d.missing_count};
}
chrome.runtime.onMessage.addListener((m,_s,send)=>{
  if(m.type==='REQUIRED_FIELD_STATUS') send(requiredStatus(m.profile||{}));
  if(m.type==='GUIDE_NEXT_MISSING') send(guideNextMissing(m.profile||{}));
  return true;
});




// V0.26: capture only globally reusable, user-confirmed values already present on the form.
// Company/job-specific answers are deliberately excluded.
const GLOBAL_MEMORY_KEYS=new Set(['country','title','address','address_line2','address_line3','city','postcode','phone_device_type','phone_country_code','phone_extension','recent_nhs_experience','right_to_work','sponsorship','notice_period','driving_licence']);
function captureConfirmedFormValues(){
  const values={};
  for(const el of semanticElements()){
    const key=canonical(textFor(el),el); if(!GLOBAL_MEMORY_KEYS.has(key)) continue;
    let value='';
    if(el.type==='checkbox'||el.type==='radio'){if(!el.checked)continue;value=String(el.value||textFor(el)).trim();}
    else value=String(el.value||'').trim();
    if(value&&!/^select one$/i.test(value)) values[key]=value;
  }
  for(const v of (window.JobCopilotWorkday?.virtualControls?.()||[])){
    if(!GLOBAL_MEMORY_KEYS.has(v.canonical))continue;
    const value=window.JobCopilotWorkday.selectedText(v.el);if(value)values[v.canonical]=value;
  }
  return {ok:true,values,count:Object.keys(values).length,excluded_policy:'Company/job-specific answers are not captured.'};
}
chrome.runtime.onMessage.addListener((m,_s,send)=>{
  if(m.type==='CAPTURE_CONFIRMED_FORM_VALUES')send(captureConfirmedFormValues());
  if(m.type==='MAIN_CALL'){
    const requestId=`jc-${Date.now()}-${Math.random().toString(36).slice(2)}`;
    let done=false;
    const finish=r=>{if(done)return;done=true;document.removeEventListener('jc-main-result',onResult);send(r)};
    const onResult=ev=>{try{const r=JSON.parse(ev.detail||'{}');if(r.requestId===requestId)finish(r.result)}catch(_){}};
    document.addEventListener('jc-main-result',onResult);
    document.dispatchEvent(new CustomEvent('jc-main-call',{detail:JSON.stringify({requestId,fn:m.fn,args:m.args||[]})}));
    setTimeout(()=>finish({ok:false,reason:'The page did not answer in time.'}),30000);
    return true;
  }
  if(m.type==='WORKDAY_STEP')send({workday:!!window.JobCopilotWorkday?.isWorkday?.(),step:window.JobCopilotWorkday?.currentStep?.()||''});
  if(m.type==='WORKDAY_BULK_EXPERIENCE_FILL'){
    Promise.resolve(window.JobCopilotWorkdayExperience?.bulkFill?.(m.profile||{})||{ok:false,reason:'Workday bulk filler unavailable'})
      .then(send).catch(e=>send({ok:false,error:e.message}));return true;
  }
  if(m.type==='WORKDAY_REPAIR_DATES'){
    Promise.resolve(window.JobCopilotWorkdayExperience?.repairDates?.()||{ok:false,reason:'Workday date repair unavailable'})
      .then(send).catch(e=>send({ok:false,error:e.message}));return true;
  }
  if(m.type==='WORKDAY_LANGUAGE_PLAN')send(window.JobCopilotWorkdayLanguages?.plan?.(m.profile||{})||{ok:false,reason:'Workday language adapter unavailable'});
  if(m.type==='WORKDAY_LANGUAGE_FILL'){
    Promise.resolve(window.JobCopilotWorkdayLanguages?.fill?.(m.profile||{})||{ok:false,reason:'Workday language adapter unavailable'})
      .then(send).catch(e=>send({ok:false,error:e.message}));return true;
  }
  if(m.type==='TRAC_EDUCATION_PLAN')send(window.JobCopilotTrac?.plan?.(m.profile||{})||{ok:false,reason:'TRAC adapter unavailable'});
  if(m.type==='TRAC_SECTION')send({education:!!window.JobCopilotTrac?.isEducation?.(),employer:!!window.JobCopilotTrac?.isEmployer?.(),training:!!window.JobCopilotTrac?.isTraining?.(),references:!!window.JobCopilotTrac?.isReferences?.()});
  if(m.type==='TRAC_REFEREE_FORM')send(window.JobCopilotTrac?.refereeForm?.()||{ok:false,reason:'TRAC adapter unavailable'});
  if(m.type==='TRAC_REFEREES_CAPTURE')send(window.JobCopilotTrac?.captureReferees?.()||{ok:false,reason:'TRAC adapter unavailable'});
  if(m.type==='TRAC_REFEREES_FILL'){Promise.resolve(window.JobCopilotTrac?.fillReferees?.(m.referees)||{ok:false,reason:'TRAC adapter unavailable'}).then(send).catch(e=>send({ok:false,error:e.message}));return true}
  if(m.type==='TRAC_TRAINING_FILL'){Promise.resolve(window.JobCopilotTrac?.fillTraining?.(m.titles)||{ok:false,reason:'TRAC adapter unavailable'}).then(send).catch(e=>send({ok:false,error:e.message}));return true}
  if(m.type==='TRAC_EDUCATION_FILL'){
    Promise.resolve(window.JobCopilotTrac?.fillEducation?.(m.profile||{})||{ok:false,reason:'TRAC adapter unavailable'})
      .then(send).catch(e=>send({ok:false,error:e.message}));return true;
  }
  if(m.type==='TRAC_EMPLOYER_PLAN')send(window.JobCopilotTrac?.employerPlan?.(m.profile||{})||{ok:false,reason:'TRAC adapter unavailable'});
  if(m.type==='TRAC_EMPLOYER_FILL'){
    Promise.resolve(window.JobCopilotTrac?.fillEmployer?.(m.profile||{})||{ok:false,reason:'TRAC adapter unavailable'})
      .then(send).catch(e=>send({ok:false,error:e.message}));return true;
  }
  return true;
});

// V0.21: attach a user-selected, locally saved CV to a detected resume/CV file input.
// This is user-triggered only. It never chooses a file from the filesystem itself and never submits.
(function(){
  function decodeBase64(base64){
    const raw=atob(String(base64||''));
    const bytes=new Uint8Array(raw.length);
    for(let i=0;i<raw.length;i++) bytes[i]=raw.charCodeAt(i);
    return bytes;
  }
  function acceptAllows(el,file){
    const accept=String(el.getAttribute('accept')||'').trim();
    if(!accept) return true;
    const tokens=accept.split(',').map(x=>x.trim().toLowerCase()).filter(Boolean);
    const name=String(file.name||'').toLowerCase(), type=String(file.type||'').toLowerCase();
    return tokens.some(t=>{
      if(t.startsWith('.')) return name.endsWith(t);
      if(t.endsWith('/*')) return type.startsWith(t.slice(0,-1));
      return type===t;
    });
  }
  function resumeFileInputs(){
    const visible=semanticElements().filter(el=>el.tagName==='INPUT'&&el.type==='file')
      .filter(el=>canonical(textFor(el),el)==='resume' || /resume|cv|curriculum vitae/i.test(textFor(el)));
    if(visible.length)return visible;
    // Drag-and-drop upload areas (TalentLink and others) keep a hidden file input whose id names
    // the CV slot ("upload_attached_resume_13") while the visible label just says "upload file".
    const named=window.SnapplyDeep.all('input[type="file"]')
      .filter(el=>/resume|(^|[^a-z])cv([^a-z]|$)|curriculum/i.test(`${el.id} ${el.name} ${el.className} ${el.parentElement?.innerText||''} ${window.SnapplyDocuments?.slotText?.(el)||''}`)&&!/cover/i.test(`${el.id} ${el.name}`));
    if(named.length===1)return named;
    // A page with a single upload control that asks for a CV ("Upload your CV", "Browse") is the CV slot.
    const files=window.SnapplyDeep.all('input[type="file"]');
    // Its id, name and heading count too: on Greenhouse, once the CV is attached only the "Attach" button of
    // the cover letter (id="cover_letter") is left, and it must not become the CV slot.
    if(files.length===1&&!/cover|certificate|transcript|portfolio|photo/i.test(`${textFor(files[0])} ${files[0].id} ${files[0].name} ${window.SnapplyDocuments?.slotText?.(files[0])||''}`)&&/\b(cv|resume|résumé|curriculum vitae)\b/i.test(document.body.innerText||''))return files;
    // Workday's visible Resume/Cover Letter drop zone uses one display:none
    // file input as its actual React change target. Require that exact structure
    // and a unique file input before assigning a user-requested saved CV.
    if(window.JobCopilotAdapterRegistry?.detect?.()!=='WORKDAY')return [];
    const all=window.SnapplyDeep.all('input[type="file"]');
    if(all.length!==1)return [];
    const el=all[0];
    if(el.getAttribute('data-automation-id')!=='file-upload-input-ref'||
       !el.parentElement?.querySelector('[data-automation-id="file-upload-drop-zone"]'))return [];
    const headings=[...document.querySelectorAll('h1,h2,h3,h4,h5,h6')];
    const start=headings.find(h=>/resume\s*\/\s*cover\s*letter/i.test(h.textContent||''));
    const end=headings.find(h=>/websites\s*\/\s*portfolio/i.test(h.textContent||''));
    const following=Node.DOCUMENT_POSITION_FOLLOWING;
    if(!start||!(start.compareDocumentPosition(el)&following)||
       (end&&!(el.compareDocumentPosition(end)&following)))return [];
    return [el];
  }
  function workdayUploadedFile(name){
    const text=String(document.body?.innerText||'').replace(/\s+/g,' ');
    const at=text.indexOf(name);
    return at>=0&&/Successfully Uploaded!/i.test(text.slice(at,at+250));
  }
  window.snapplyResumeInputs=resumeFileInputs;
  async function attachSavedCV(saved){
    if(!saved?.base64||!saved?.name) return {ok:false,reason:'Saved CV payload is missing.'};
    const inputs=resumeFileInputs();
    if(inputs.length!==1) return {ok:false,reason:inputs.length?`Found ${inputs.length} possible CV upload fields; refusing ambiguous attachment.`:'No visible CV/resume file upload field found.'};
    const el=inputs[0];
    const isWorkday=window.JobCopilotAdapterRegistry?.detect?.()==='WORKDAY';
    if(isWorkday&&workdayUploadedFile(saved.name))
      return {ok:true,name:saved.name,verified:true,already_uploaded:true,note:'Existing successful Workday upload preserved.'};
    if(el.files?.length) return {ok:false,reason:'CV upload field already contains a file; refusing overwrite.',existing_file_count:el.files.length};
    const bytes=decodeBase64(saved.base64);
    if(isWorkday&&bytes.length>5*1024*1024)
      return {ok:false,reason:'Saved CV exceeds this Workday upload area\'s 5 MB limit.'};
    const file=new File([bytes],saved.name,{type:saved.type||'application/octet-stream',lastModified:saved.lastModified||Date.now()});
    if(!acceptAllows(el,file)) return {ok:false,reason:`Saved CV type is not accepted by this field (${el.getAttribute('accept')||'site restriction'}).`,name:file.name,type:file.type};
    const dt=new DataTransfer(); dt.items.add(file);
    try{el.files=dt.files;}catch(e){return {ok:false,reason:'Browser refused programmatic file assignment.',error:e.message}}
    el.dispatchEvent(new Event('input',{bubbles:true}));
    el.dispatchEvent(new Event('change',{bubbles:true}));
    if(isWorkday){
      for(let i=0;i<40;i++){
        if(workdayUploadedFile(file.name))
          return {ok:true,name:file.name,size:file.size,type:file.type,verified:true,note:'Workday displayed Successfully Uploaded! for this file.'};
        await new Promise(resolve=>setTimeout(resolve,100));
      }
      return {ok:false,reason:'Workday did not confirm the upload. Check the file card on the page before retrying.'};
    }
    const verified=!!(el.files&&el.files.length===1&&el.files[0].name===file.name);
    return verified?{ok:true,name:file.name,size:file.size,type:file.type,label:textFor(el),verified:true,
      note:'Check the uploaded file card on the application page before continuing.'}
      :{ok:false,reason:'File assignment could not be verified after change event.'};
  }
  chrome.runtime.onMessage.addListener((m,_s,send)=>{
    if(m.type==='ATTACH_SAVED_CV'){
      Promise.resolve(attachSavedCV(m.savedCV||{})).then(send).catch(e=>send({ok:false,error:e.message}));
    }
    return true;
  });
})();

// Attach a reviewed, evidence-validated cover letter to one unambiguous field.
// This never clicks any page button or submits an application.
(function(){
  const types={pdf:'application/pdf',docx:'application/vnd.openxmlformats-officedocument.wordprocessingml.document'};
  const isWorkday=()=>window.JobCopilotAdapterRegistry?.detect?.()==='WORKDAY';
  function workdayUploadStatus(name){
    const text=String(document.body?.innerText||'').replace(/\s+/g,' ');
    const at=text.indexOf(name);
    return at>=0&&/Successfully Uploaded!/i.test(text.slice(at,at+250));
  }
  function uploadField(){
    // Greenhouse labels both file inputs "Attach"; the field is identified by its id/name
    // (cover_letter) or its group heading, never by mistaking the resume field.
    const coverLetterish=el=>/cover\s*letter/i.test(textFor(el))||/cover[\s_-]*letter/i.test(`${el.id} ${el.name}`)
      ||/^\s*cover\s*letter/i.test(el.closest('[class*="field"],fieldset,.file-upload')?.querySelector('label,legend,[class*="label"],h3,h4')?.innerText||'');
    let inputs=semanticElements().filter(el=>el.tagName==='INPUT'&&el.type==='file')
      .filter(el=>coverLetterish(el)&&!/resume|\bcv\b/i.test(`${el.id} ${el.name}`));
    if(!inputs.length&&isWorkday()){
      const all=window.SnapplyDeep.all('input[type="file"]');
      const el=all.length===1?all[0]:null;
      const headings=[...document.querySelectorAll('h1,h2,h3,h4,h5,h6')];
      const start=headings.find(h=>/resume\s*\/\s*cover\s*letter/i.test(h.textContent||''));
      const end=headings.find(h=>/websites\s*\/\s*portfolio/i.test(h.textContent||''));
      const following=Node.DOCUMENT_POSITION_FOLLOWING;
      if(el?.multiple&&el.getAttribute('data-automation-id')==='file-upload-input-ref'&&
         el.parentElement?.querySelector('[data-automation-id="file-upload-drop-zone"]')&&
         start&&(start.compareDocumentPosition(el)&following)&&
         (!end||(el.compareDocumentPosition(end)&following)))inputs=[el];
    }
    if(inputs.length!==1)return {ok:false,reason:inputs.length?'More than one cover letter upload field was found.':'No compatible cover letter upload field was found.'};
    if(inputs[0].files?.length)return {ok:false,reason:'Cover letter field already contains a file; refusing overwrite.'};
    const el=inputs[0],accept=String(el.getAttribute('accept')||'').toLowerCase();
    const allowed=Object.keys(types).filter(format=>!accept||accept.split(',').map(x=>x.trim()).some(x=>
      x===`.${format}`||x===types[format]||x==='application/*'||x==='*/*'));
    return {ok:true,el,allowed};
  }
  async function attachCoverLetter(payload){
    // In a form frame the panel has already checked the tab's address; the frame's own address differs.
    if(window===window.top&&!snapplySamePage(location.href,payload?.expected_url))return {ok:false,reason:'Job page changed since the cover letter was generated.'};
    if(!payload?.base64||!payload?.name||!/^Cover-Letter-[a-zA-Z0-9-]+\.(pdf|docx)$/.test(payload.name))
      return {ok:false,reason:'Validated cover letter document is missing.'};
    const field=uploadField();if(!field.ok)return field;
    const format=payload.name.split('.').pop(),mime=types[format];
    if(!field.allowed.includes(format)||payload.mime_type!==mime)
      return {ok:false,reason:'Cover letter format is not accepted by this upload field.'};
    const el=field.el;
    const raw=atob(payload.base64);
    const bytes=Uint8Array.from(raw,c=>c.charCodeAt(0));
    if(bytes.length>1024*1024)return {ok:false,reason:'Generated cover letter exceeds the attachment limit.'};
    if(isWorkday()&&workdayUploadStatus(payload.name))
      return {ok:true,name:payload.name,verified:true,already_uploaded:true};
    const file=new File([bytes],payload.name,{type:mime});
    const transfer=new DataTransfer();transfer.items.add(file);
    try{el.files=transfer.files}catch(e){return {ok:false,reason:'Browser refused file assignment.',error:e.message}}
    fire(el);
    if(isWorkday()){
      for(let i=0;i<40;i++){
        if(workdayUploadStatus(file.name))return {ok:true,name:file.name,verified:true};
        await new Promise(resolve=>setTimeout(resolve,100));
      }
      return {ok:false,reason:'Workday did not confirm the cover letter upload. Check the file card before retrying.'};
    }
    return el.files?.length===1&&el.files[0].name===file.name
      ?{ok:true,name:file.name,verified:true,label:textFor(el)}
      :{ok:false,reason:'Cover letter attachment could not be verified.'};
  }
  chrome.runtime.onMessage.addListener((m,_s,send)=>{
    if(m.type==='COVER_LETTER_UPLOAD_FORMATS'){
      if(window===window.top&&!snapplySamePage(location.href,m.expected_url)){send({ok:false,reason:'Job page changed since the cover letter was generated.'});return true}
      const field=uploadField();
      send(field.ok?{ok:!!field.allowed.length,formats:field.allowed,reason:field.allowed.length?null:'This upload field does not accept PDF or DOCX.'}:{ok:false,reason:field.reason});
      return true;
    }
    if(m.type==='ATTACH_COVER_LETTER'){
      Promise.resolve(attachCoverLetter(m.document||{})).then(send).catch(e=>send({ok:false,error:e.message}));
    }
    return true;
  });
})();

// Document library: attach the user's saved documents (certificates, memberships, papers, other)
// to the upload areas whose heading or field name says what they are for. Never overwrites a
// field that already holds a file, never touches CV or cover letter fields, never submits.
(function(){
  const CATEGORIES=[
    ['cv',/resume|\bcv\b|curriculum/i],
    ['cover_letter',/cover[\s_-]*letter|covering[\s_-]*letter/i],
    ['qualifications',/qualification|certificat|degree|diploma|transcript/i],
    ['membership',/membership|professional[\s_-]*(?:body|registration)|registration[\s_-]*certificate/i],
    ['research',/research[\s_-]*paper|publication|writing[\s_-]*sample|\bpaper[\s_-]*\d/i],
    ['other',/other[\s_-]*(?:attachment|document|file)|otherattachment|additional[\s_-]*(?:document|file|attachment)|supporting[\s_-]*document/i],
  ];
  const GENERIC=/^\s*(?:upload\s*file|choose\s*file|browse|attach|upload|drop\s+a?\s*file.*)\s*$/i;
  // Drop-zone prompts ("note_add upload file or drop a file here") are not headings.
  const DROPZONE=/upload\s+(?:a\s+)?file|drop\s+(?:a\s+|your\s+)?files?\s+here|choose\s+file|drag\s+(?:and|&)\s+drop|browse\s+files?|accepted\s+file|maximum\s+file|drop\s+your\s+files?|or\s+upload\b|svgs?\s+(?:are\s+)?not\s+supported|browser\s+does\s+not\s+support/i;
  function headingFor(el){
    // The visible title of a drag-and-drop area usually sits just before it.
    let node=el;
    for(let depth=0;depth<8&&node;depth++,node=node.parentElement){
      let prev=node.previousElementSibling;
      for(let hops=0;prev&&hops<2;hops++,prev=prev.previousElementSibling){
        const t=String(prev.innerText||prev.textContent||'').replace(/\s+/g,' ').replace(/\(required\)/i,'').trim();
        if(t&&t.length<=80&&!GENERIC.test(t)&&!DROPZONE.test(t))return t;
      }
    }
    return '';
  }
  function slotText(el){
    const label=el.id?document.querySelector(`label[for="${CSS.escape(el.id)}"]`):null;
    const lt=String(label?.innerText||'').replace(/\s+/g,' ').trim();
    const group=el.closest('.form-group,[class*="upload"],[class*="attach"],fieldset');
    const lb=String(el.getAttribute('aria-labelledby')||'').split(/\s+/).map(id=>document.getElementById(id)?.innerText||'').join(' ');
    return [el.id,el.name,el.getAttribute('data-ui')||'',String(el.className||''),String(group?.className||''),GENERIC.test(lt)?'':lt,lb,headingFor(el)].join(' ');
  }
  // The CV slot is whatever the CV attach step would use, so the panel and the attach agree.
  function categoryOf(el){try{if((window.snapplyResumeInputs?.()||[]).includes(el))return 'cv'}catch(_){}
    // The field's own id/name and the group that labels it ("upload-label-cover_letter") beat nearby headings,
    // which can belong to the previous field ("Resume/CV" above Greenhouse's cover letter).
    const group=el.closest('[role="group"][aria-labelledby]');
    const own=`${el.id} ${el.name} ${group?document.getElementById(group.getAttribute('aria-labelledby'))?.textContent||'':''}`;
    const hit=CATEGORIES.find(([,re])=>re.test(own));if(hit)return hit[0];
    const t=slotText(el);return (CATEGORIES.find(([,re])=>re.test(t))||[null])[0]}
  function decode(base64){const raw=atob(String(base64||''));const b=new Uint8Array(raw.length);for(let i=0;i<raw.length;i++)b[i]=raw.charCodeAt(i);return b}
  function accepts(el,file){
    const accept=String(el.getAttribute('accept')||'').trim();if(!accept)return true;
    const name=file.name.toLowerCase(),type=String(file.type||'').toLowerCase();
    return accept.split(',').map(x=>x.trim().toLowerCase()).filter(Boolean).some(t=>t.startsWith('.')?name.endsWith(t):t.endsWith('/*')?type.startsWith(t.slice(0,-1)):type===t);
  }
  function put(el,docs){
    const dt=new DataTransfer();
    for(const d of docs){const f=new File([decode(d.base64)],d.name,{type:d.type||'application/octet-stream'});if(!accepts(el,f))return {ok:false,reason:`${d.name} is not an accepted file type here`};dt.items.add(f)}
    try{el.files=dt.files}catch(e){return {ok:false,reason:'The browser refused the file'}}
    el.dispatchEvent(new Event('input',{bubbles:true}));el.dispatchEvent(new Event('change',{bubbles:true}));
    return {ok:el.files.length===docs.length};
  }
  function attachDocuments(library){
    const slots=window.SnapplyDeep.all('input[type="file"]').map(el=>({el,category:categoryOf(el)}));
    const results=[];
    for(const [category] of CATEGORIES){
      if(category==='cv'||category==='cover_letter')continue;
      const docs=(library||[]).filter(d=>d.category===category&&d.base64);
      const free=slots.filter(s=>s.category===category);
      let next=0;
      for(const s of free){
        if(next>=docs.length)break;
        if(s.el.files?.length){results.push({category,slot:slotText(s.el).trim().slice(0,60),ok:false,reason:'already has a file'});continue}
        // A field that takes several files gets all remaining documents of its kind.
        const batch=s.el.multiple?docs.slice(next):[docs[next]];
        const r=put(s.el,batch);
        results.push({category,names:batch.map(d=>d.name),ok:r.ok,reason:r.reason});
        if(r.ok)next+=batch.length;
      }
      if(next<docs.length&&free.length)results.push({category,ok:false,reason:`${docs.length-next} more ${category} document(s) than upload areas`,names:docs.slice(next).map(d=>d.name)});
    }
    return {ok:true,results,slots:slots.map(s=>s.category)};
  }
  window.SnapplyDocuments={categoryOf,attachDocuments,slotText};
  chrome.runtime.onMessage.addListener((m,_s,send)=>{
    if(m.type==='ATTACH_DOCUMENTS'){try{send(attachDocuments(m.documents||[]))}catch(e){send({ok:false,error:e.message})}}
    if(m.type==='DOCUMENT_SLOTS'){const all=window.SnapplyDeep.all('input[type="file"]');
      send({slots:all.map(categoryOf),details:all.map(el=>({category:categoryOf(el),label:headingFor(el),filled:!!el.files?.length}))})}
  });
})();


// AI field map: list the fields the rules could not place (form wording only, never values),
// and receive the learned mapping for this site.
(function(){
  chrome.runtime.onMessage.addListener((m,_s,send)=>{
    if(m.type==='UNKNOWN_FIELDS'){
      // Radio buttons and checkboxes are answers to questions (asked in the panel), not fields to map.
      const fields=semanticElements().filter(el=>!['hidden','file','password','submit','button','search','radio','checkbox'].includes(el.type)).map(el=>{
        const label=textFor(el);
        if(canonical(label,el)!=='unknown')return null;
        return {sig:fieldSig(el,label),label:label.slice(0,300),tag:el.tagName.toLowerCase(),type:el.type||'',name:el.getAttribute('name')||'',
          id:el.id||'',autocomplete:el.getAttribute('autocomplete')||'',
          options:el.tagName==='SELECT'?[...el.options].map(o=>o.text.trim()).filter(Boolean).slice(0,30):[]};
      }).filter(Boolean);
      send({fields:[...new Map(fields.map(f=>[f.sig,f])).values()]});
    }
    if(m.type==='FIELD_HINTS'){window.__snapplyHints={...(window.__snapplyHints||{}),...(m.hints||{})};send({ok:true,count:Object.keys(window.__snapplyHints).length})}
  });
})();

// Application forms are sometimes embedded in an iframe (JobAdder, Greenhouse embeds, iCIMS…).
// Every frame reports how many fields it can fill, so the panel talks to the frame with the form.
function formScore(){const els=semanticElements();return {fields:els.length,known:els.filter(el=>canonical(textFor(el),el)!=='unknown').length}}
window.snapplyFormScore=formScore;
(function reportFormFrame(){
  let last='';
  const report=()=>{try{const s=formScore();if(!s.fields)return;const key=s.fields+':'+s.known;if(key===last)return;last=key;
    const r=chrome.runtime.sendMessage({type:'SNAPPLY_FORM_FRAME',...s});if(r&&r.catch)r.catch(()=>{})}catch(_){}};
  [0,1500,4000,9000].forEach(t=>setTimeout(report,t));
})();
