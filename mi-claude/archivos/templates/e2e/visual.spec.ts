import { test, expect } from "@playwright/test";

// Visual regression — screenshots de referencia.
// Primera ejecución: pnpm test:e2e:update para crear baselines.
// Siguientes: pnpm test:e2e para detectar regresiones.
// TEMPLATE — adaptar secciones al proyecto.

test.describe("Visual regression", () => {
  test("home — above fold", async ({ page }) => {
    await page.goto("/");
    await page.waitForLoadState("networkidle");
    await page.waitForTimeout(1000); // dejar que animaciones iniciales terminen
    await expect(page).toHaveScreenshot("home-above-fold.png", {
      clip: { x: 0, y: 0, width: 1440, height: 900 },
    });
  });

  // Añadir secciones críticas del proyecto:
  // test("home — sección X", async ({ page }) => { ... });
});
