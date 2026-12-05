---
name: growthdesign
description: >-
  Datos y casos de apps de suscripción: informe State of Subscription Apps 2026 de RevenueCat (muro duro frente a
  freemium, duración de la prueba, cancelaciones del día 0, cobros fallidos) y 6 casos de growth.design (paywall de
  Blinkist, avisos de LinkedIn, encuesta de onboarding de Grammarly, «sniper link» para confirmar el correo, sesgo de
  trabajo percibido, conversión de prueba en Mine). No es una skill: alimenta a apps-moviles.
---

# Apps de suscripción: datos de RevenueCat y casos de growth.design

Leído el 05/12/2026. **RevenueCat** son datos agregados de las apps que usan su SDK (dato, no auditado por terceros). **growth.design** son casos ilustrados que mezclan tests contados por la empresa con principios de psicología: criterio con datos sueltos.

## 1. RevenueCat, State of Subscription Apps 2026 [RC]

- **Muro de pago duro frente a freemium:** conversión de prueba a pago al día 35, 10,7 % frente a 2,1 % (×5); ingresos por instalación al día 60, 3,09 $ frente a 0,38 $. Al año retienen lo mismo (27 % y 28 % de los suscriptores anuales). El muro duro da ingresos pronto; no retiene más.
- **Duración de la prueba:** las de 17 a 32 días convierten un 42,5 %; las de menos de 4 días, un 25,5 %.
- **El día 0 decide:** el 55 % de las cancelaciones de pruebas de 3 días se hace el mismo día de la instalación. El valor tiene que llegar en la primera sesión.
- **El primer mes** concentra el 35 % de las bajas de los planes anuales.
- **Cobros fallidos:** en Google Play, el 31 % de las bajas son errores de cobro; en App Store, el 14 %. El aviso de pago fallido y el periodo de gracia son retención.

## 2. Casos de growth.design

- **Paywall sin asterisco ni salida escondida (Blinkist) [GD-B]:** un asterisco con letra pequeña recuerda a la teletienda y resta confianza aunque no haya trampa; esconder el botón de cerrar hace sentirse atrapado y se rechaza más (reactancia).
- **Permiso de avisos en contexto y con nombre (LinkedIn) [GD-L]:** justo después de enviar un mensaje, «¿Quieres saber cuándo te responde Bill?». Entre un 5 y un 10 % acepta, frente al 1 o 2 % de pedirlo sin más. iOS no deja volver a preguntar tras «No permitir»: el primer intento cuenta.
- **Encuesta de onboarding que se note (Grammarly) [GD-G]:** preguntas fáciles primero; «Saltar» presentado como «Saltar la personalización»; decir que se personaliza («porque elegiste X»); un paywall con el plan que encaja con las respuestas subió un 10 % las mejoras de plan. No volver a preguntar lo ya respondido: quien da espera recibir enseguida.
- **Confirmar el correo de un toque («sniper link») [GD-S]:** en «revisa tu correo», un botón «Abrir Gmail» que lleva a una búsqueda solo de tus correos (`from:tu-dominio in:anywhere newer_than:1d`), que encuentra también los de spam. +7 % de confirmaciones en su test A/B. Entre un 27 y un 61 % de quienes se dan de alta nunca confirma.
- **Enseñar el trabajo en acciones de valor (sesgo de trabajo percibido) [GD-W]:** tras una transferencia, una importación o un análisis, una pantalla breve que enseña el proceso da confianza (Wise anima el dinero en camino); un resultado en 0,01 s hace dudar de si funcionó. Límite ético: que solo se mueva cuando hay datos nuevos. Solo en acciones raras y valiosas; en lo diario manda la velocidad.
- **Cobrar después de la primera victoria (Mine) [GD-M]:** pedía pagar justo antes de la primera reclamación y casi perdía al usuario. Dejar hacer la acción clave una vez y enseñar el dato que más preocupa antes del muro. Antes de un permiso delicado (leer el correo), un plan de pasos con qué viene y por qué.

## Pendiente

Quedan unos 41 casos sin leer (permisos de Hopper, mejora de plan de Zapier, bajas de Typeform y Adobe, retención de Duolingo, dashboards). Todos tienen versión en texto añadiendo `/markdown` a la URL; catálogo en `https://growth.design/llms.txt`.

## Fuentes

| Clave | Fuente |
|---|---|
| RC | https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026 |
| GD-B | https://growth.design/case-studies/trial-paywall-challenge |
| GD-L | https://growth.design/case-studies/linkedin-retention-triggers |
| GD-G | https://growth.design/case-studies/grammarly-onboarding-survey |
| GD-S | https://growth.design/case-studies/sniper-link |
| GD-W | https://growth.design/case-studies/labor-perception-bias |
| GD-M | https://growth.design/case-studies/mine-trial-conversion |
