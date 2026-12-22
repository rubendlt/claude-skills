import { test, expect } from "@playwright/test";

// Smoke tests — verificar rutas críticas en cada deploy.
// Testear comportamiento visible, no implementación interna.
// TEMPLATE — adaptar selectores y rutas al proyecto específico.

test.describe("Page loads", () => {
  test("home — carga sin errores JS", async ({ page }) => {
    const errors: string[] = [];
    page.on("pageerror", (err) => errors.push(err.message));
    await page.goto("/");
    await page.waitForLoadState("networkidle");
    expect(errors).toHaveLength(0);
  });

  test("home — elementos críticos visibles", async ({ page }) => {
    await page.goto("/");
    // Adaptar al proyecto: header, hero, nav...
    await expect(page.locator("header, nav").first()).toBeVisible();
    await expect(page.locator("main, [role='main']").first()).toBeVisible();
  });
});

test.describe("Navigation", () => {
  test("nav links son clickables", async ({ page }) => {
    await page.goto("/");
    const navLinks = page.locator("nav a");
    const count = await navLinks.count();
    expect(count).toBeGreaterThan(0);
  });
});

test.describe("Core user flow", () => {
  // Adaptar al flujo principal del proyecto
  test("flujo primario completa sin errores", async ({ page }) => {
    await page.goto("/");
    await page.waitForLoadState("networkidle");
    // TODO: añadir pasos del flujo principal
  });
});
