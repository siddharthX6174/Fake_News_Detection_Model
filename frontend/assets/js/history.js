(function(){
  const baseUrl = window.location.origin; // use current origin so frontend works from the same host
  const listEl = document.getElementById('history-list');
  const refreshBtn = document.getElementById('refresh');
  const clearBtn = document.getElementById('clear');

  async function fetchHistory(){
    listEl.innerHTML = 'Loading...';
    try{
      const res = await fetch(`${baseUrl}/api/history/all?per_page=50`);
      if(!res.ok){
        const err = await res.json();
        listEl.innerHTML = `<div class="card">Error: ${err.error || 'Failed to fetch'}</div>`;
        return;
      }
      const data = await res.json();
      if(!data.data || data.data.length === 0){
        listEl.innerHTML = '<div class="card">No history yet.</div>';
        return;
      }

      listEl.innerHTML = '';
      data.data.forEach(rec => {
        const el = document.createElement('div');
        el.className = 'record';
        el.innerHTML = `
          <div class="meta">
            <strong>${rec.prediction} <span style="color:var(--muted);">(${rec.confidence}%)</span></strong>
            <p>${rec.text}</p>
            <small style="color:var(--muted);">${new Date(rec.created_at).toLocaleString()}</small>
          </div>
          <div class="actions">
            <button class="btn" data-id="${rec.id}">View</button>
            <button class="btn danger" data-delete-id="${rec.id}">Delete</button>
          </div>
        `;
        listEl.appendChild(el);
      });

    }catch(err){
      console.error(err);
      listEl.innerHTML = `<div class="card">Error: ${err.message}</div>`;
    }
  }

  listEl.addEventListener('click', async (e) => {
    const btn = e.target.closest('button');
    if(!btn) return;
    const id = btn.dataset.id;
    const delId = btn.dataset.deleteId;

    if(id){
      // open detail page in same origin
      window.location.href = `${window.location.origin}/frontend/details.html?id=${id}`;
      return;
    }

    if(delId){
      if(!confirm('Delete this record?')) return;
      try{
        // DELETE to /api/history/<id> (backend supports both /delete/<id> and /<id>)
        const res = await fetch(`${baseUrl}/api/history/${delId}`, { method: 'DELETE' });
        if(!res.ok){
          const err = await res.json();
          alert(err.error || 'Delete failed');
          return;
        }
        alert('Deleted');
        fetchHistory();
      }catch(err){
        console.error(err);
        alert('Error deleting: '+err.message);
      }
    }
  });

  refreshBtn.addEventListener('click', fetchHistory);
  clearBtn.addEventListener('click', async () => {
    if(!confirm('Clear all history?')) return;
    try{
      const res = await fetch(`${baseUrl}/api/history/clear`, { method: 'DELETE' });
      if(!res.ok){
        const err = await res.json();
        alert(err.error || 'Clear failed');
        return;
      }
      alert('History cleared');
      fetchHistory();
    }catch(err){
      console.error(err);
      alert('Error clearing: '+err.message);
    }
  });

  // initial load
  fetchHistory();
})();