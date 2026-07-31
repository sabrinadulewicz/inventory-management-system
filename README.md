# Portfolio QA Testing: PokeAPI (Postman) & Guru99 (Performance)

Este repositorio reúne la documentación y ejecución de pruebas de Software Quality Assurance (QA), abarcando enfoques **funcionales (API)** y **no funcionales (Rendimiento y Estrés)**, así como la gestión y reporte de defectos.

---

## 🛠️ Herramientas y Tecnologías
* **Pruebas de API:** Postman (HTTP GET, Status Codes, Schemas).
* **Pruebas No Funcionales:** Google Lighthouse, Chrome DevTools.
* **Gestión de Defectos:** Registro de Bugs (Severidad/Prioridad) y Reporte Consolidado.

---

## 📊 Resumen de los Proyectos

### 1. Pruebas Funcionales de API (PokeAPI)
* **Objetivo:** Validar endpoints públicos de PokeAPI mediante solicitudes HTTP `GET`.
* **Ejecuciones:** 10 Casos de Prueba (5 Positivos y 5 Negativos).
* **Resultados:** 100% de éxito en las aserciones (`200 OK`, `400 Bad Request`, `404 Not Found`).
* **Ubicación del reporte:** `Portafolio-QA/api-testing/APIMON - DULEWICZ.pdf`

### 2. Pruebas No Funcionales (Guru99 NewTours)
* **Objetivo:** Auditar rendimiento, tiempos de carga y accesibilidad comparando Mobile vs. Desktop.
* **Hallazgo Clave:** El sitio presenta un rendimiento de **88/100 en Desktop** frente a **62/100 en Mobile**, mostrando un claro cuello de botella en dispositivos móviles debido al Total Blocking Time (610 ms en mobile) y LCP (4.2 s).
* **Ubicación del reporte:** `Portafolio-QA/performance-testing/Estrés - Dulewicz.pdf`

### 3. Registro de Defectos y Matriz de Ejecución
* **Matriz de Casos:** Diseño de pruebas, datos de entrada y ejecución funcional (`CasosPrueba - Dulewicz.xlsx`).
* **Bugs Detectados:** 3 defectos clasificados por severidad y prioridad (validaciones de campos con caracteres especiales, contraseñas débiles y fallos de autenticación).
* **Métricas de Ejecución:** 10 casos funcionales ejecutados (50% Pass / 50% Fail en interfaz web).
* **Ubicación:** `Portafolio-QA/bug-reports/`

---

## 📁 Estructura del Repositorio

```text
Portafolio-QA/
│
├── api-testing/
│   └── APIMON - DULEWICZ.pdf
├── performance-testing/
│   └── Estrés - Dulewicz.pdf
└── bug-reports/
    ├── _Práctica de bugs - DULEWICZ.pdf
    ├── REPORTE - DULEWICZ.pdf
    └── CasosPrueba - Dulewicz.xlsx
