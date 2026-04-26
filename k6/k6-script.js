import http from 'k6/http';
import { check } from 'k6';
import exec from 'k6/execution';

// ============================================================
// CONFIGURACIÓN - CAMBIA ESTA URL POR LA TUYA
// ============================================================
const API_URL = __ENV.API_URL || 'https://TU-API-ID.execute-api.us-east-1.amazonaws.com/prod/events';

// ============================================================
// ESCENARIO: 1000 peticiones en 30 segundos con 10 VUs máximo
// ============================================================
export const options = {
  scenarios: {
    fleet_events: {
      executor: 'shared-iterations',
      iterations: 1000,
      vus: 10,
      maxDuration: '1m0s',
      gracefulStop: '30s',
    },
  },
  thresholds: {
    http_req_failed: ['rate<0.01'],
    http_req_duration: ['p(95)<1000'],
  },
};

// ============================================================
// DATOS DE PRUEBA
// ============================================================
const PLACAS = ['ABC-123', 'DEF-456', 'GHI-789', 'JKL-012', 'MNO-345',
                'PQR-678', 'STU-901', 'VWX-234', 'YZA-567', 'BCD-890'];

// ============================================================
// FUNCIÓN PRINCIPAL
// Solo la petición #1000 (la última) es Emergency
// Las otras 999 son Position
// ============================================================
export default function () {
  // exec.scenario.iterationInTest = número global de iteración (0 a 999)
  const iteracion = exec.scenario.iterationInTest;
  const esUltima = iteracion === 999;

  const placa = esUltima ? 'VFH-600' : PLACAS[Math.floor(Math.random() * PLACAS.length)];

  const payload = JSON.stringify({
    type: esUltima ? 'Emergency' : 'Position',
    vehicle_plate: placa,
    coordinates: {
      latitude: 4.711 + (Math.random() - 0.5) * 0.1,
      longitude: -74.072 + (Math.random() - 0.5) * 0.1,
    },
    status: esUltima ? 'EMERGENCY' : 'OK',
  });

  const res = http.post(API_URL, payload, {
    headers: { 'Content-Type': 'application/json' },
  });

  check(res, {
    'is status 200': (r) => r.status === 200,
  });

  if (esUltima) {
    console.log('>>> EMERGENCIA enviada - Peticion #1000 - Placa: VFH-600');
  }
}
