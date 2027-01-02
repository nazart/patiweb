// Las credenciales solo viven en esta página. Nunca se envían en la URL.
(function () {
  const form = document.getElementById('closure');
  if (!form || !window.fetch || !window.crypto?.randomUUID) return;
  const fields = Array.from(form.querySelectorAll('fieldset'));
  const submit = form.querySelector('[type=submit]');
  const reset = form.querySelector('#close-reset');
  const resend = form.querySelector('#close-resend');
  const error = form.querySelector('[role=alert]');
  const done = form.querySelector('#close-done');
  const progress = form.querySelector('progress');
  const input = name => form.querySelector('#close-' + name);
  const labels = ['Enviar código por SMS', 'Verificar celular', 'Enviar código al correo', 'Eliminar definitivamente'];
  let stage = 0, proof = '', phone = '', payload = null, busy = false;
  const clear = () => {
    proof = phone = '';
    payload = null;
    form.reset();
    input('balance').textContent = '';
    done.querySelector('output').textContent = '';
  };
  function show(step) {
    stage = step;
    fields.forEach((field, i) => { field.disabled = field.hidden = i !== step; });
    progress.hidden = submit.hidden = step === 4;
    progress.value = step + 1;
    done.hidden = step !== 4;
    reset.hidden = step === 0 || step === 4;
    resend.hidden = step !== 1 && step !== 3;
    error.hidden = true;
    submit.classList.toggle('danger', step === 3);
    submit.textContent = labels[step] || '';
    if (step === 4) done.focus();
    else if (step) fields[step].querySelector('input').focus();
  }
  async function post(path, body) {
    const headers = { 'Content-Type': 'application/json' };
    if (proof) headers.Authorization = 'Bearer ' + proof;
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 20000);
    try {
      const response = await fetch('https://api.pati.pe/auth/privacy-requests/web' + path, {
        method: 'POST', credentials: 'omit', cache: 'no-store', redirect: 'error',
        signal: controller.signal, headers, body: JSON.stringify(body),
      });
      const data = response.status === 204 ? {} : await response.json().catch(() => ({}));
      if (!response.ok) {
        if (response.status === 429) throw new Error('Espera un minuto antes de pedir otro código.');
        if (response.status === 401 && proof) throw new Error('La verificación venció. Vuelve al inicio para verificar tu celular.');
        throw new Error(response.status < 500 && typeof data.message === 'string' ? data.message :
          'No pudimos completar este paso. Intenta de nuevo o usa las opciones de ayuda.');
      }
      return data;
    } finally { clearTimeout(timer); }
  }
  async function proceed(repeat) {
    if (busy) return;
    busy = submit.disabled = resend.disabled = reset.disabled = true;
    error.hidden = true;
    try {
      if (stage === 0 || (repeat && stage === 1)) {
        phone = input('phone').value.replace(/[\s()-]/g, '');
        if (/^9\d{8}$/.test(phone)) phone = '+51' + phone;
        if (!/^\+\d{7,15}$/.test(phone)) throw new Error('Revisa el celular y el código de país.');
        await post('/phone-code', { phone });
        input('sms').value = '';
        show(1);
      } else if (stage === 1) {
        if (!proof) {
          const verified = await post('/verify-phone', { phone, code: input('sms').value });
          if (!verified.token) throw new Error('No pudimos verificar tu celular.');
          proof = verified.token;
        }
        const preview = await post('/preview', {});
        if (!Number.isInteger(preview.balance)) throw new Error('No pudimos consultar tu saldo.');
        input('balance').textContent = preview.seller ? 'Perderás tu saldo de ' + preview.balance + ' créditos.' : '';
        input('sms').value = '';
        show(2);
      } else if (stage === 2 || (stage === 3 && repeat)) {
        if (!repeat) payload = {
          requestId: crypto.randomUUID(), kind: 'ACCOUNT_CLOSURE',
          contactEmail: input('email').value.trim(), confirmation: 'CERRAR_CUENTA',
        };
        await post('/contact-code', payload);
        input('code').value = '';
        show(3);
      } else if (stage === 3) {
        const result = await post('', { ...payload, code: input('code').value });
        if (result.id !== payload.requestId) throw new Error('Revisa el correo para confirmar la recepción.');
        clear();
        done.querySelector('output').textContent = result.id;
        show(4);
      }
    } catch (failure) {
      error.textContent = failure instanceof TypeError || failure.name === 'AbortError'
        ? 'No recibimos confirmación. Revisa tu conexión y tu correo antes de reintentar.' : failure.message;
      error.hidden = false;
    } finally { busy = submit.disabled = resend.disabled = reset.disabled = false; }
  }
  form.addEventListener('submit', event => { event.preventDefault(); void proceed(false); });
  resend.addEventListener('click', () => { if (stage === 1) proof = ''; void proceed(true); });
  reset.addEventListener('click', () => { clear(); show(0); input('phone').focus(); });
  window.addEventListener('pagehide', () => { clear(); show(0); });
  show(0);
  form.hidden = false;
})();
