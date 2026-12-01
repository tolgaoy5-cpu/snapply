"""Builds the site's guide pages (site/guides/*.html), the guides index, sitemap.xml and robots.txt.
Content is plain, accurate UK job-application advice; each guide ends with a short Snapply note.
  python3 scripts/build_guides.py
"""
import html
import json
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / 'site'
BASE = 'https://snapply.co.uk'
UPDATED = '1 December 2026'
DATE_ISO = '2026-12-01'

GUIDES = [
    ('snapply-for-graduates', 'Snapply for graduates: apply to more schemes, type less',
     'Graduate scheme and internship forms ask for the same details every time. Snapply fills them from your CV so you can spend your time on the questions that get you hired.',
     """
<p>Final-year students and new graduates often send dozens of applications. Every form asks for the same things: contact details, your degree with modules and grades, A-levels or equivalent, part-time jobs, your CV, notice and availability — before you even reach the questions that matter.</p>
<h2>What Snapply fills for you</h2>
<ul>
<li>Personal and contact details, and your CV upload.</li>
<li>Education: university, degree, grades and dates — plus school qualifications where the form asks.</li>
<li>Work experience: part-time jobs, internships and placements with dates in the format the site accepts.</li>
<li>Answers you gave before, such as right to work or availability, reused on the next form.</li>
</ul>
<h2>What stays yours</h2>
<p>Motivation questions, competency answers and your final check. Snapply can draft cover letters and answers only from what is in your real CV, and it never presses submit — you review every page.</p>
<h2>Free tools for your search</h2>
<ul>
<li><a href="graduate-application-tracker">Application tracker</a> — every employer, deadline and stage in one place.</li>
<li><a href="application-word-counter">Word counter</a> — check answers against form limits.</li>
<li><a href="graduate-scheme-application-timeline">When to apply</a>, <a href="graduate-online-tests">online tests</a>, <a href="graduate-video-interview">video interviews</a> and <a href="assessment-centre-tips">assessment centres</a>.</li>
</ul>
<p><a class="btn btn-dark" href="https://chromewebstore.google.com/detail/snapply/pbciplmicohoeflmnjapakibfgbmjcmb" target="_blank" rel="noopener">Add Snapply to Chrome — try it free</a></p>
"""),
    ('graduate-application-tracker', 'Free graduate application tracker',
     'A free job application tracker for graduates: keep every employer, deadline, stage and next step in one table in your browser, and download it as a spreadsheet.',
     """
<div style="background:#fff;border:1px solid #e5e7eb;border-radius:18px;padding:18px;margin:18px 0 26px;box-shadow:0 10px 30px -18px rgba(15,23,42,.25);overflow-x:auto">
<form id="tr-form" style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:14px">
<input id="tr-emp" required placeholder="Employer" style="flex:1 1 140px;padding:9px 10px;border:1px solid #cbd5e1;border-radius:10px;font:inherit">
<input id="tr-role" placeholder="Role / scheme" style="flex:1 1 140px;padding:9px 10px;border:1px solid #cbd5e1;border-radius:10px;font:inherit">
<input id="tr-date" type="date" title="Deadline" style="padding:9px 10px;border:1px solid #cbd5e1;border-radius:10px;font:inherit">
<select id="tr-stage" style="padding:9px 10px;border:1px solid #cbd5e1;border-radius:10px;font:inherit"><option>To apply</option><option>Applied</option><option>Online tests</option><option>Video interview</option><option>Assessment centre</option><option>Offer</option><option>Rejected</option></select>
<button type="submit" style="padding:9px 16px;border:0;border-radius:10px;background:#0b1020;color:#fff;font-weight:700;cursor:pointer">Add</button>
</form>
<table style="width:100%;border-collapse:collapse;font-size:15px" id="tr-table"><thead><tr style="text-align:left;border-bottom:2px solid #e5e7eb"><th style="padding:8px">Employer</th><th style="padding:8px">Role</th><th style="padding:8px">Deadline</th><th style="padding:8px">Stage</th><th></th></tr></thead><tbody></tbody></table>
<p id="tr-empty" style="color:#64748b;margin:12px 0 0">No applications yet. Add your first one above.</p>
<button id="tr-csv" type="button" style="margin-top:14px;padding:9px 16px;border:1px solid #cbd5e1;border-radius:10px;background:#fff;font-weight:700;cursor:pointer">Download as spreadsheet (CSV)</button>
</div>
<script>
(function(){
  var KEY='snapply_tracker_v1',rows=[];
  try{rows=JSON.parse(localStorage.getItem(KEY)||'[]')}catch(e){rows=[]}
  var tb=document.querySelector('#tr-table tbody'),empty=document.getElementById('tr-empty');
  function save(){try{localStorage.setItem(KEY,JSON.stringify(rows))}catch(e){}}
  function esc(s){return String(s||'').replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  var STAGES=['To apply','Applied','Online tests','Video interview','Assessment centre','Offer','Rejected'];
  function draw(){
    rows.sort(function(a,b){return (a.date||'9999').localeCompare(b.date||'9999')});
    tb.innerHTML=rows.map(function(r,i){
      var soon=r.date&&r.stage==='To apply'&&(new Date(r.date)-new Date())<7*864e5;
      return '<tr style="border-bottom:1px solid #f1f5f9"><td style="padding:8px;font-weight:600">'+esc(r.emp)+'</td><td style="padding:8px">'+esc(r.role)+'</td><td style="padding:8px;'+(soon?'color:#b91c1c;font-weight:700':'')+'">'+esc(r.date?new Date(r.date).toLocaleDateString('en-GB'):'')+'</td><td style="padding:8px"><select data-i="'+i+'" style="padding:5px;border:1px solid #e2e8f0;border-radius:8px;font:inherit">'+STAGES.map(function(s){return '<option'+(s===r.stage?' selected':'')+'>'+s+'</option>'}).join('')+'</select></td><td style="padding:8px"><button data-del="'+i+'" title="Remove" style="border:0;background:none;cursor:pointer;color:#94a3b8">✕</button></td></tr>';
    }).join('');
    empty.style.display=rows.length?'none':'block';
  }
  document.getElementById('tr-form').addEventListener('submit',function(e){e.preventDefault();
    rows.push({emp:document.getElementById('tr-emp').value.trim(),role:document.getElementById('tr-role').value.trim(),date:document.getElementById('tr-date').value,stage:document.getElementById('tr-stage').value});
    save();draw();e.target.reset();document.getElementById('tr-emp').focus()});
  tb.addEventListener('change',function(e){var i=e.target.getAttribute('data-i');if(i!==null){rows[i].stage=e.target.value;save()}});
  tb.addEventListener('click',function(e){var i=e.target.getAttribute('data-del');if(i!==null){rows.splice(+i,1);save();draw()}});
  document.getElementById('tr-csv').addEventListener('click',function(){
    var csv='Employer,Role,Deadline,Stage\\n'+rows.map(function(r){return [r.emp,r.role,r.date,r.stage].map(function(v){return '"'+String(v||'').replace(/"/g,'""')+'"'}).join(',')}).join('\\n');
    var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([csv],{type:'text/csv'}));a.download='job-applications.csv';a.click()});
  draw();
})();
</script>
<p style="font-size:14px;color:#64748b">Saved only in this browser on this device. Nothing is sent to Snapply. Download a copy to keep it safe.</p>
<h2>How to use it</h2>
<ul>
<li>Add every employer as soon as you decide to apply, with its deadline. Deadlines within a week turn red.</li>
<li>Update the stage as you hear back: online tests, video interview, assessment centre, offer.</li>
<li>Many graduate schemes recruit on a rolling basis — see the <a href="graduate-scheme-application-timeline">application timeline</a>.</li>
</ul>
<p>The tracker keeps you organised; Snapply saves time on the forms themselves by filling your details, education and experience from your CV.</p>
"""),
    ('application-word-counter', 'Word and character counter for job applications',
     'Free word and character counter for supporting statements, cover letters and competency answers, with a limit check and a quick STAR structure check.',
     """
<div style="background:#fff;border:1px solid #e5e7eb;border-radius:18px;padding:22px;margin:18px 0 26px;box-shadow:0 10px 30px -18px rgba(15,23,42,.25)">
<label style="display:block;font-weight:700;margin:0 0 6px" for="wc-text">Paste your answer</label>
<textarea id="wc-text" rows="9" style="width:100%;padding:12px;border:1px solid #cbd5e1;border-radius:12px;font:inherit;resize:vertical" placeholder="Paste your supporting statement, cover letter or competency answer here. It stays in your browser."></textarea>
<div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-top:12px">
<label for="wc-limit" style="font-weight:700">Limit</label>
<input id="wc-limit" type="number" min="0" placeholder="e.g. 250" style="width:110px;padding:8px 10px;border:1px solid #cbd5e1;border-radius:10px;font:inherit">
<select id="wc-kind" style="padding:8px 10px;border:1px solid #cbd5e1;border-radius:10px;font:inherit"><option value="words">words</option><option value="chars">characters</option></select>
</div>
<div id="wc-out" aria-live="polite" style="margin-top:16px;padding:16px;border-radius:12px;background:#f8fafc;line-height:1.6"></div>
</div>
<script>
(function(){
  var t=document.getElementById('wc-text'),l=document.getElementById('wc-limit'),k=document.getElementById('wc-kind'),o=document.getElementById('wc-out');
  function run(){
    var s=t.value,words=(s.trim().match(/\\S+/g)||[]).length,chars=s.length,noSp=s.replace(/\\s/g,'').length,paras=s.split(/\\n\\s*\\n/).filter(function(p){return p.trim()}).length;
    var html='<b>'+words+'</b> words · <b>'+chars+'</b> characters ('+noSp+' without spaces) · '+paras+' paragraph'+(paras===1?'':'s');
    var lim=parseInt(l.value,10);
    if(lim>0){var used=k.value==='words'?words:chars,left=lim-used;html+='<br>'+(left>=0?'<span style="color:#15803d;font-weight:700">'+left+' '+k.value+' left</span>':'<span style="color:#b91c1c;font-weight:700">'+(-left)+' '+k.value+' over the limit</span>')}
    if(words>30){
      var low=s.toLowerCase(),i=(low.match(/\\bi\\b/g)||[]).length,we=(low.match(/\\bwe\\b/g)||[]).length,res=/\\b(result|resulted|as a result|outcome|reduced|increased|improved|saved|achieved)\\b/.test(low);
      html+='<br><span style="font-size:15px">STAR check: '+(we>i?'you say “we” more than “I” — say what <i>you</i> did. ':'good use of “I”. ')+(res?'You describe a result. ':'Add the result: what changed because of your actions? ')+'</span>';
    }
    o.innerHTML=html;
  }
  [t,l,k].forEach(function(e){e.addEventListener('input',run);e.addEventListener('change',run)});run();
})();
</script>
<p style="font-size:14px;color:#64748b">Your text is counted in your browser and is not sent anywhere.</p>
<h2>Why limits matter</h2>
<p>Many application forms cut off text over the limit, or reject the form until it fits. Write your answer in a document first, check the length here, then paste it into the form so a timeout cannot lose it.</p>
<h2>Making every word count</h2>
<ul>
<li>Answer the question in the first sentence.</li>
<li>Use one strong example rather than several thin ones (see <a href="star-method-competency-questions">the STAR method</a>).</li>
<li>Cut repeated phrases and generic claims like “excellent communication skills” unless you back them up.</li>
<li>For NHS forms, structure your answer around the person specification (<a href="nhs-supporting-statement">supporting statement guide</a>).</li>
</ul>
"""),
    ('notice-period-calculator', 'Notice period calculator (UK)',
     'Free notice period calculator: enter the date you hand in your notice and your notice length to estimate your last working day and the earliest start date for a new job.',
     """
<div class="calc" style="background:#fff;border:1px solid #e5e7eb;border-radius:18px;padding:22px;margin:18px 0 26px;box-shadow:0 10px 30px -18px rgba(15,23,42,.25)">
<label style="display:block;font-weight:700;margin:0 0 6px" for="npc-date">Date you hand in your notice</label>
<input id="npc-date" type="date" style="width:100%;max-width:280px;padding:10px 12px;border:1px solid #cbd5e1;border-radius:10px;font:inherit">
<label style="display:block;font-weight:700;margin:16px 0 6px" for="npc-len">Notice period</label>
<div style="display:flex;gap:10px;flex-wrap:wrap">
<input id="npc-len" type="number" min="1" max="52" value="1" style="width:90px;padding:10px 12px;border:1px solid #cbd5e1;border-radius:10px;font:inherit">
<select id="npc-unit" style="padding:10px 12px;border:1px solid #cbd5e1;border-radius:10px;font:inherit"><option value="months">month(s)</option><option value="weeks">week(s)</option></select>
</div>
<div id="npc-out" style="margin-top:18px;padding:16px;border-radius:12px;background:#f8fafc;font-size:17px;line-height:1.5" aria-live="polite"></div>
</div>
<script>
(function(){
  var d=document.getElementById('npc-date'),n=document.getElementById('npc-len'),u=document.getElementById('npc-unit'),o=document.getElementById('npc-out');
  var t=new Date();d.value=t.toISOString().slice(0,10);
  function fmt(x){return x.toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'long',year:'numeric'})}
  function calc(){
    if(!d.value){o.textContent='Choose the date you hand in your notice.';return}
    var p=d.value.split('-'),start=new Date(+p[0],+p[1]-1,+p[2]),k=Math.max(1,Math.min(52,parseInt(n.value,10)||1)),end=new Date(start);
    if(u.value==='weeks'){end.setDate(end.getDate()+7*k)}else{var day=end.getDate();end.setMonth(end.getMonth()+k);if(end.getDate()<day){end.setDate(0)}}
    var next=new Date(end);next.setDate(next.getDate()+1);
    while(next.getDay()===0||next.getDay()===6){next.setDate(next.getDate()+1)}
    o.innerHTML='<b>Your notice ends on about '+fmt(end)+'.</b><br>Earliest weekday to start a new job: <b>'+fmt(next)+'</b>.<br><span style="font-size:14px;color:#64748b">An estimate: notice usually runs from the day after you give it. Your contract decides the exact rule.</span>';
  }
  [d,n,u].forEach(function(e){e.addEventListener('input',calc);e.addEventListener('change',calc)});calc();
})();
</script>
<h2>How notice periods work in the UK</h2>
<ul>
<li><b>Your contract comes first.</b> Most employment contracts state the notice you must give — often one week, one month or three months for senior roles.</li>
<li><b>Statutory minimum:</b> if your contract says nothing, an employee who has worked for at least one month usually has to give at least one week’s notice. Check GOV.UK for the current rules.</li>
<li><b>When it starts:</b> notice normally starts the day after you give it, so give it in writing and keep a copy.</li>
<li><b>Holiday:</b> you may be able to use remaining annual leave during your notice, or be paid for it — ask your employer.</li>
<li><b>Garden leave and early release:</b> your employer may ask you not to work your notice, or agree to let you leave early. Get any agreement in writing.</li>
</ul>
<h2>Answering “What is your notice period?” on a form</h2>
<p>Give the figure from your contract, for example “One month” or “Available immediately”, and use the same answer on every form (<a href="notice-period-question">how to answer the notice period question</a>). Snapply remembers your answer and fills it in on the next application.</p>
"""),
    ('nhs-supporting-statement', 'How to write an NHS supporting statement',
     'Write your NHS supporting statement against the person specification: structure, examples and common mistakes.',
     """
<p>Most NHS applications on NHS Jobs and TRAC include a supporting information box. Shortlisting is usually done against the <b>person specification</b> for the post, so the job of your statement is to show, criterion by criterion, that you meet it.</p>
<h2>1. Start from the person specification</h2>
<p>Open the job description and person specification and list the <b>essential</b> criteria. These are the ones shortlisters normally check first. Note the desirable criteria separately.</p>
<p>Some criteria are marked as assessed by “application form”, others by “interview” or “test”. Prioritise the ones assessed on the application.</p>
<h2>2. Use the criteria as your structure</h2>
<p>Address the criteria in the same order as the person specification, using short headings or a clear opening sentence for each. This makes it easy for a shortlister to tick them off.</p>
<h2>3. Give one real example per criterion</h2>
<p>For each criterion, describe a specific situation: what you did and what happened as a result. A simple structure is <b>STAR</b> — Situation, Task, Action, Result (see our <a href="star-method-competency-questions">guide to competency questions</a>). Keep the focus on your own actions.</p>
<ul>
<li>Weak: “I have excellent communication skills.”</li>
<li>Stronger: “On a busy ward I handed over twelve patients each shift using SBAR, and introduced a written checklist that the team then adopted.”</li>
</ul>
<h2>4. Include the NHS values</h2>
<p>Many trusts expect you to show how you reflect the NHS values or their own trust values. Check the trust’s website and refer to them through examples rather than repeating the words.</p>
<h2>5. Keep to the limit and check it</h2>
<ul>
<li>Stay within the character or word limit of the box.</li>
<li>Check that every essential criterion assessed at application is covered.</li>
<li>Avoid copying the same statement into every application — tailor it to each person specification.</li>
<li>Write it in a document first and paste it in, so a timeout does not lose your work.</li>
</ul>
"""),
    ('uk-cover-letter', 'How to write a cover letter for UK jobs',
     'A clear structure for UK cover letters: opening, evidence that matches the advert, and a short close.',
     """
<p>A good UK cover letter is short — usually under one page — and does one thing: shows how your experience matches what the advert asks for.</p>
<h2>A simple structure</h2>
<ol>
<li><b>Opening (2–3 lines):</b> the role you are applying for and one line on why you are a good fit.</li>
<li><b>Evidence (2–3 short paragraphs):</b> pick the two or three most important requirements in the advert and give a real example for each from your experience.</li>
<li><b>Why this employer (2–3 lines):</b> something specific about the organisation or role, not a general compliment.</li>
<li><b>Close:</b> thank them and say you would welcome an interview.</li>
</ol>
<h2>Match the advert, honestly</h2>
<p>Use the advert’s wording for skills you genuinely have, and back each with an example. Do not claim experience you do not have — it is easy to check at interview, and a cover letter that overclaims can cost you the job later.</p>
<h2>Practical points</h2>
<ul>
<li>Address it to a named person if the advert gives one; otherwise “Dear Hiring Manager” is fine.</li>
<li>Use the exact job title and company name, and double-check them before sending.</li>
<li>Save it as a PDF when the form asks for an upload, so the formatting stays intact.</li>
<li>If your background is in a different field, focus on transferable strengths you can evidence.</li>
</ul>
"""),
    ('star-method-competency-questions', 'Competency questions: the STAR method',
     'Answer “Describe a time when…” questions on UK applications and in interviews with the STAR structure.',
     """
<p>Competency (or behavioural) questions ask you to describe a time you showed a particular skill: “Describe a time you dealt with a difficult customer”, “Give an example of working under pressure”. They are common on UK application forms and in interviews, including the Civil Service and the NHS.</p>
<h2>STAR in four steps</h2>
<ul>
<li><b>Situation</b> — brief context: where you were and what was happening.</li>
<li><b>Task</b> — what you were responsible for.</li>
<li><b>Action</b> — what <i>you</i> did, step by step. This should be the longest part.</li>
<li><b>Result</b> — what changed because of your actions, with a measurable outcome if you have a genuine one, and what you learned.</li>
</ul>
<h2>Tips</h2>
<ul>
<li>Say “I”, not “we”: the assessor needs to know what you personally did.</li>
<li>Prepare five or six strong examples you can adapt to different questions.</li>
<li>Use recent examples where you can, and keep to the word limit on written forms.</li>
<li>For Civil Service applications, check the behaviour descriptions for the grade you are applying for — they describe what good looks like at that level.</li>
</ul>
<h2>Example outline</h2>
<p><i>Situation:</i> our team’s month-end reports were regularly late. <i>Task:</i> I was asked to speed up the process. <i>Action:</i> I mapped the steps, removed duplicate checks and built a shared checklist with deadlines. <i>Result:</i> reports went out on time for the following quarters and the checklist became the team standard.</p>
"""),
    ('right-to-work-questions', 'Right to work questions on UK job applications',
     'What “Do you have the right to work in the UK?” and the sponsorship question are asking, and how to answer clearly.',
     """
<p>Most UK application forms ask about your right to work. They often ask two separate questions, and it helps to read them carefully.</p>
<h2>“Do you have the right to work in the UK?”</h2>
<p>This asks about your status today. UK employers must check that everyone they employ has the right to work, so the question is standard. Answer it truthfully based on your current status.</p>
<h2>“Will you now or in the future require sponsorship?”</h2>
<p>This asks whether the employer would need to sponsor a visa for you, now or later. Someone can have the right to work today but still need sponsorship in future, for example if their current permission is time-limited. Answer exactly what is asked.</p>
<h2>Time-limited permission</h2>
<p>If your permission to work ends on a certain date or has conditions, many forms include a box for details. Use it rather than forcing a simple Yes/No, and be ready to show your documents if you are offered the job.</p>
<h2>Where to check</h2>
<p>The official guidance on proving your right to work and on visas is on <a href="https://www.gov.uk/prove-right-to-work" rel="noopener">GOV.UK</a>. If you are unsure about your own status, use official sources or a regulated immigration adviser.</p>
"""),
    ('workday-job-applications', 'Workday job applications: a practical guide',
     'How Workday applications work, what each step asks for, and how to get through them faster.',
     """
<p>Many large employers use Workday for their careers sites. Applications usually need an account per employer, and they ask you to enter much of your CV into separate fields.</p>
<h2>The usual steps</h2>
<ol>
<li><b>Create an account</b> on the employer’s Workday site (each company has its own).</li>
<li><b>My Information</b> — name, contact details, address and how you heard about the role.</li>
<li><b>My Experience</b> — each job and education entry with dates, plus your CV upload, languages and websites.</li>
<li><b>Application Questions</b> — eligibility, notice period, salary expectations and role-specific questions.</li>
<li><b>Voluntary Disclosures</b> and <b>Self Identify</b> — equality monitoring, usually with a “Prefer not to say” option.</li>
<li><b>Review</b> — check everything before you submit.</li>
</ol>
<h2>Tips</h2>
<ul>
<li>Keep your CV dates consistent (month and year) — Workday asks for them in specific boxes.</li>
<li>Uploading your CV can pre-fill some fields, but check every one: parsing is often incomplete.</li>
<li>Use “Save and Continue” after each page so you do not lose work.</li>
<li>Keep a note of which employers you have accounts with and the email you used.</li>
</ul>
"""),
    ('notice-period-question', 'How to answer “What is your notice period?”',
     'What to write when a UK application asks for your notice period, with examples for every situation.',
     """
<p>Almost every UK application form asks for your notice period. Employers use it to plan a start date — it is not a test, so a short, accurate answer is best.</p>
<h2>Find your real notice period</h2>
<p>Check your employment contract or offer letter. If your contract says nothing, the legal minimum you must give after one month in a job is one week, but most contracts set a longer period — commonly one month, and often three months for senior roles.</p>
<h2>Example answers</h2>
<ul>
<li><b>Employed:</b> “One month.” or “Three months, though I can ask about an earlier release.”</li>
<li><b>On probation:</b> “One week (I am in my probation period).”</li>
<li><b>Not working:</b> “Available immediately.”</li>
<li><b>Contract or temporary role:</b> “My contract ends on 30 November, so I can start from 1 December.”</li>
<li><b>Student or graduate:</b> “Available from July after I finish my degree.”</li>
</ul>
<h2>Tips</h2>
<ul>
<li>Do not shorten it to look keen. Employers expect to wait, and a start date you cannot keep causes problems later.</li>
<li>If you have holiday left, you may be able to use it to leave earlier — only mention this if you have checked.</li>
<li>Give the same answer on every application, so your applications stay consistent.</li>
</ul>
"""),
    ('salary-expectations-question', 'How to answer salary expectations on an application',
     'Answer the salary expectations question on UK job applications with a researched, realistic range.',
     """
<p>Many UK forms ask “What are your salary expectations?” and some make the box required. A researched answer protects you from underselling yourself without pricing you out.</p>
<h2>1. Start from the advert</h2>
<p>If the advert gives a salary or a band — common in the NHS (Agenda for Change bands), the Civil Service and the public sector — your answer is usually simply that figure or band. For example: “In line with the advertised salary of £32,000.”</p>
<h2>2. Research the market</h2>
<p>For adverts without a salary, look at similar roles in the same city and industry on job boards and in salary surveys. London roles typically pay more than the same role elsewhere in the UK.</p>
<h2>3. Give a range, not a single number</h2>
<p>A short range — for example “£35,000–£38,000 depending on the full package” — leaves room to negotiate and shows you understand that benefits matter too.</p>
<h2>4. If the box only accepts a number</h2>
<p>Enter the figure you would genuinely accept, usually towards the middle of your range, and raise the full package at offer stage.</p>
<h2>Avoid</h2>
<ul>
<li>Writing “negotiable” in a required number box — it may be rejected or look evasive.</li>
<li>Quoting your current salary when the question asks for expectations.</li>
<li>Changing your answer from one application to the next for the same kind of role.</li>
</ul>
"""),
    ('civil-service-applications', 'Civil Service applications: Success Profiles, behaviours and statements',
     'How Civil Service job applications work: Success Profiles, behaviour examples, personal statements and sifting.',
     """
<p>Civil Service roles are advertised on Civil Service Jobs and assessed with the <b>Success Profiles</b> framework. Knowing how it works makes applications far less daunting.</p>
<h2>What Success Profiles assess</h2>
<p>Each advert lists which elements it will assess. The five elements are <b>Behaviours</b>, <b>Strengths</b>, <b>Ability</b>, <b>Experience</b> and <b>Technical</b>. At application stage you are usually asked for some of these:</p>
<ul>
<li><b>Behaviour examples</b> — for example “Delivering at Pace” or “Working Together”. Each has its own box, often with a word limit (250 words is common).</li>
<li><b>A personal statement</b> — a longer piece showing how you meet the essential criteria in the advert. Check the word limit in the advert.</li>
<li><b>A CV</b> — often a short employment history with key achievements.</li>
</ul>
<h2>Writing behaviour examples</h2>
<p>Use one real example per behaviour and structure it with <a href="star-method-competency-questions">STAR</a> (Situation, Task, Action, Result). Spend most of the words on what <b>you</b> did, use “I” rather than “we”, and end with a measurable result.</p>
<h2>Tips</h2>
<ul>
<li>Read the behaviour descriptions for the grade you are applying for — they differ by level.</li>
<li>Many Civil Service roles are sifted without names, so let the evidence speak for itself.</li>
<li>If there is a lead behaviour, it may be used for an initial sift, so make that example your strongest.</li>
<li>Write in a document first; long forms can time out.</li>
</ul>
"""),
    ('why-do-you-want-this-job', 'How to answer “Why do you want to work here?”',
     'Answer motivation questions on UK applications with specific, honest reasons that match the role.',
     """
<p>“Why do you want this role?” and “Why do you want to work for us?” appear on most applications. Shortlisters look for answers that could only be written about <b>this</b> job.</p>
<h2>A three-part answer</h2>
<ol>
<li><b>The role:</b> one or two parts of the job description that genuinely interest you, and why.</li>
<li><b>Your fit:</b> the experience or skills you would bring to those parts, with a brief example.</li>
<li><b>The organisation:</b> something specific — their services, a recent project, their values or the people they serve.</li>
</ol>
<h2>Example</h2>
<p>“I want to move into management accounting, and this role’s focus on monthly reporting and forecasting matches the work I enjoy most. In my current role I prepare the monthly variance analysis for our property portfolio. Northbridge Homes’ plan to build 500 affordable homes in east London is also something I would be proud to support.”</p>
<h2>Avoid</h2>
<ul>
<li>Generic praise (“a market leader with a great culture”) that fits any employer.</li>
<li>Talking only about what you will gain — show what you bring too.</li>
<li>Copying the same paragraph into every application without changing the details.</li>
</ul>
"""),
    ('reason-for-leaving', 'How to answer “Reason for leaving” on an application form',
     'Short, honest and professional ways to explain why you are leaving or left a job on UK application forms.',
     """
<p>Employment history sections often ask for a reason for leaving each job. Keep it short, true and neutral — a few words is usually enough.</p>
<h2>Common reasons and how to word them</h2>
<ul>
<li><b>Career progression:</b> “Seeking a role with more responsibility.”</li>
<li><b>End of contract:</b> “Fixed-term contract ended.”</li>
<li><b>Redundancy:</b> “Role made redundant.” Redundancy is about the role, not you, so there is no need to explain further.</li>
<li><b>Relocation:</b> “Moved to London.”</li>
<li><b>Study or caring:</b> “Left to complete an MSc.” or “Left to care for a family member.”</li>
<li><b>Still employed:</b> “Currently employed.” or “Seeking a new challenge.”</li>
</ul>
<h2>Tips</h2>
<ul>
<li>Do not criticise a previous employer or manager, even if the reason was difficult.</li>
<li>If you were dismissed, be honest but brief, and be ready to explain what you learned at interview.</li>
<li>Make sure your reasons and dates match your CV — inconsistencies are noticed.</li>
</ul>
"""),
    ('employment-gaps', 'How to explain gaps in your employment history',
     'Explain career breaks and gaps on UK applications and CVs honestly, briefly and with confidence.',
     """
<p>Gaps are common — study, caring, health, travel, redundancy or a difficult job market. Employers mostly want an accurate history, not a perfect one.</p>
<h2>How to explain a gap</h2>
<ul>
<li><b>Name it briefly:</b> “Career break to care for a family member (2023–2024).”</li>
<li><b>Add anything useful you did:</b> courses, volunteering, freelance work or a qualification.</li>
<li><b>Show you are ready now:</b> “Now looking to return to full-time finance work.”</li>
</ul>
<h2>On application forms</h2>
<p>Some forms — especially in the NHS, education, social care and other safer-recruitment roles — ask you to explain every gap, sometimes of more than a few weeks. Fill in each one: an unexplained gap can hold up your application or be queried at interview.</p>
<h2>Health-related gaps</h2>
<p>You do not have to give medical details on an application. A neutral phrase such as “career break for personal reasons” is fine; you can decide later whether to discuss adjustments with the employer.</p>
<h2>Keep it consistent</h2>
<p>Use the same dates (month and year) on your CV, the application form and LinkedIn.</p>
"""),
    ('job-references-uk', 'References on UK job applications: who to give and how',
     'Choose referees for UK job applications, ask their permission and fill in reference sections correctly.',
     """
<p>Most UK application forms ask for one or two referees. Employers often contact them after making an offer, though some (for example in the NHS or schools) may contact them earlier.</p>
<h2>Who to choose</h2>
<ul>
<li><b>Your current or most recent line manager</b> — usually required as the first referee.</li>
<li><b>A previous manager</b> — some forms ask for referees covering a set number of years.</li>
<li><b>Students and graduates:</b> a tutor, placement supervisor or part-time job manager.</li>
<li>Avoid friends and family unless a <b>character reference</b> is specifically requested.</li>
</ul>
<h2>Before you add someone</h2>
<ul>
<li>Ask their permission and confirm their current job title, work email and phone number.</li>
<li>Tell them which roles you are applying for, so they are not surprised by a request.</li>
<li>Many forms ask whether a referee may be contacted before interview — say no if you do not want your current employer to know yet.</li>
</ul>
<h2>What a reference usually contains</h2>
<p>Many UK employers give a factual reference — your job title and dates of employment — and some add information about absence or performance. A reference must be accurate and fair.</p>
"""),
    ('equality-monitoring-forms', 'Equality monitoring questions on job applications',
     'What the equality and diversity questions on UK application forms are for, and your choices when answering them.',
     """
<p>Many UK applications include an equality and diversity section asking about things like age, sex, ethnicity, disability, religion and sexual orientation — characteristics protected under the Equality Act 2010.</p>
<h2>Why employers ask</h2>
<p>Employers use the anonymous totals to check whether their recruitment is fair — for example, whether people from some groups drop out at a particular stage. This section is usually kept separate from your application and not seen by the people shortlisting.</p>
<h2>Your choices</h2>
<ul>
<li>These questions are normally voluntary, and most include a <b>“Prefer not to say”</b> option.</li>
<li>Answering, or not answering, should not affect your application.</li>
<li>Read the form’s privacy notice if you want to know exactly how the data is stored and used.</li>
</ul>
<h2>Disability and the Guaranteed Interview Scheme</h2>
<p>Some employers, including many in the public sector, offer an interview to disabled applicants who meet the essential criteria (often called the Disability Confident or Guaranteed Interview Scheme). This question is separate from equality monitoring — read it carefully if it applies to you. You can also ask for reasonable adjustments for interviews or tests.</p>
<p class="fine">Snapply never fills equality, disability or other personal questions for you — you always answer those yourself.</p>
"""),
    ('graduate-job-applications', 'Graduate job applications in the UK: a practical guide',
     'How UK graduate schemes and entry-level applications work: timelines, online tests, forms and interviews.',
     """
<p>Graduate schemes in the UK usually open in the autumn of your final year and many recruit on a rolling basis — applying early can matter.</p>
<h2>The typical process</h2>
<ol>
<li><b>Online application</b> — personal details, education, work experience and a few motivation or competency questions.</li>
<li><b>Online tests</b> — numerical, verbal or situational judgement tests, sometimes straight after applying.</li>
<li><b>Video or phone interview</b> — often pre-recorded.</li>
<li><b>Assessment centre</b> — group exercises, a presentation and interviews, often online.</li>
</ol>
<h2>Tips for the application form</h2>
<ul>
<li>Use part-time jobs, volunteering, societies and projects as evidence — they count.</li>
<li>Answer competency questions with <a href="star-method-competency-questions">STAR</a>.</li>
<li>Make each “Why this firm?” answer specific (see <a href="why-do-you-want-this-job">our guide</a>).</li>
<li>Keep a spreadsheet of deadlines, logins and stages — you may apply to dozens of schemes.</li>
<li>Check if a scheme asks about visa sponsorship before applying, if it applies to you.</li>
</ul>
"""),
    ('trac-job-applications', 'TRAC job applications: how to fill in the NHS TRAC form',
     'A section-by-section guide to TRAC applications (apps.trac.jobs) used by many NHS trusts: employment history, education, references and supporting information.',
     """
<p>Many NHS trusts, and some other public bodies, use <b>TRAC</b> for recruitment. When you press “Apply” on an advert, you are often taken to an application form on <b>apps.trac.jobs</b>. It is long, but it follows the same pattern every time, so it gets quicker once you know it.</p>
<h2>Before you start</h2>
<ul>
<li>Have your full work history to hand, with <b>month and year</b> start and end dates, employer addresses and a short list of duties for each job.</li>
<li>List your qualifications with the institution, subject, grade and date.</li>
<li>Ask two referees in advance, including your current or most recent line manager (see our <a href="job-references-uk">guide to references</a>).</li>
<li>Read the person specification — the supporting information section is judged against it.</li>
</ul>
<h2>The main sections</h2>
<ol>
<li><b>Personal details and contact information.</b> Use an email address you check daily: interview invitations often arrive by email with short deadlines.</li>
<li><b>Right to work and professional registration.</b> Answer the right to work questions exactly (see <a href="right-to-work-questions">our guide</a>). If the role needs registration (for example NMC or HCPC), have your PIN and expiry date ready.</li>
<li><b>Employment history.</b> Your current or most recent job comes first, then previous jobs. Each one is a separate row with dates, employer, job title and duties. Explain gaps briefly — see <a href="employment-gaps">explaining gaps</a>.</li>
<li><b>Education, qualifications and training.</b> One row per qualification. Include relevant short courses and mandatory training where the form asks for it.</li>
<li><b>References.</b> Usually covering the last few years of employment or study.</li>
<li><b>Supporting information.</b> This is where shortlisting is mostly decided. Address the person specification criterion by criterion — our <a href="nhs-supporting-statement">NHS supporting statement guide</a> shows how.</li>
<li><b>Declarations and equality monitoring.</b> Read each declaration carefully. Equality questions are usually voluntary (see <a href="equality-monitoring-forms">equality monitoring</a>).</li>
</ol>
<h2>Tips that save time</h2>
<ul>
<li>Save each section as you go. Forms can time out, and you can come back to a saved draft.</li>
<li>Write the supporting information in a document first, then paste it in.</li>
<li>Your TRAC account keeps some details between applications, but check every section again — especially your current job and dates.</li>
<li>Adverts can close early when a trust receives many applications, so do not leave it to the closing date.</li>
</ul>
"""),
    ('nhs-jobs-application-form', 'NHS Jobs application form: a step-by-step guide',
     'How to complete an application on NHS Jobs (jobs.nhs.uk): what each part asks for and how shortlisting works.',
     """
<p><b>NHS Jobs</b> (jobs.nhs.uk) is the main job site for NHS roles in England and Wales. Some adverts are completed on NHS Jobs itself; others send you to the trust’s own system, such as TRAC (see our <a href="trac-job-applications">TRAC guide</a>).</p>
<h2>1. Read the job pack first</h2>
<p>Download the job description and person specification. Note the <b>essential criteria</b> and which are assessed on the application form. That tells you what your answers must cover.</p>
<h2>2. Work through the form</h2>
<ul>
<li><b>Personal details and eligibility:</b> contact details, right to work, and any registration the role needs.</li>
<li><b>Employment history:</b> each job with dates, employer, title and main responsibilities. Most recent first.</li>
<li><b>Education and training:</b> qualifications with dates and grades, and relevant training.</li>
<li><b>References:</b> normally your current or most recent employer, covering a set number of years.</li>
<li><b>Supporting information:</b> the most important part — evidence against the person specification. See <a href="nhs-supporting-statement">how to write it</a>.</li>
<li><b>Declarations and equality monitoring.</b></li>
</ul>
<h2>3. How shortlisting usually works</h2>
<p>Shortlisters normally score applications against the person specification. Clear evidence for each essential criterion matters more than length. Many trusts shortlist without seeing your personal details, so the evidence has to speak for itself.</p>
<h2>4. Before you submit</h2>
<ul>
<li>Check dates line up and gaps are explained.</li>
<li>Make sure the supporting information is tailored to this post, not copied from another.</li>
<li>Check the closing date — some adverts close early.</li>
</ul>
"""),
    ('autofill-job-applications', 'How to autofill job applications (and what to check before you submit)',
     'The options for filling job application forms faster — browser autofill, extensions and saved answers — and the checks that stop mistakes.',
     """
<p>Most job application forms ask for the same things: contact details, work history, education, right to work, notice period and a CV upload. Filling them by hand for every application is slow, and retyping makes mistakes more likely.</p>
<h2>Your options</h2>
<ul>
<li><b>Browser autofill</b> (Chrome, Safari, Edge) fills name, email, phone and address. It is free and built in, but it does not handle work history, education rows or application questions.</li>
<li><b>A master document</b> you copy from. Free and reliable, but still manual.</li>
<li><b>Job application autofill extensions.</b> These read your CV and fill the longer parts of the form — job history, education, upload fields and common questions. Check which application systems they support (for example Workday, Greenhouse, Lever, TRAC) and how they handle your data.</li>
</ul>
<h2>What to check, whatever you use</h2>
<ol>
<li><b>Dates:</b> start and end dates in the format the form wants, and your current job marked as current.</li>
<li><b>Dropdowns:</b> degree level, country and phone type are easy to get wrong.</li>
<li><b>The right file in the right slot:</b> CV in the CV upload, cover letter in the cover letter upload.</li>
<li><b>Eligibility and legal questions:</b> right to work, sponsorship, criminal record and declarations should always be answered by you, carefully.</li>
<li><b>Written answers:</b> anything that sounds generic should be rewritten for the role.</li>
</ol>
<h2>Privacy</h2>
<p>Your CV contains personal data. Before using any tool, read where your data is stored, whether it is used to train AI models, and how to delete it.</p>
<p class="fine">Snapply is one of these tools: it fills UK application forms from your CV and saved answers, never submits for you, and never fills equality or other sensitive questions on its own. You review every page.</p>
"""),
    ('ai-cover-letter-uk', 'AI cover letter (UK): write one from your real CV, safely',
     'How to use an AI cover letter generator for UK jobs without making things up: give it your real CV and the advert, then check every claim. Free guide.',
     """
<p>AI tools can draft a cover letter in seconds. The risk is that they <b>invent things</b>: a team you never led, a qualification you do not have, numbers that sound impressive but are not yours. Recruiters notice, and it can come up at interview.</p>
<h2>A safer way to use AI</h2>
<ol>
<li><b>Give it your real CV and the job advert.</b> Ask it to use only experience that appears in your CV.</li>
<li><b>Ask for the advert’s top two or three requirements</b> to be matched with real examples — the structure in our <a href="uk-cover-letter">UK cover letter guide</a>.</li>
<li><b>Check every sentence against your CV.</b> Delete anything you cannot back up with a real example.</li>
<li><b>Make the opening and “why this employer” part yours.</b> These are the lines that sound most generic when AI writes them.</li>
<li><b>Keep it under one page</b> and save it as a PDF if the form asks for an upload.</li>
</ol>
<h2>Red flags to remove</h2>
<ul>
<li>Numbers or percentages you did not give it.</li>
<li>Job titles, employers or qualifications not in your CV.</li>
<li>Phrases like “I am thrilled to apply” or “dynamic, results-driven professional”.</li>
</ul>
<p class="fine">Snapply drafts cover letters only from your CV and the advert, checks each sentence against your CV and removes anything it cannot back up. You still read and edit it before attaching.</p>
"""),
    ('employment-history-application-form', 'How to fill in employment history on a job application form',
     'Dates, job titles, duties, gaps and reasons for leaving: how to complete the employment history section on UK application forms.',
     """
<p>The employment history section looks simple, but it is where many forms ask for the most detail — and where inconsistencies with your CV are spotted.</p>
<h2>What each row usually needs</h2>
<ul>
<li><b>Employer name and address.</b> Use the legal or commonly used name, and the address of the site you worked at.</li>
<li><b>Job title</b> exactly as it was.</li>
<li><b>Start and end dates</b> — usually month and year. For your current job, tick “current” or enter “present”.</li>
<li><b>Main duties.</b> Three to six short points, focused on what the new role cares about.</li>
<li><b>Reason for leaving</b> — keep it short and neutral (see <a href="reason-for-leaving">our guide</a>).</li>
<li><b>Notice period</b> for your current job (see <a href="notice-period-question">notice period</a>).</li>
</ul>
<h2>Order and gaps</h2>
<p>Most forms want your current or most recent job first. Many public sector forms ask you to account for every gap over a few months — a short line such as “travelling” or “caring for a family member” is enough (see <a href="employment-gaps">explaining gaps</a>).</p>
<h2>Keep it consistent with your CV</h2>
<p>Dates and titles on the form should match your CV and what your references will confirm. Keeping one accurate master list of your jobs makes every application faster and avoids contradictions.</p>
"""),
    ('startup-job-applications-greenhouse-lever', 'Applying through Greenhouse, Lever and Ashby: tips for tech and startup jobs',
     'What to expect on Greenhouse, Lever, Ashby and Workable application forms used by many UK tech companies and startups.',
     """
<p>Many UK tech companies and startups use application systems such as <b>Greenhouse</b>, <b>Lever</b>, <b>Ashby</b> and <b>Workable</b>. Their forms are shorter than NHS or Civil Service forms, but they have their own quirks.</p>
<h2>What these forms usually ask</h2>
<ul>
<li>Name, email, phone (often with a separate country code), location and LinkedIn URL.</li>
<li>A <b>CV upload</b> — and sometimes a separate cover letter upload or text box.</li>
<li>Short custom questions: right to work, sponsorship, notice period, salary expectations, “How did you hear about us?”.</li>
<li>Sometimes one longer question, such as “Why do you want to join us?” (see <a href="why-do-you-want-this-job">our guide</a>).</li>
<li>An optional equality or demographic survey.</li>
</ul>
<h2>Tips</h2>
<ul>
<li>Your CV does most of the work here, so tailor its top third to the role.</li>
<li>Check dropdowns such as phone country and location, which are easy to mis-set.</li>
<li>Keep your answers to the common questions (right to work, notice period, salary range) consistent across applications.</li>
<li>If there is a cover letter box, a short, specific note beats a generic page.</li>
</ul>
"""),
    ('autofill-nhs-jobs-trac', 'Is there an autofill for NHS Jobs and TRAC applications?',
     'Yes: Snapply is a Chrome extension that fills NHS Jobs and TRAC application forms from your CV — personal details, employment history, education and saved answers. You check each section and submit yourself.',
     """
<p><b>Short answer: yes.</b> <a href="/?utm_source=guide">Snapply</a> is a free Chrome extension that fills NHS application forms on <b>NHS Jobs</b> and <b>TRAC</b> (apps.trac.jobs) from your CV.</p>
<h2>What it fills</h2>
<ul>
<li>Personal and contact details</li>
<li><b>Employment history</b> — each job as its own row, with start and end dates in the format the form accepts, and your current job marked as current</li>
<li><b>Education and qualifications</b> — one row per qualification, with institution, subject, grade and date</li>
<li>Training and certificates from your CV</li>
<li>Questions you have answered before, such as notice period or right to work (legal questions are only suggested — you confirm them)</li>
</ul>
<h2>What it does not do</h2>
<ul>
<li>It never presses submit — you check every section first.</li>
<li>It never fills equality monitoring, disability or other personal questions on its own.</li>
<li>It never puts your details into referee or employer contact fields.</li>
</ul>
<h2>How to use it</h2>
<ol>
<li>Add Snapply to Chrome and upload your CV once.</li>
<li>Open the TRAC or NHS Jobs application and go to a section, for example Employment history.</li>
<li>Press <b>“Fill this page”</b> in the Snapply panel, check the rows, then press the site’s own Save and Continue.</li>
</ol>
<p>The supporting information box is still best written by you against the person specification — see our <a href="nhs-supporting-statement">NHS supporting statement guide</a>. Snapply can draft it only from your real CV, and you edit it before using it.</p>
<p>More on the forms themselves: <a href="trac-job-applications">TRAC applications</a> and <a href="nhs-jobs-application-form">NHS Jobs application form</a>.</p>
"""),
    ('autofill-workday-applications', 'How to autofill Workday job applications',
     'Workday asks for your whole CV again on every employer’s site. Snapply fills My Information and My Experience — every job, education entry and date — from your CV in one click.',
     """
<p>Workday is used by many large UK employers, and each one has its own careers site and account. The slow part is <b>My Experience</b>, where every job and qualification has to be typed into separate boxes with dates.</p>
<h2>Options</h2>
<ul>
<li><b>Workday’s own CV upload</b> pre-fills some fields, but it often misses or mixes up jobs and dates, so you still check every entry.</li>
<li><b>Browser autofill</b> fills name, email and phone, but not the experience or education rows.</li>
<li><b>Snapply</b> (Chrome extension) fills My Information and the whole My Experience page — every job and education entry, with dates Workday accepts — and attaches your CV. Questions you answered before are filled from your saved answers.</li>
</ul>
<h2>Using Snapply on Workday</h2>
<ol>
<li>Upload your CV to Snapply once.</li>
<li>On each Workday step press <b>“Fill this page”</b>, check the page, then press Workday’s <b>Save and Continue</b>.</li>
<li>On Application Questions, answer anything new once in the Snapply panel — it is remembered for the next employer.</li>
</ol>
<p>Snapply never submits the application and never fills the Voluntary Disclosures or Self Identify pages for you. See also our <a href="workday-job-applications">Workday guide</a>.</p>
"""),
    ('simplify-alternative-uk', 'A Simplify alternative for UK job applications',
     'Looking for a job application autofill extension that works on UK forms such as NHS Jobs, TRAC, Workday and council sites? Here is how Snapply compares and when it fits.',
     """
<p>Several Chrome extensions fill job applications from your CV — Simplify is one of the best known. If you are applying in the <b>UK</b>, the forms you meet are often different: NHS Jobs and TRAC, council and university systems, Workday sites of UK employers, and small employers’ own forms.</p>
<h2>What Snapply is built for</h2>
<ul>
<li><b>UK forms:</b> NHS Jobs and TRAC employment and education rows, Workday, Greenhouse, Lever, Ashby, Workable, Teamtailor and TalentLink, plus unfamiliar forms where it recognises the fields it can.</li>
<li><b>UK questions:</b> right to work, sponsorship, notice period, salary range — answered once and reused, with legal answers always confirmed by you.</li>
<li><b>Honest AI:</b> cover letters and supporting statements written only from your real CV; anything it cannot back up is cut.</li>
<li><b>Privacy:</b> equality, disability and legal answers and referee details stay in your browser.</li>
<li><b>You stay in control:</b> it never presses submit.</li>
</ul>
<h2>Price</h2>
<p>Snapply is free to try on one application a month. Pro plans (from £3.99 a week) add unlimited applications and cover letters.</p>
<p>Whichever tool you use, check every page before submitting — see <a href="autofill-job-applications">how to autofill job applications safely</a>.</p>
"""),
    ('best-way-to-fill-job-applications-uk', 'The fastest way to fill in job applications in the UK',
     'A practical comparison of the ways to stop retyping your CV into every UK application form: browser autofill, a master document and job application autofill extensions.',
     """
<p>UK job seekers often fill in dozens of application forms, each asking for the same details, work history and questions. These are the main ways to speed that up, from simplest to most automatic.</p>
<h2>1. Browser autofill (free, built in)</h2>
<p>Fills name, email, phone and address. Does not fill work history, education, uploads or questions.</p>
<h2>2. A master document (free)</h2>
<p>One document with every job’s dates and duties, qualifications, referees and your standard answers. Reliable, but you still copy and paste every field.</p>
<h2>3. A job application autofill extension</h2>
<p>Reads your CV and fills the long parts of the form. <a href="/?utm_source=guide">Snapply</a> is one built for UK forms: it fills contact details, every job and qualification row (NHS Jobs, TRAC, Workday and more), attaches your CV and reuses answers you gave before. It never submits for you and never fills equality or legal questions on its own. Try it free on one application.</p>
<h2>What still needs you</h2>
<ul>
<li>Tailoring the supporting statement or cover letter to the advert (<a href="uk-cover-letter">cover letter guide</a>).</li>
<li>Eligibility and legal declarations.</li>
<li>A final check of every page before you submit.</li>
</ul>
"""),
    ('apply-for-jobs-faster', 'How to apply for more jobs in less time',
     'A practical system for UK job seekers: reusable answers, tailored CVs and fewer repeated forms.',
     """
<p>Applying for jobs in the UK often means typing the same details into dozens of different forms. A simple system saves hours each week without making your applications generic.</p>
<h2>1. Keep a master document</h2>
<p>Store everything forms ask for in one place: dates of each job, employer addresses, qualifications with grades and dates, referees, your notice period and salary expectations. Copying from one source also keeps your applications consistent.</p>
<h2>2. Write reusable answers — then tailor them</h2>
<p>Draft your best examples once: a STAR example for each common competency, a short “about me”, and answers to eligibility questions. For each application, adapt the first and last sentences to the advert rather than starting from a blank page.</p>
<h2>3. Tailor the parts that matter</h2>
<p>Spend your time on what shortlisters read closely: the supporting statement or cover letter, and the top of your CV. Match them to the advert’s essential criteria.</p>
<h2>4. Track everything</h2>
<p>Keep a list of each application: employer, role, date, login email, closing date and status. It makes follow-ups and interview preparation much easier.</p>
<h2>5. Automate the repetitive part</h2>
<p>Tools such as Snapply fill the repeated fields — personal details, work history, saved answers and your CV upload — from your own CV, so you spend your time on the questions that need real thought. Always review the form before you submit.</p>
"""),
    ('how-to-fill-in-a-job-application-form', 'How to fill in a job application form (UK)',
     'A section-by-section walk through a typical UK job application form: personal details, employment history, education, questions, references and declarations.',
     """
<p>Many UK employers ask for an application form instead of, or as well as, a CV. The sections are similar on most forms, whether it is NHS Jobs, TRAC, the Civil Service, a council or a company using Workday. Shortlisters compare candidates on the form, so a complete and accurate one matters.</p>
<h2>Before you start</h2>
<ul>
<li>Read the advert, job description and person specification, and note the closing date.</li>
<li>Have your CV, dates of each job, qualifications with grades and dates, and two referees’ details to hand.</li>
<li>Write long answers in a document first and paste them in, so a timeout does not lose your work.</li>
</ul>
<h2>1. Personal details</h2>
<p>Name, contact details and address. Use an email address you check often and a phone number you will answer. Check spelling — recruiters will use these to invite you to interview.</p>
<h2>2. Employment history</h2>
<p>List jobs most recent first, with employer, job title, start and end dates (usually month and year) and a short summary of duties. Many forms ask for the reason for leaving (see <a href="reason-for-leaving">how to answer reason for leaving</a>) and want gaps explained (see <a href="employment-gaps">explaining gaps</a>). Make the dates match your CV exactly.</p>
<h2>3. Education and qualifications</h2>
<p>Add each qualification with the subject, grade, place of study and date. Include professional registrations and memberships where the role asks for them.</p>
<h2>4. Supporting information or questions</h2>
<p>This is the part shortlisters read most closely. Answer against the person specification, one example per criterion (see the <a href="nhs-supporting-statement">supporting statement guide</a> and the <a href="star-method-competency-questions">STAR method</a>). Keep within the word limit.</p>
<h2>5. Eligibility, references and declarations</h2>
<ul>
<li>Right to work: answer honestly; you will usually be asked for evidence later (<a href="right-to-work-questions">right to work questions</a>).</li>
<li>References: usually your current or most recent employer (<a href="job-references-uk">references guide</a>).</li>
<li>Equality monitoring is normally optional and kept separate from shortlisting (<a href="equality-monitoring-forms">equality forms</a>).</li>
<li>Declarations are legal statements — read them yourself before ticking.</li>
</ul>
<h2>Final check</h2>
<p>Read every page before you press submit: dates, job titles, attachments and spelling. Tools such as Snapply can fill the repeated sections (personal details, every job and qualification, your CV upload) from your CV, but you should always check the result and submit it yourself.</p>
"""),
    ('healthcare-assistant-application', 'Healthcare assistant (HCA) application tips',
     'How to apply for healthcare assistant and care support worker jobs on NHS Jobs and TRAC: what shortlisters look for and how to show it without direct experience.',
     """
<p>Healthcare assistant (HCA) and healthcare support worker posts are often advertised on NHS Jobs or TRAC, usually at Band 2 or Band 3. Many attract a large number of applications, so a clear, specific application helps you stand out.</p>
<h2>1. Read the person specification</h2>
<p>Typical essential criteria include good communication, kindness and respect for patients, teamwork, basic literacy and numeracy, and a willingness to complete training such as the Care Certificate. Check which criteria are assessed on the application form and answer those first.</p>
<h2>2. Show care values with real examples</h2>
<p>You do not always need paid care experience. Examples from retail, hospitality, volunteering or caring for a relative can show the same values: patience with a distressed customer, keeping someone’s dignity, following procedures, working shifts in a team. Use a short STAR structure for each (<a href="star-method-competency-questions">STAR method</a>).</p>
<h2>3. Mention relevant training and checks</h2>
<ul>
<li>Care Certificate, first aid, manual handling or basic life support if you have them.</li>
<li>Any previous enhanced DBS check (the employer will normally request a new one).</li>
<li>Flexibility for shifts, nights and weekends if the advert asks for it — only if it is true.</li>
</ul>
<h2>4. Get the employment history right</h2>
<p>NHS forms ask for every job with dates and reasons for leaving, and they check gaps. Make dates match your CV and explain gaps briefly (<a href="employment-gaps">explaining gaps</a>).</p>
<h2>5. Apply to several trusts, tailored</h2>
<p>Posts close early when they get many applications, so apply promptly. Tailor the supporting information to each trust’s values and person specification rather than pasting the same text. Repeated sections like employment history and education are the same every time — Snapply can fill those on NHS Jobs and TRAC from your CV so you can spend your time on the supporting statement. Check each section and submit it yourself.</p>
"""),
    ('retail-job-application', 'How to apply for retail jobs in the UK',
     'What retail employers look for on an application form, how to show customer service without retail experience, and how to answer availability questions.',
     """
<p>Shop, supermarket and store jobs usually use short online application forms. Many ask the same things: your details, availability, right to work, recent jobs and a few questions about customer service.</p>
<h2>1. Be clear about your availability</h2>
<p>Retail rotas often include evenings, weekends and seasonal peaks. Many forms ask which days and hours you can work. Give an honest, specific answer — it is one of the first things a store manager checks.</p>
<h2>2. Show customer service with real examples</h2>
<p>You do not need shop experience. Helping people in hospitality, volunteering, sport, school or caring for someone all count. Pick one example and describe what you did and how it helped (see <a href="star-method-competency-questions">the STAR method</a>).</p>
<h2>3. Mention reliability</h2>
<p>Managers want people who turn up on time and cover shifts. If you have a good attendance record, a previous job you held for a long time, or responsibility for opening or closing, say so.</p>
<h2>4. Common questions</h2>
<ul>
<li><b>Why do you want to work here?</b> Something specific about the shop or its products, not just “I need a job” (<a href="why-do-you-want-this-job">how to answer</a>).</li>
<li><b>Right to work:</b> answer accurately; you will be asked for proof (<a href="right-to-work-questions">guide</a>).</li>
<li><b>References:</b> a previous manager, teacher or volunteer coordinator (<a href="job-references-uk">guide</a>).</li>
</ul>
<h2>5. Apply to several stores</h2>
<p>Store roles fill quickly, especially before Christmas. Apply early and to several employers. Snapply can fill your details, work history and the answers you have saved from your CV, so each extra application takes minutes; you check every page and press submit yourself.</p>
"""),
    ('warehouse-job-application', 'Warehouse job applications: what to put',
     'How to fill in warehouse and logistics job applications: shifts, physical requirements, safety and the questions most forms ask.',
     """
<p>Warehouse, picking, packing and delivery roles are often advertised through employers’ own sites and recruitment agencies. Forms are usually short, but they screen hard on a few points.</p>
<h2>1. Shifts and travel</h2>
<p>Many warehouses run early, late, night or rotating shifts, and some sites are outside town centres. Say which shifts you can do and how you will get there — reliability is the main thing they assess.</p>
<h2>2. Safety and physical work</h2>
<p>Expect questions about lifting, standing for long periods and following safety procedures. Answer honestly. Mention any relevant training, such as manual handling, first aid or a forklift licence, only if you hold it.</p>
<h2>3. Speed and accuracy</h2>
<p>Picking roles often measure productivity. Examples of working to targets, scanning or checking stock, or keeping accurate records in any job show the right skills.</p>
<h2>4. Right to work and documents</h2>
<p>You will usually need to prove your right to work before starting (<a href="right-to-work-questions">guide</a>). Agencies may also ask for bank details and National Insurance number at registration — only give these to an agency or employer you have checked is genuine.</p>
<h2>5. Apply quickly</h2>
<p>Seasonal warehouse roles fill fast. Keep a short CV with dates of every job and fill applications promptly. Snapply fills the repeated parts of each form from your CV; you review everything and submit it yourself.</p>
"""),
    ('teaching-assistant-application', 'Teaching assistant application tips (UK)',
     'How to write a teaching assistant application: what schools look for, safeguarding questions, and how to show experience with children.',
     """
<p>Teaching assistant (TA) and learning support roles are advertised by schools, local councils and multi-academy trusts, often using a standard application form rather than a CV.</p>
<h2>1. Read the person specification</h2>
<p>Schools shortlist against the person specification. Common criteria include working with children, supporting learning, teamwork with teachers, good literacy and numeracy, and a commitment to safeguarding. Address each criterion in your supporting statement.</p>
<h2>2. Show experience with children</h2>
<p>Paid TA experience is not always required. Volunteering in schools, youth groups, coaching, childcare or being a parent helper can all count. Give specific examples: what you did with a child or group and what changed.</p>
<h2>3. Safeguarding is essential</h2>
<p>School forms include safeguarding sections and declarations, and the role will need an enhanced DBS check. Complete these yourself, carefully and honestly. Explain any gaps in your employment history — schools are required to check them (<a href="employment-gaps">explaining gaps</a>).</p>
<h2>4. Qualifications</h2>
<p>List your GCSEs (especially English and maths) and any relevant qualifications, such as a Level 2 or 3 Certificate in Supporting Teaching and Learning, with grades and dates.</p>
<h2>5. Tailor each statement</h2>
<p>Mention the school’s age range, specialism or values. Snapply can fill your personal details, employment history and education from your CV so you can spend your time on the supporting statement; you check the form and submit it yourself.</p>
"""),
    ('council-job-application', 'How to apply for council jobs',
     'Local council job applications explained: application forms, person specifications, behaviours, references and what happens after you apply.',
     """
<p>UK local councils recruit for hundreds of roles — admin, social care, housing, planning, waste, finance and more. Most use an online application form and shortlist against a person specification.</p>
<h2>1. Use the job description and person specification</h2>
<p>The person specification lists essential and desirable criteria, and often says which are assessed at application. Use them as the structure for your supporting statement and give one example for each (see the <a href="star-method-competency-questions">STAR method</a>).</p>
<h2>2. Complete employment history fully</h2>
<p>Councils usually ask for full employment history with dates, reasons for leaving and an explanation of gaps (<a href="employment-history-application-form">employment history guide</a>). Make the dates match your CV.</p>
<h2>3. Values and behaviours</h2>
<p>Many councils publish values or a behaviours framework. Show them through examples rather than repeating the words.</p>
<h2>4. Checks and references</h2>
<p>Expect references covering recent employment, and for some roles a DBS check. Equality monitoring is normally separate from shortlisting (<a href="equality-monitoring-forms">equality forms</a>).</p>
<h2>5. Deadlines</h2>
<p>Council posts have fixed closing dates, and some close early when they get many applications. Apply in good time. Snapply fills the repeated sections of each form from your CV; you review and submit it yourself.</p>
"""),
    ('first-job-application-no-experience', 'Applying for your first job with no experience',
     'How to fill in a job application when you have no work experience: what to write in employment history, skills and supporting questions.',
     """
<p>Everyone starts somewhere. Employers hiring for entry-level roles know you may not have a work history — they are looking for reliability, willingness to learn and the right attitude.</p>
<h2>1. Employment history: use what you have</h2>
<p>If the form asks for jobs, include part-time work, volunteering, work experience placements or helping in a family business. If you have none, say so honestly and use the education and skills sections to show what you can do.</p>
<h2>2. Skills with real examples</h2>
<p>Teamwork from sport or school projects, communication from presentations or clubs, responsibility from caring for someone or managing your time around study. One short, specific example beats a list of adjectives.</p>
<h2>3. Education</h2>
<p>List your school, college or training with subjects, grades (or predicted grades) and dates. Mention any certificates, such as first aid or food hygiene.</p>
<h2>4. Why this job</h2>
<p>Say what interests you about the employer and what you want to learn (<a href="why-do-you-want-this-job">how to answer</a>). Keep it short and genuine.</p>
<h2>5. References</h2>
<p>A teacher, tutor, coach or volunteer coordinator is fine for a first job — ask them first (<a href="job-references-uk">references guide</a>).</p>
<p>Once your details are in a CV, Snapply can fill them into each application form so you can apply to more jobs; you check every page and press submit yourself.</p>
"""),
    ('care-worker-application', 'How to apply for care worker jobs (UK)',
     'Care worker and support worker applications: what care providers look for, how to show care values without experience, and the checks to expect.',
     """
<p>Domiciliary care, residential care and supported living providers recruit care and support workers all year. Applications are usually short, but providers look closely at values, reliability and honesty.</p>
<h2>1. Show care values with real examples</h2>
<p>Kindness, patience, respect and dignity matter more than paid experience. Examples from caring for a relative, volunteering, retail or hospitality all count — describe what you did and how the person felt afterwards (see <a href="star-method-competency-questions">the STAR method</a>).</p>
<h2>2. Be clear about availability and travel</h2>
<p>Care rotas include early mornings, evenings and weekends. Home care roles often need a driving licence and access to a car. Say honestly what you can do.</p>
<h2>3. Training and checks</h2>
<ul>
<li>Mention any training you have, such as the Care Certificate, first aid, manual handling or medication awareness.</li>
<li>Care roles need an enhanced DBS check, and providers check your employment history and references. Explain any gaps briefly (<a href="employment-gaps">explaining gaps</a>).</li>
<li>Answer right to work questions accurately (<a href="right-to-work-questions">right to work</a>).</li>
</ul>
<h2>4. Apply to several providers</h2>
<p>Many people apply to several care providers at once. Snapply fills your details, employment history and saved answers from your CV on each form; you check every page and submit it yourself. See also the <a href="healthcare-assistant-application">healthcare assistant guide</a> for NHS roles.</p>
"""),
    ('receptionist-job-application', 'Receptionist job applications: what to write',
     'How to apply for receptionist and front desk jobs: the skills employers look for, examples to use and common application questions.',
     """
<p>Receptionists work in offices, GP surgeries, hotels, gyms, schools and salons. Employers want someone organised, calm and good with people — and the application is your first chance to show it.</p>
<h2>1. Skills to evidence</h2>
<ul>
<li><b>Communication:</b> greeting visitors, answering calls, passing on messages accurately.</li>
<li><b>Organisation:</b> managing bookings, diaries or a busy front desk.</li>
<li><b>IT:</b> email, booking systems, spreadsheets — name the ones you have used.</li>
<li><b>Discretion:</b> handling personal information carefully, especially in healthcare.</li>
</ul>
<h2>2. Give specific examples</h2>
<p>“I handled up to 60 calls a day and managed the appointment diary for three staff” says more than “good communication skills”. Use real numbers only if you are sure of them.</p>
<h2>3. Common questions</h2>
<ul>
<li>Why do you want this job? (<a href="why-do-you-want-this-job">how to answer</a>)</li>
<li>Availability and notice period (<a href="notice-period-question">notice period</a>)</li>
<li>Salary expectations (<a href="salary-expectations-question">salary question</a>)</li>
</ul>
<p>Snapply fills the repeated parts of each application — contact details, work history, saved answers and your CV upload — so you can focus on these questions. You review everything and submit it yourself.</p>
"""),
    ('customer-service-job-application', 'Customer service job applications: tips and examples',
     'How to apply for customer service and call centre jobs in the UK, with example answers for the questions employers ask most.',
     """
<p>Customer service roles — in contact centres, shops, banks, utilities and online businesses — are among the most advertised jobs in the UK. Most applications ask similar questions.</p>
<h2>1. “Tell us about a time you dealt with a difficult customer”</h2>
<p>Use <a href="star-method-competency-questions">STAR</a>: what happened, what you needed to do, what <i>you</i> did (listened, apologised, solved or escalated), and the outcome. Keep it calm and factual.</p>
<h2>2. Show you can work to targets</h2>
<p>Contact centres often measure call times, satisfaction scores or sales. If you have worked to targets anywhere, say how you met them.</p>
<h2>3. Shifts and working from home</h2>
<p>Many roles include evenings and weekends, and some are remote or hybrid. Be clear about your availability and, for home working, whether you have a quiet space and a reliable internet connection.</p>
<h2>4. Apply widely, but tailor the first lines</h2>
<p>Big employers hire in waves. Snapply fills your details, employment history and saved answers from your CV on each form, so you can apply to more roles and spend your time tailoring the answers that matter. You always check and submit yourself.</p>
"""),
    ('cleaning-job-application', 'How to apply for cleaning jobs',
     'Cleaning and housekeeping job applications: what employers look for, how to describe your experience and the checks some roles need.',
     """
<p>Cleaning jobs range from offices and schools to hospitals, hotels and private homes. Applications are often short, but employers want reliable people they can trust in their buildings.</p>
<h2>1. Reliability and trust</h2>
<p>Mention long periods in previous jobs, good attendance and any experience working unsupervised or holding keys. A reference from a recent employer helps (<a href="job-references-uk">references guide</a>).</p>
<h2>2. Experience and training</h2>
<p>Describe the kinds of places you have cleaned and the tasks you did. Mention relevant training if you have it, such as COSHH (handling cleaning chemicals) or infection control in healthcare settings.</p>
<h2>3. Hours and checks</h2>
<ul>
<li>Many cleaning shifts are early morning or evening — say which hours suit you.</li>
<li>Cleaning in schools, care homes or hospitals usually needs a DBS check.</li>
<li>You will need to show your right to work (<a href="right-to-work-questions">guide</a>).</li>
</ul>
<p>Snapply fills the repeated details on each application from your CV; you check every page and submit it yourself.</p>
"""),
    ('nursery-job-application', 'Nursery and early years job applications',
     'How to apply for nursery practitioner and early years jobs: qualifications, safeguarding, and how to show your experience with young children.',
     """
<p>Nurseries, pre-schools and childminding settings recruit early years practitioners and assistants. Applications focus on your qualifications, your experience with young children and safeguarding.</p>
<h2>1. Qualifications</h2>
<p>Many roles ask for an early years qualification at Level 2 or Level 3 — say exactly which one you hold and when you completed it. Apprenticeship and trainee roles are available if you are not qualified yet. Paediatric first aid is often required or valued.</p>
<h2>2. Experience with children</h2>
<p>Placements, volunteering, babysitting or being a parent helper can all count. Describe specific activities you led and how you supported children’s learning, play or wellbeing.</p>
<h2>3. Safeguarding</h2>
<p>Expect questions about safeguarding and an enhanced DBS check. Complete safeguarding declarations carefully yourself, and explain any gaps in your employment history (<a href="employment-gaps">explaining gaps</a>).</p>
<h2>4. Why this setting</h2>
<p>Mention something specific about the nursery’s approach or values. Snapply fills your personal details, employment history and education from your CV, so you can spend more time on this part; you check and submit everything yourself.</p>
"""),
    ('security-officer-application', 'Security officer job applications (UK)',
     'How to apply for security officer and door supervisor jobs: SIA licence, screening, shift patterns and what to put on the form.',
     """
<p>Security officer, door supervisor and CCTV roles in the UK usually require a licence from the Security Industry Authority (SIA), and employers screen applicants carefully.</p>
<h2>1. Your SIA licence</h2>
<p>Say which SIA licence you hold (for example Security Guarding, Door Supervision or CCTV) and its expiry date. If you are still training, say when you expect to receive it.</p>
<h2>2. Screening and employment history</h2>
<p>Security employers often screen several years of history and need to verify gaps. Give accurate dates for every job and explain gaps briefly (<a href="employment-history-application-form">employment history guide</a>).</p>
<h2>3. Skills to evidence</h2>
<ul>
<li>Staying calm and resolving conflict.</li>
<li>Following procedures, writing clear incident reports.</li>
<li>Customer service — many sites are public-facing.</li>
</ul>
<h2>4. Shifts</h2>
<p>Night, weekend and long shifts are common. Be clear about what you can work. Snapply fills the repeated parts of each form from your CV; you check and submit it yourself.</p>
"""),
    ('delivery-driver-application', 'Delivery driver job applications: what to include',
     'Applying for delivery driver and courier jobs: licence details, driving history, shifts and the questions most forms ask.',
     """
<p>Delivery and courier roles are advertised by retailers, parcel companies, food delivery firms and agencies. Employers check your licence and reliability first.</p>
<h2>1. Licence and driving history</h2>
<p>Give your licence category (for example B for vans up to 3.5 tonnes) and how long you have held it. Many employers ask about penalty points and may check your record — answer accurately.</p>
<h2>2. Employed, agency or self-employed</h2>
<p>Read the advert carefully: some roles are employed, some through agencies, and some are self-employed with your own vehicle. The application questions differ for each.</p>
<h2>3. Skills and examples</h2>
<ul>
<li>Time management and planning routes.</li>
<li>Customer service on the doorstep.</li>
<li>Safe loading and lifting.</li>
</ul>
<h2>4. Availability</h2>
<p>Peak seasons such as Christmas need extra drivers, and shifts can start early. Snapply fills your details and work history from your CV on each application; you check every page and submit it yourself.</p>
"""),
    ('hospitality-job-application', 'Hospitality job applications: bar, restaurant and hotel jobs',
     'How to apply for bar, waiting, kitchen and hotel jobs in the UK: availability, customer service examples and what managers look for.',
     """
<p>Pubs, restaurants, cafés and hotels hire all year, with peaks in summer and before Christmas. Managers read applications quickly, so make the key points easy to find.</p>
<h2>1. Availability first</h2>
<p>Evenings, weekends and bank holidays are the busiest shifts. Say clearly which days and times you can work.</p>
<h2>2. Customer service and teamwork</h2>
<p>Give a short example of serving customers under pressure, or working as part of a busy team. No hospitality experience? Retail, volunteering or events work show the same skills.</p>
<h2>3. Certificates</h2>
<p>Mention food hygiene certificates, a personal licence (for selling alcohol), or barista training if you have them.</p>
<h2>4. Apply to several places</h2>
<p>Hospitality roles fill fast. Snapply fills your contact details, work history and saved answers from your CV on each application form; you check it and press submit yourself. For a first job, see <a href="first-job-application-no-experience">applying with no experience</a>.</p>
"""),
    ('graduate-scheme-application-timeline', 'Graduate scheme application timeline (UK)',
     'When to apply for UK graduate schemes: when applications open, why applying early matters, and how to plan dozens of applications in your final year.',
     """
<p>Many large UK employers open graduate scheme applications in the autumn of your final year, and some keep them open until well into the new year. Others recruit all year round. The exact dates vary by employer and sector, so always check each employer’s own careers site.</p>
<h2>Why applying early matters</h2>
<p>Many schemes recruit on a <b>rolling basis</b>: they assess applications as they arrive and can close early once places are filled. An application in October is often reviewed before one sent the day before the deadline.</p>
<h2>A simple plan</h2>
<ol>
<li><b>Summer before final year:</b> shortlist sectors and employers, update your CV, gather dates for your education and any work experience.</li>
<li><b>Autumn:</b> apply to the schemes you want most first, while you have time to tailor each answer.</li>
<li><b>Winter:</b> online tests, video interviews and assessment centres often overlap — keep a calendar.</li>
<li><b>Spring onwards:</b> keep applying; smaller employers and SMEs often recruit later, and some schemes reopen.</li>
</ol>
<h2>Keep track of everything</h2>
<p>Use a tracker for employer, deadline, stage and login (try our <a href="graduate-application-tracker">free application tracker</a>). Snapply fills the repeated parts of each form — personal details, education with grades and dates, work experience and your CV upload — so you can spend your time on the motivation questions.</p>
"""),
    ('graduate-online-tests', 'Graduate online tests: numerical, verbal and situational judgement',
     'What to expect from graduate scheme online tests — numerical, verbal, logical and situational judgement tests — and how to prepare.',
     """
<p>After the application form, many graduate employers use online assessments to shortlist. The most common types are:</p>
<ul>
<li><b>Numerical reasoning:</b> percentages, ratios and reading data from tables and charts, usually timed.</li>
<li><b>Verbal reasoning:</b> reading a short passage and deciding whether statements are true, false or cannot be determined.</li>
<li><b>Logical or inductive reasoning:</b> spotting the rule in a sequence of shapes or patterns.</li>
<li><b>Situational judgement tests (SJTs):</b> choosing how you would respond to realistic workplace scenarios, often based on the employer’s values.</li>
</ul>
<h2>How to prepare</h2>
<ul>
<li>Practise with free sample tests — your university careers service usually has access to some.</li>
<li>Read the instructions carefully and note whether a calculator is allowed.</li>
<li>Take tests somewhere quiet, with a stable internet connection, in one sitting.</li>
<li>For SJTs, read the employer’s values first: answers should reflect them.</li>
</ul>
<h2>Timing</h2>
<p>Invitations often arrive soon after you apply and may have a deadline of a few days, so don’t apply to everything in the same week. A <a href="graduate-application-tracker">tracker</a> helps you see what is due.</p>
"""),
    ('graduate-video-interview', 'Pre-recorded video interviews for graduate jobs',
     'How to prepare for one-way video interviews in graduate recruitment: common questions, set-up and how to structure answers.',
     """
<p>Many graduate schemes use a pre-recorded (one-way) video interview after the online tests. You see a question on screen, get a short time to think, then record your answer — there is no interviewer on the call.</p>
<h2>Common questions</h2>
<ul>
<li>Why do you want to join this scheme and this company?</li>
<li>Tell us about a time you worked in a team / solved a problem / showed leadership.</li>
<li>What do you know about our business and its competitors?</li>
</ul>
<h2>How to answer</h2>
<p>Use <a href="star-method-competency-questions">STAR</a> for example-based questions and keep to the time limit — a clear two-minute answer beats a rushed one. For motivation questions, link something specific about the employer to your own interests and experience (<a href="why-do-you-want-this-job">why this job</a>).</p>
<h2>Set-up</h2>
<ul>
<li>Quiet room, plain background, light in front of you, camera at eye level.</li>
<li>Use the practice question if one is offered.</li>
<li>Have brief notes nearby, but look at the camera, not the notes.</li>
</ul>
"""),
    ('assessment-centre-tips', 'Assessment centre tips for graduates',
     'What happens at a graduate assessment centre — group exercises, case studies, presentations and interviews — and how to do well.',
     """
<p>The assessment centre is usually the final stage of a graduate scheme. It may be in person or online and often lasts half a day to a full day.</p>
<h2>Typical exercises</h2>
<ul>
<li><b>Group exercise:</b> you discuss a problem with other candidates. Assessors look at how you contribute, listen and help the group reach a decision — not at who talks most.</li>
<li><b>Case study or in-tray exercise:</b> analyse information and make recommendations under time pressure.</li>
<li><b>Presentation:</b> sometimes prepared in advance, sometimes on the day.</li>
<li><b>Interview:</b> competency or strengths-based questions (<a href="strengths-based-questions">strengths-based questions</a>).</li>
</ul>
<h2>How to prepare</h2>
<ul>
<li>Re-read your application form — interviewers often ask about what you wrote.</li>
<li>Know the business: products, customers, recent news and the scheme structure.</li>
<li>Practise explaining your reasoning out loud and summarising clearly.</li>
<li>Treat everyone you meet, including other candidates, with courtesy.</li>
</ul>
"""),
    ('strengths-based-questions', 'Strengths-based interview questions: how to answer',
     'Strengths-based questions are common in graduate recruitment. Learn what they look like and how to answer naturally and honestly.',
     """
<p>Some graduate employers use <b>strengths-based</b> questions instead of, or as well as, competency questions. Instead of “Describe a time when…”, they ask what you enjoy and do naturally well.</p>
<h2>Examples</h2>
<ul>
<li>What energises you?</li>
<li>What do you find easy that others find difficult?</li>
<li>Do you prefer starting tasks or finishing them?</li>
<li>When did you last learn something new? How did it feel?</li>
</ul>
<h2>How to answer</h2>
<ul>
<li><b>Be honest:</b> there is rarely a single right answer; employers look for a good fit with the role.</li>
<li><b>Give a short example</b> to back up what you say.</li>
<li><b>Show enthusiasm</b> where it is genuine — assessors notice energy and engagement.</li>
<li>Answers often come quickly, so reflect beforehand on what you enjoy in your studies, jobs and activities.</li>
</ul>
<p>For example-based questions, use the <a href="star-method-competency-questions">STAR method</a>.</p>
"""),
    ('graduate-jobs-with-a-2-2', 'Applying for graduate jobs with a 2:2',
     'Graduate jobs and schemes that may accept a 2:2, and how to strengthen your application when you don’t meet a 2:1 requirement.',
     """
<p>Many graduates worry that a 2:2 rules them out. Some large employers ask for a 2:1, but many do not set a degree classification requirement, and others look at the whole application.</p>
<h2>Where to look</h2>
<ul>
<li>Employers that state no minimum classification, or that use “contextual recruitment”.</li>
<li>Small and medium-sized employers, which often recruit graduates outside formal schemes.</li>
<li>Graduate-entry jobs (not just schemes) and roles with structured training.</li>
<li>Public sector and some professional training routes — always check the current entry requirements.</li>
</ul>
<h2>Strengthen your application</h2>
<ul>
<li>Lead with relevant experience: part-time jobs, internships, volunteering, projects.</li>
<li>Show skills with real examples (<a href="star-method-competency-questions">STAR</a>).</li>
<li>If there were mitigating circumstances, some employers let you explain them — keep it brief and factual.</li>
<li>Never misstate your grade: degrees are checked.</li>
</ul>
<p>Applying more widely means more forms. Snapply fills the repeated parts from your CV so you can focus on tailoring each answer.</p>
"""),
    ('internship-placement-applications', 'Internship and placement year applications',
     'How to apply for summer internships, spring weeks and placement years in the UK: timelines, forms and what employers look for.',
     """
<p>Internships, spring insight programmes and placement years are a common route into graduate jobs — some employers recruit a large share of their graduates from former interns.</p>
<h2>Timelines</h2>
<p>Applications for large employers’ internships and placements often open in the autumn, a year or more before the start date, and may close early. Spring insight weeks are usually aimed at first-year students. Check each employer’s careers site and your university careers service.</p>
<h2>The application</h2>
<p>Expect the same steps as graduate schemes: an application form with education and experience, motivation questions, online tests and sometimes a video interview (<a href="graduate-online-tests">online tests</a>, <a href="graduate-video-interview">video interviews</a>).</p>
<h2>What to highlight</h2>
<ul>
<li>Your modules, projects and grades so far.</li>
<li>Part-time work, societies, volunteering and personal projects.</li>
<li>Why this sector and this employer — be specific.</li>
</ul>
<p>Students often apply to many programmes. Snapply fills your details, education and experience from your CV on each form; you check and submit every application yourself.</p>
"""),
    ('graduate-cover-letter', 'Graduate cover letter: a simple structure',
     'How to write a cover letter as a graduate with little work experience: a clear structure, what to include and what to leave out.',
     """
<p>As a graduate, your cover letter shows how your degree, projects and experience match the role — even if you haven’t had a graduate job before.</p>
<h2>Structure</h2>
<ol>
<li><b>Opening:</b> the role, and one sentence on why you are a strong fit.</li>
<li><b>Evidence:</b> two short paragraphs linking the job’s key requirements to your degree, projects, part-time work or activities, with specific examples.</li>
<li><b>Why this employer:</b> something specific — a product, project, value or training programme.</li>
<li><b>Close:</b> thank them and say you would welcome an interview.</li>
</ol>
<h2>Tips</h2>
<ul>
<li>Keep it under one page; don’t repeat your whole CV.</li>
<li>Transferable skills from retail, hospitality or societies count when you give real examples.</li>
<li>Only claim what you can talk about in an interview.</li>
</ul>
<p>See also the <a href="uk-cover-letter">UK cover letter guide</a>. Snapply can draft a cover letter using only the experience in your real CV, which you then edit and approve.</p>
"""),
    ('civil-service-fast-stream-application', 'Civil Service Fast Stream application: how it works',
     'An overview of the Civil Service Fast Stream application process — online tests, assessments and how to prepare — with links to official guidance.',
     """
<p>The Civil Service Fast Stream is the UK Civil Service’s graduate leadership programme, with several schemes across policy, operations, digital, finance, analysis and more. It is very popular, so preparation matters. Always check the official Fast Stream website for the current schemes, eligibility, dates and stages — they can change from year to year.</p>
<h2>The usual shape of the process</h2>
<ol>
<li><b>Online application</b> with eligibility questions and scheme preferences.</li>
<li><b>Online tests</b>, which in past years have included situational judgement and reasoning tests (<a href="graduate-online-tests">how to prepare for online tests</a>).</li>
<li><b>Further assessments</b> such as video interviews or written exercises (<a href="graduate-video-interview">video interviews</a>).</li>
<li><b>A final assessment centre</b> with exercises, interviews and sometimes a presentation (<a href="assessment-centre-tips">assessment centres</a>).</li>
</ol>
<h2>Behaviours and strengths</h2>
<p>The Civil Service uses Success Profiles, which can include behaviours, strengths, ability and experience. Read the behaviours for the role and prepare examples using <a href="star-method-competency-questions">STAR</a>; prepare for <a href="strengths-based-questions">strengths-based questions</a> too.</p>
<h2>Practical tips</h2>
<ul>
<li>Apply early and keep track of test deadlines (<a href="graduate-application-tracker">free tracker</a>).</li>
<li>Read each scheme’s description before ranking your preferences.</li>
<li>See our <a href="civil-service-applications">Civil Service applications guide</a> for general Civil Service jobs.</li>
</ul>
"""),
    ('nhs-graduate-management-scheme-application', 'NHS Graduate Management Training Scheme: applying',
     'How to approach applications to the NHS graduate management training scheme: stages, values, and how to prepare — check the official scheme site for current details.',
     """
<p>The NHS runs a graduate management training scheme for future NHS leaders, with specialisms that have included general management, finance, human resources, health informatics and health analysis. It is competitive, and details change, so always check the official scheme website for current eligibility, specialisms and dates.</p>
<h2>What the process usually involves</h2>
<ol>
<li>An online application with eligibility checks.</li>
<li>Online tests and situational judgement assessments (<a href="graduate-online-tests">online tests</a>).</li>
<li>Further assessments, which may include video or virtual interviews (<a href="graduate-video-interview">video interviews</a>).</li>
<li>A final assessment stage (<a href="assessment-centre-tips">assessment centre tips</a>).</li>
</ol>
<h2>Show the NHS values</h2>
<p>NHS recruitment places strong weight on values such as compassion, respect and working together for patients. Prepare real examples that show these values in action, from work, study, volunteering or caring roles.</p>
<h2>Know why you want to lead in the NHS</h2>
<p>Be ready to explain your motivation and what you know about how the NHS is organised. For other NHS roles, see <a href="nhs-jobs-application-form">the NHS Jobs application form guide</a> and <a href="nhs-supporting-statement">supporting statements</a>.</p>
"""),
    ('teacher-training-application', 'Teacher training applications (UK)',
     'How to apply for teacher training in the UK: the personal statement, school experience, references and interviews.',
     """
<p>Graduates who want to teach can choose from several teacher training routes, including university-led and school-led courses, salaried options and charity-run programmes. In England, most applications go through the official Apply for teacher training service on GOV.UK; other UK nations have their own processes. Check the official guidance for current routes, funding and entry requirements.</p>
<h2>Your personal statement</h2>
<ul>
<li>Explain why you want to teach and why this subject and age group.</li>
<li>Use real experience with young people — school placements, tutoring, coaching, youth work.</li>
<li>Show what you learned from that experience, not just what you did.</li>
</ul>
<h2>Entry requirements</h2>
<p>Requirements usually include a degree and GCSEs (or equivalent) in English and maths, plus science for primary. Check each provider’s requirements and whether they accept equivalency tests.</p>
<h2>References and checks</h2>
<p>You’ll need references, often including one from your university. Teaching also requires an enhanced DBS check and safeguarding questions — complete these carefully yourself.</p>
<h2>Interviews</h2>
<p>Interviews may include a sample lesson or a task with pupils. Prepare a short, clear activity and reflect on how you would adapt it. See also <a href="teaching-assistant-application">teaching assistant applications</a> if you want classroom experience first.</p>
"""),
    ('accountancy-graduate-schemes', 'Accountancy and finance graduate schemes: applying',
     'How to apply for accountancy, audit, tax and finance graduate schemes in the UK: what firms look for, tests, and professional qualifications.',
     """
<p>Accountancy and professional services firms are among the largest graduate recruiters in the UK, with programmes in audit, tax, consulting and deals. Banks, public sector bodies and industry also run finance graduate schemes.</p>
<h2>What firms look for</h2>
<ul>
<li>Numerical ability and attention to detail.</li>
<li>Communication and teamwork — much of the work is client-facing.</li>
<li>Commercial awareness: what the firm does and what’s happening in the business world.</li>
<li>Commitment to studying for a professional qualification alongside work, if the role includes one.</li>
</ul>
<h2>The process</h2>
<p>Typically an application form, online tests (often including numerical and situational judgement — see <a href="graduate-online-tests">online tests</a>), a video interview, then an assessment centre or final interview. Many firms recruit on a rolling basis, so apply early (<a href="graduate-scheme-application-timeline">timeline</a>).</p>
<h2>Entry requirements</h2>
<p>Requirements vary: some firms ask for a minimum degree classification or UCAS points, others don’t. Read each firm’s requirements, and see <a href="graduate-jobs-with-a-2-2">applying with a 2:2</a>.</p>
<h2>Applying to several firms</h2>
<p>Graduates often apply to many firms with similar forms. Snapply fills your details, education and experience from your CV, so you can tailor the motivation questions for each firm.</p>
"""),
    ('law-training-contract-applications', 'Law training contract and SQE route applications',
     'How to approach applications for training contracts, qualifying work experience and vacation schemes at UK law firms.',
     """
<p>Routes to qualifying as a solicitor in England and Wales have changed with the Solicitors Qualifying Examination (SQE), and many firms now offer training contracts or qualifying work experience alongside SQE preparation. Check the Solicitors Regulation Authority (SRA) and each firm’s own pages for current requirements.</p>
<h2>Vacation schemes first</h2>
<p>Many firms recruit a large share of trainees from their vacation schemes. Applications are often due well before the scheme dates, so plan early (<a href="graduate-application-tracker">track your deadlines</a>).</p>
<h2>The application form</h2>
<ul>
<li><b>Why law, why this firm:</b> be specific — practice areas, clients, deals or cases that genuinely interest you.</li>
<li><b>Commercial awareness:</b> show you understand the firm’s clients and the business issues they face.</li>
<li><b>Competency questions:</b> use <a href="star-method-competency-questions">STAR</a> examples from study, work and activities.</li>
<li><b>Attention to detail:</b> errors in a law application are costly. Proofread every answer.</li>
</ul>
<h2>Tests and assessments</h2>
<p>Firms may use situational judgement, critical thinking or written tests, followed by interviews or assessment centres (<a href="assessment-centre-tips">assessment centres</a>).</p>
<p>Use our <a href="application-word-counter">word counter</a> to keep each answer within the limit.</p>
"""),
    ('ats-friendly-cv-uk', 'ATS-friendly CV and cover letter (UK): what actually matters',
     'How applicant tracking systems read your CV and cover letter, how to make them ATS-friendly, and how to avoid a letter that reads as AI-written.',
     """
<p>Most large UK employers use an applicant tracking system (ATS) — software that stores applications, parses CVs and helps recruiters search and shortlist. A human usually still reads your application, so it needs to work for both the system and the person.</p>
<h2>Make your CV easy to parse</h2>
<ul>
<li><b>Simple layout:</b> one column, standard headings (Experience, Education, Skills). Avoid text in images, text boxes and complex tables.</li>
<li><b>Standard file types:</b> a text-based PDF or Word document, unless the advert asks for one in particular.</li>
<li><b>Clear dates and titles:</b> job title, employer, month and year for each role.</li>
<li><b>Relevant keywords:</b> use the advert’s wording for skills you genuinely have — not a hidden list of keywords.</li>
</ul>
<h2>Check what the form filled in</h2>
<p>Many ATS forms try to pre-fill your history from your CV and often get dates or job titles wrong. Always check each section before submitting (see <a href="employment-history-application-form">employment history on application forms</a>).</p>
<h2>A cover letter that doesn’t read as AI-written</h2>
<p>Recruiters see a lot of generic AI letters. The giveaways are vague claims, buzzwords and nothing specific about the job. To avoid that:</p>
<ul>
<li>Use real examples from your CV and link each one to a requirement in the advert.</li>
<li>Cut filler words like “passionate”, “dynamic” or “proven track record” unless you back them up.</li>
<li>Mention something specific about the employer.</li>
<li>Read it aloud: it should sound like you.</li>
</ul>
<p>Snapply drafts cover letters only from experience in your CV, flags AI-style filler and unsupported claims, and saves clean text-based PDF or Word files that applicant tracking systems can read. You edit and approve every letter. See also <a href="ai-cover-letter-uk">using AI for a cover letter safely</a>.</p>
"""),
]

CTA = """<div class="cta-card"><b>Fill applications from your CV in one click</b>
<p>Snapply is a Chrome extension that fills job applications from your CV, remembers your answers and drafts ATS-friendly cover letters from your real experience, with no AI filler. You review everything and press submit yourself. Try it free on one application.</p>
<a class="btn btn-dark" href="/?utm_source=guide">Try Snapply free</a></div>"""


def page(title, desc, body, path):
    ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc,
        "dateModified": DATE_ISO, "inLanguage": "en-GB", "mainEntityOfPage": f"{BASE}/{path}", "image": f"{BASE}/img/fill.jpg",
        "author": {"@type": "Organization", "name": "Snapply", "url": BASE}, "publisher": {"@type": "Organization", "name": "Snapply", "url": BASE}}, ensure_ascii=False) + '</script>'
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} · Snapply</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{BASE}/{path}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{BASE}/img/fill.jpg">
<link rel="icon" href="/favicon.png">
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
{ld}
</head>
<body data-event="guide_visit">
<header class="nav scrolled"><div class="wrap"><a class="brand" href="/"><img src="/logo.png" alt="">Snapply</a><nav class="links"><a href="/#how">How it works</a><a href="/#pricing">Pricing</a><a href="/guides/">Guides</a></nav><div class="actions"><a class="btn btn-dark btn-sm" href="https://chromewebstore.google.com/detail/snapply/pbciplmicohoeflmnjapakibfgbmjcmb" target="_blank" rel="noopener">Add to Chrome</a></div></div></header>
<main class="doc">
{body}
</main>
<footer><div class="wrap"><div><a class="brand" href="/" style="display:flex;margin:0 0 12px"><img src="/logo.png" alt="">Snapply</a><span>Job applications, filled in a snap.</span></div><div><h4>Product</h4><a href="/#how">How it works</a><a href="/#pricing">Pricing</a><a href="/guides/">Guides</a></div><div><h4>Free tools</h4><a href="/guides/notice-period-calculator">Notice period calculator</a><a href="/guides/application-word-counter">Word counter</a><a href="/guides/graduate-application-tracker">Application tracker</a></div><div><h4>Company</h4><a href="mailto:hello@snapply.co.uk">Contact</a><a href="/privacy">Privacy</a><a href="/terms">Terms</a></div><div class="legal">© 2026 Snapply. Operated by Tolga Oy, United Kingdom.</div></div></footer>
<script src="/app.js" defer></script>
</body>
</html>
"""


def main():
    out = SITE / 'guides'
    out.mkdir(exist_ok=True)
    for slug, title, desc, body in GUIDES:
        content = f'<p class="fine"><a href="/guides/">Guides</a> · Updated {UPDATED}</p>\n<h1>{html.escape(title)}</h1>\n<p class="intro">{html.escape(desc)}</p>\n{body}\n{CTA}'
        (out / f'{slug}.html').write_text(page(title, desc, content, f'guides/{slug}'))
    items = '\n'.join(f'<li><a href="/guides/{s}"><b>{html.escape(t)}</b></a><br><span class="fine">{html.escape(d)}</span></li>' for s, t, d, _ in GUIDES)
    index = f'<h1>Job application guides</h1>\n<p class="intro">Practical, honest advice for UK job applications.</p>\n<ul class="guide-list">\n{items}\n</ul>\n{CTA}'
    (out / 'index.html').write_text(page('Job application guides', 'Practical advice for UK job applications: NHS and Civil Service applications, cover letters, competency questions, notice period, salary, references and more.', index, 'guides/'))
    urls = ['', 'guides/', *[f'guides/{s}' for s, *_ in GUIDES], 'privacy', 'terms']
    (SITE / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                      + ''.join(f'  <url><loc>{BASE}/{u}</loc><lastmod>{DATE_ISO}</lastmod></url>\n' for u in urls) + '</urlset>\n')
    llms = ['# Snapply', '', '> Snapply is a Chrome extension for UK job seekers. It fills job application forms from your CV (personal details, work history, education, CV upload and saved answers such as notice period and right to work), drafts cover letters only from your real CV, and never submits for you. Works on Workday, Greenhouse, Lever, Ashby, Workable, Teamtailor, TalentLink, NHS Jobs and TRAC. Free to try on one application a month; Pro (from £3.99 a week) for unlimited applications.', '',
            '- [Homepage](https://snapply.co.uk/): what Snapply does, pricing and FAQ', '- [Chrome Web Store](https://chromewebstore.google.com/detail/snapply/pbciplmicohoeflmnjapakibfgbmjcmb)', '- [Privacy policy](https://snapply.co.uk/privacy)', '', '## Guides', '']
    llms += [f'- [{t}]({BASE}/guides/{sl}): {d}' for sl, t, d, _ in GUIDES]
    (SITE / 'llms.txt').write_text('\n'.join(llms) + '\n')
    (SITE / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
    print(f'{len(GUIDES)} guides, index, sitemap.xml, robots.txt')


if __name__ == '__main__':
    main()
