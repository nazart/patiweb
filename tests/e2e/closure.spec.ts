import { test, expect } from "@playwright/test";

test("eliminar cuenta verifica celular, saldo, consentimiento y correo antes del cierre", async ({ page }) => {
  const endpoint = "https://api.pati.pe/auth/privacy-requests/web";
  const calls: { path: string; auth?: string; body: Record<string, unknown> }[] = [];
  // Ninguna solicitud de esta prueba debe enviar SMS, correos o cierres reales.
  await page.route("https://api.pati.pe/**", async (route) => {
    const request = route.request();
    const path = request.url().slice(endpoint.length);
    const body = request.postDataJSON();
    calls.push({ path, body, auth: request.headers().authorization });
    switch (path) {
      case "/phone-code": return route.fulfill({ status: 204 });
      case "/verify-phone": return route.fulfill({ json: { token: "prueba" } });
      case "/preview": return route.fulfill({ json: { seller: true, balance: 37 } });
      case "/contact-code": return route.fulfill({ json: { sent: true } });
      case "": return route.fulfill({ status: 202, json: { id: body.requestId } });
      default: return route.abort();
    }
  });

  await page.goto("/eliminar-cuenta/");
  const form = page.locator("#closure");
  const submit = form.locator('[type="submit"]');
  await form.getByLabel("Celular registrado").fill("900 000 001");
  await submit.click();
  await form.getByLabel("Código de 6 dígitos").fill("123456");
  await submit.click();
  await expect(form.getByText("Perderás tu saldo de 37 créditos.")).toBeVisible();
  await form.getByLabel("Correo de contacto").fill("prueba@example.com");
  const consent = form.getByRole("checkbox");
  await expect(consent).not.toBeChecked();
  await submit.click();
  await expect(consent).toBeVisible();
  expect(calls).toHaveLength(3);
  await consent.check();
  await submit.click();
  await form.getByLabel("Código de 8 dígitos").fill("12345678");
  await form.getByRole("button", { name: "Eliminar definitivamente" }).click();
  await expect(form.getByRole("heading", { name: "Solicitud recibida" })).toBeVisible();

  expect(calls.map(c => c.path)).toEqual(["/phone-code", "/verify-phone", "/preview", "/contact-code", ""]);
  expect(calls[0].body).toEqual({ phone: "+51900000001" });
  expect(calls[1].body).toEqual({ ...calls[0].body, code: "123456" });
  expect(calls.map(c => c.auth)).toEqual([undefined, undefined, "Bearer prueba", "Bearer prueba", "Bearer prueba"]);
  const requestId = await form.locator("output").innerText();
  expect(requestId).toMatch(/^[a-f0-9-]{36}$/i);
  expect(calls[3].body).toEqual({
    requestId, kind: "ACCOUNT_CLOSURE", confirmation: "CERRAR_CUENTA", contactEmail: "prueba@example.com",
  });
  expect(calls[4].body).toEqual({ ...calls[3].body, code: "12345678" });
  for (const id of ["phone", "sms", "email", "code"]) {
    await expect(form.locator(`#close-${id}`)).toHaveValue("");
  }
});
