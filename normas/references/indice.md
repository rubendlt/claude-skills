# Índice de normas

## Índice: pregunta → archivo de cada fuente

Rutas relativas a `~/.claude/skills/`. «—» = esa fuente no lo trata.

**Accesibilidad y ergonomía**
| Pregunta | Apple | Material | GOV.UK |
|---|---|---|---|
| Zona táctil, separación | `hig/accessibility.md`, `hig/layout.md` | `m3/foundations/designing.md` | — |
| Contraste y uso del color | `hig/color.md`, `hig/accessibility.md` | `m3/styles/color/roles.md`, `m3/foundations/designing.md` | `govuk/styles/colour.md` |
| Texto escalable, tamaño mínimo | `hig/typography.md` (Dynamic Type) | `m3/styles/typography.md` | `govuk/styles/type-scale.md` |
| Foco, teclado, estados (hover, pulsado, desactivado) | `hig/accessibility.md` | `m3/foundations/interaction/states.md`, `inputs.md` | `govuk/styles/links.md` |
| Gestos y su alternativa | `hig/accessibility.md` | `m3/foundations/interaction/gestures.md` | — |
| Reducir movimiento | `hig/motion.md`, `hig/accessibility.md` | `m3/styles/motion/overview.md` | — |
| Estrategia y auditoría de accesibilidad | `hig/accessibility.md`, `voiceover.md`, `inclusion.md`, `right-to-left.md` | `m3/foundations/building-for-all.md` | `govuk/accessibility/` |

**Formularios**
| Pregunta | Apple | Material | GOV.UK |
|---|---|---|---|
| Campo de texto, área de texto | `hig/text-fields.md`, `entering-data.md`, `keyboards.md`, `virtual-keyboards.md` | `m3/components/text-fields.md` | `govuk/components/text-input.md`, `textarea.md`, `character-count.md` |
| Nombre, email, teléfono, dirección, fecha | — | — | `govuk/patterns/names.md`, `email-addresses.md`, `phone-numbers.md`, `addresses.md`, `dates.md` |
| Contraseña, cuenta, tarjeta | `hig/managing-accounts.md`, `sign-in-with-apple.md`, `apple-pay.md`, `privacy.md` | — | `govuk/patterns/passwords.md`, `create-accounts.md`, `payment-card-details.md`, `govuk/components/password-input.md` |
| Elegir entre opciones | `hig/toggles.md`, `pickers.md`, `segmented-controls.md`, `menus.md` | `m3/components/checkbox.md`, `radio-button.md`, `switch.md`, `chips.md`, `menus.md`, `segmented-buttons.md` | `govuk/components/checkboxes.md`, `radios.md`, `select.md` |
| Fechas y horas | `hig/pickers.md` | `m3/components/date-pickers.md`, `time-pickers.md` | `govuk/components/date-input.md`, `govuk/patterns/dates.md` |
| Errores y validación | `hig/alerts.md`, `hig/feedback.md`, `entering-data.md` | `m3/components/text-fields.md` (error), `m3/foundations/content-design/style-guide.md` | `govuk/patterns/validation.md`, `govuk/components/error-message.md`, `error-summary.md` |
| Una pregunta por página, revisar respuestas, confirmación | — | — | `govuk/patterns/question-pages.md`, `check-answers.md`, `confirmation-pages.md` |
| Subir archivos | `hig/file-management.md`, `drag-and-drop.md` | — | `govuk/components/file-upload.md` |

**Acciones y feedback**
| Pregunta | Apple | Material | GOV.UK |
|---|---|---|---|
| Botones (tipos, jerarquía, cuál usar) | `hig/buttons.md` | `m3/components/all-buttons.md`, `buttons.md`, `icon-buttons.md`, `floating-action-button.md` | `govuk/components/button.md` |
| Diálogos, alertas, hojas, popovers | `hig/alerts.md`, `sheets.md`, `action-sheets.md`, `modality.md`, `popovers.md`, `context-menus.md`, `panels.md` | `m3/components/dialogs.md`, `bottom-sheets.md`, `side-sheets.md` | `govuk/patterns/interruption-pages.md` |
| Avisos breves, banners, progreso, carga | `hig/feedback.md`, `progress-indicators.md`, `loading.md`, `notifications.md`, `managing-notifications.md` | `m3/components/snackbar.md`, `progress-indicators.md`, `loading-indicator.md` | `govuk/components/notification-banner.md`, `warning-text.md` |
| Hápticos | `hig/playing-haptics.md` | — | — |
| Tooltips, badges, etiquetas de estado | `hig/offering-help.md`, `labels.md` | `m3/components/tooltips.md`, `badges.md` | `govuk/components/tag.md` |

**Navegación**
| Pregunta | Apple | Material | GOV.UK |
|---|---|---|---|
| Barra inferior, pestañas | `hig/tab-bars.md` | `m3/components/navigation-bar.md`, `tabs.md` | `govuk/components/tabs.md` |
| Barra superior, menú lateral, cabecera | `hig/toolbars.md` (incluye la barra de navegación), `sidebars.md`, `split-views.md`, `the-menu-bar.md`, `pull-down-buttons.md` | `m3/components/app-bars.md`, `toolbars.md`, `navigation-drawer.md`, `navigation-rail.md` | `govuk/components/header.md`, `service-navigation.md` |
| Migas, volver, paginación, saltar al contenido | — | — | `govuk/components/breadcrumbs.md`, `back-link.md`, `pagination.md`, `skip-link.md` |
| Búsqueda | `hig/searching.md`, `search-fields.md`, `token-fields.md` | `m3/components/search.md` | — |
| Pasos de un proceso, lista de tareas | — | — | `govuk/patterns/step-by-step-navigation.md`, `task-list-pages.md` |
| Pie de página | — | — | `govuk/components/footer.md` |

**Contenido, layout y estilo**
| Pregunta | Apple | Material | GOV.UK |
|---|---|---|---|
| Listas, tablas, tarjetas | `hig/lists-and-tables.md`, `collections.md`, `outline-views.md`, `boxes.md` | `m3/components/lists.md`, `cards.md`, `divider.md` | `govuk/components/table.md`, `summary-list.md` |
| Desplegables de contenido | — | — | `govuk/components/accordion.md`, `details.md` |
| Layout, márgenes, breakpoints, zona segura | `hig/layout.md` | `m3/foundations/layout/breakpoints.md`, `grids-spacing.md`, `canonical-examples.md` | `govuk/styles/layout.md`, `spacing.md` |
| Tipografía, títulos, párrafos | `hig/typography.md` | `m3/styles/typography.md` | `govuk/styles/type-scale.md`, `headings.md`, `paragraphs.md` |
| Iconos | `hig/sf-symbols.md`, `icons.md`, `app-icons.md` | `m3/styles/icons.md` | — |
| Imágenes y texto alternativo | `hig/images.md`, `image-views.md`, `voiceover.md` | `m3/foundations/content-design/alt-text.md` | `govuk/styles/images.md` |
| Movimiento: duraciones, easing, transiciones | `hig/motion.md` | `m3/styles/motion/easing-and-duration.md`, `transitions.md` | — |
| Materiales, elevación, forma | `hig/materials.md` | `m3/styles/elevation.md`, `shape.md` | — |
| Enlaces | — | — | `govuk/styles/links.md` |

**Textos y páginas**
| Pregunta | Apple | Material | GOV.UK |
|---|---|---|---|
| Redacción de interfaz (tono, mayúsculas, botones, errores) | `hig/writing.md` y la sección de cada componente | `m3/foundations/content-design/style-guide.md`, `m3/foundations/writing.md` | `govuk/patterns/question-pages.md`, `govuk/components/button.md`, `error-message.md` |
| Páginas 404, error del servicio, no disponible | — | — | `govuk/patterns/page-not-found-pages.md`, `problem-with-the-service-pages.md`, `service-unavailable-pages.md` |
| Cookies | — | — | `govuk/components/cookie-banner.md`, `govuk/patterns/cookies-page.md` |
| Contacto | — | — | `govuk/patterns/contact-a-department-or-service-team.md` |
| Inicio de un servicio, onboarding, arranque | `hig/onboarding.md`, `launching.md` | — | `govuk/patterns/start-pages.md`, `start-using-a-service.md` |
| Ajustes | `hig/settings.md` | — | — |
| Deshacer, arrastrar, compartir | `hig/undo-and-redo.md`, `drag-and-drop.md`, `collaboration-and-sharing.md`, `activity-views.md` | — | — |
| Modo oscuro, marca, gráficos | `hig/dark-mode.md`, `branding.md`, `charting-data.md`, `charts.md` | `m3/styles/color/` | — |
| Privacidad y permisos, notificaciones | `hig/privacy.md`, `notifications.md`, `managing-notifications.md` | — | — |
| IA y aprendizaje automático | `hig/generative-ai.md`, `machine-learning.md` | — | — |
| Valoraciones, compras, cuentas | `hig/ratings-and-reviews.md`, `managing-accounts.md` | — | — |
| Ratón, puntero, teclado físico, ventanas | `hig/pointing-devices.md`, `keyboards.md`, `windows.md`, `multitasking.md`, `going-full-screen.md` | — | — |
| Principios, plataformas | `hig/design-principles.md`, `designing-for-ipados.md`, `designing-for-macos.md` | — | — |
| Notificaciones | — | `m3/foundations/content-design/notifications.md` | — |
