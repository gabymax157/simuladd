from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional
from simulator import run_simulation

app = FastAPI(title='Simuladd - Simulador IA (MVP mock)')

class TargetSpec(BaseModel):
    edades: List[int]
    genero: Optional[str] = None
    socioeconomico: Optional[str] = None
    intereses: Optional[List[str]] = []

class AdInput(BaseModel):
    titulo: str
    copy: str
    target: TargetSpec
    n_simulaciones: Optional[int] = 1000

@app.post('/simulate')
async def simulate(ad: AdInput):
    result = run_simulation(ad.dict())
    return result

@app.get('/')
async def root():
    return {'app':'Simuladd - backend up'}
