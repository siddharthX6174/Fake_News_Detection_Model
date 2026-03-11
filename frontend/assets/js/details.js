(function(){
  const baseUrl = window.location.origin;
  const detailEl = document.getElementById('detail');

  function getQueryParam(name){
    const params = new URLSearchParams(window.location.search);
    return params.get(name);
  }

  async function loadDetail(){
    const id = getQueryParam('id');
    if(!id){
      detailEl.innerHTML = '<div class="card">Invalid ID</div>';
      return;
    }

    try{
      const res = await fetch(`${baseUrl}/api/history/${id}`);
      if(!res.ok){
        const err = await res.json();
        detailEl.innerHTML = `<div class="card">Error: ${err.error || 'Not found'}</div>`;
        return;
      }
      const rec = await res.json();
      detailEl.innerHTML = `
        <h3>${rec.prediction} <span class="small muted">(${rec.confidence}%)</span></h3>
        <p style="white-space:pre-wrap;margin-top:8px;">${rec.text}</p>
        <p class="small muted" style="margin-top:12px;">Created at: ${new Date(rec.created_at).toLocaleString()}</p>
      `;
    }catch(err){
      console.error(err);
      detailEl.innerHTML = `<div class="card">Error loading: ${err.message}</div>`;
    }
  }

  loadDetail();
})();