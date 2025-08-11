# Simuladd - Simulador IA (MVP, mock IA)

Proyecto mínimo para simular efecto de comunicación de anuncios sin costos de API.


## Estructura
- backend/: FastAPI (simulación y endpoints)
- frontend/: Vite + React (UI en español)
- docker-compose.yml: orquesta backend + frontend para pruebas locales

## Ejecutar local (sin Docker)
### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate    # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

En el modo dev, el frontend hace llamadas a `/api/simulate`. Para desarrollo rápido puedes ejecutar la API en localhost:8000 y usar un proxy en vite.

## Docker
```bash
docker-compose up --build
```

## Deploy sugerido (Render - todo en un servicio)
1. Crear un repo en GitHub y subir todo.
2. En Render, crear un "Web Service" y apuntar al repo. Configurar build command para backend y frontend según prefieras.
3. Alternativa: desplegar backend en Render y frontend en Vercel (recomendado para producción).

## Notas
- El motor de IA es un mock heurístico (sin costos). Es fácil reemplazarlo por llamadas reales a OpenAI si en el futuro querés.
- Licencia: MIT
