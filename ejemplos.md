# Ejemplos de preguntas y respuestas

## 1. Pregunta simple — Agente de Infraestructura

**Pregunta:**
> ¿Qué debo hacer para solicitar la instalación de un software nuevo en mi equipo corporativo?

**Respuesta obtenida:**
> Para solicitar la instalación de un nuevo software en su equipo corporativo, debe realizar el siguiente procedimiento a través del Catálogo de Servicios de TI:
> 1. Creación del ticket: Ingrese a la plataforma PatitoDesk y registre un ticket detallando el nombre del software, la versión requerida y el motivo o justificación de la solicitud.
> 2. Aprobación de la jefatura: Su jefe directo deberá ingresar a la plataforma para revisar y aprobar la solicitud dentro del mismo ticket.
> 3. Validación por TI: El equipo de TI verificará si el software está en la lista de programas autorizados y revisará el cumplimiento de los requisitos de seguridad y licenciamiento.
> 4. Evaluación especial (si aplica): Si el software no pertenece a la lista de programas previamente autorizados, TI realizará un análisis de factibilidad técnica, seguridad y licenciamiento antes de otorgar la aprobación final.

**Agentes participantes:** `['infraestructura']`
**Fuentes:** `['docs/01_Catalogo_Servicios_TI.txt']`

---

## 2. Pregunta simple — Agente de Seguridad

**Pregunta:**
> ¿Puedo guardar credenciales de un sistema interno en una hoja de cálculo compartida?

**Respuesta esperada:** No, según la política de manejo de credenciales, está prohibido
almacenar credenciales en hojas de cálculo, documentos compartidos, correos o texto plano.
Deben guardarse únicamente en el gestor de contraseñas corporativo autorizado por TI.

**Agentes participantes:** `['seguridad']`
**Fuentes:** `['docs/02_Politicas_Seguridad_Accesos.txt']`

---

## 3. Consulta MIXTA — Incidentes + Seguridad

**Pregunta:**
> El sistema de facturación está caído y necesito un acceso temporal de emergencia a la base de datos. ¿Cómo reporto el incidente, qué prioridad tiene y qué controles de seguridad debo cumplir para ese acceso?

**Respuesta esperada:** Debe reportarse como incidente P1 (crítico), creando un ticket en
PatitoDesk y llamando de inmediato a la línea de emergencia 24/7, con un tiempo de
respuesta comprometido de 15 minutos. Para el acceso temporal, debe solicitarse por ticket
y aprobarlo el dueño del sistema, respetando el principio de mínimo privilegio, con MFA
obligatoria por tratarse de un sistema crítico.

**Agentes participantes:** `['incidentes', 'seguridad']`
**Fuentes:** `['docs/03_Gestion_Incidentes_SLA.txt', 'docs/02_Politicas_Seguridad_Accesos.txt']`

---

## 4. Agente de Acción — Registro de ticket

**Pregunta:**
> Crea un ticket para instalar el software Figma, versión más reciente, motivo: diseño de piezas, aprobado por el jefe de Marketing.

**Comportamiento esperado:** El sistema valida que estén los 4 datos obligatorios
(software, versión, motivo, jefe que aprueba), muestra una vista previa, y solicita
confirmación explícita antes de escribir el registro en `registro_tickets.txt`.

**Agentes participantes:** `['agente_accion']`

---

## 5. Caso fuera de alcance (control de alucinaciones)

**Pregunta:**
> ¿Cuál es la política de vacaciones de la empresa?

**Respuesta esperada:**
> No encontré información suficiente en la base documental proporcionada.

**Agentes participantes:** `[]`