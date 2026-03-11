(function(){
  const baseUrl = window.location.origin; // use current origin so frontend works from the same host
  const form = document.getElementById('predict-form');
  const resultEl = document.getElementById('result');
  const predictionEl = document.getElementById('prediction');
  const confidenceEl = document.getElementById('confidence');

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const text = document.getElementById('text').value.trim();
    if(!text){
      alert('Please enter article text');
      return;
    }

    predictionEl.textContent = '';
    confidenceEl.textContent = '';
    resultEl.classList.add('hidden');

    try{
      const res = await fetch(`${baseUrl}/api/detection/predict`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text })
      });

      if(!res.ok){
        const err = await res.json();
        alert(err.error || 'Prediction failed');
        return;
      }

      const data = await res.json();
      predictionEl.textContent = `Prediction: ${data.prediction}`;
      confidenceEl.textContent = `Confidence: ${data.confidence}%`;
      resultEl.classList.remove('hidden');

    }catch(err){
      console.error(err);
      alert('Error calling API: ' + err.message);
    }
  });
})();