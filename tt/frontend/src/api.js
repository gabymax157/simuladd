export async function simulate(payload){
  const res = await fetch('/api/simulate',{
    method:'POST',
    headers:{'Content-Type':'application/json'},
    body: JSON.stringify(payload)
  });
  return res.json();
}
