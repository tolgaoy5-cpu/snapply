// Forms built from web components (SmartRecruiters' spl-input, Salesforce, many new career sites) keep their
// <input>s inside open shadow roots, where document.querySelectorAll never looks. SnapplyDeep.all() finds
// controls in the page and in every open shadow root inside it, in document order of their hosts.
// Snapply's own toast is skipped; the in-page panel uses a closed shadow root and is never reachable.
(function(){
  if(window.SnapplyDeep)return;
  const OWN=new Set(['snapply-fill-toast']);
  function roots(root=document){
    const out=[root];
    const walk=r=>{for(const e of r.querySelectorAll('*')){if(e.shadowRoot&&!OWN.has(e.id)){out.push(e.shadowRoot);walk(e.shadowRoot)}}};
    walk(root);
    return out;
  }
  function all(selector,root=document){
    const rs=roots(root);
    if(rs.length===1)return [...root.querySelectorAll(selector)];
    const out=[];for(const r of rs)out.push(...r.querySelectorAll(selector));
    return out;
  }
  function hasShadowForm(root=document){return roots(root).length>1&&all('input,select,textarea',root).some(el=>el.getRootNode()!==document)}
  window.SnapplyDeep={all,roots,hasShadowForm};
})();
