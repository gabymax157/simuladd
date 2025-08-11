import React, {useState} from 'react'
import {simulate} from './api'

export default function App(){
  const [titulo,setTitulo] = useState('')
  const [copy,setCopy] = useState('')
  const [edades,setEdades] = useState('25,35,45')
  const [result,setResult] = useState(null)
  const [loading,setLoading] = useState(false)

  const handleSubmit = async (e)=>{
    e.preventDefault()
    setLoading(true)
    const edadesArr = edades.split(',').map(s=>parseInt(s.trim())).filter(n=>!isNaN(n))
    const payload = {
      titulo,
      copy,
      target: { edades: edadesArr, intereses:['tecnologia','deporte'] },
      n_simulaciones: 1000
    }
    const r = await simulate(payload)
    setResult(r)
    setLoading(false)
  }

  return (
    <div style={{maxWidth:900, margin:'0 auto', padding:20,fontFamily:'Arial'}}>
      <h1>Simuladd — Simulador IA (MVP)</h1>
      <form onSubmit={handleSubmit}>
        <label>Título</label><br/>
        <input value={titulo} onChange={e=>setTitulo(e.target.value)} style={{width:'100%'}} />
        <br/>
        <label>Copy del anuncio</label><br/>
        <textarea value={copy} onChange={e=>setCopy(e.target.value)} style={{width:'100%',height:120}} />
        <br/>
        <label>Edades (coma separadas)</label><br/>
        <input value={edades} onChange={e=>setEdades(e.target.value)} style={{width:'100%'}} />
        <br/><br/>
        <button disabled={loading}>{loading ? 'Simulando...' : 'Simular'}</button>
      </form>

      {result && (
        <div style={{marginTop:20}}>
          <h2>Resumen ejecutivo</h2>
          <p>Prob. compra media: {result.resumen_ejecutivo.prob_compra_media}</p>
          <p>Recuerdo medio: {result.resumen_ejecutivo.recuerdo_medio}</p>
          <p>NPS estimado: {result.resumen_ejecutivo.nps_estimado}</p>
          <h3>Recomendaciones</h3>
          <ul>{result.recomendaciones.map((r,i)=><li key={i}>{r}</li>)}</ul>
          <h3>Top feedback de personajes</h3>
          <ul>{result.resumen_ejecutivo.top_reasons.map((r,i)=><li key={i}>{r}</li>)}</ul>
        </div>
      )}
    </div>
  )
}
