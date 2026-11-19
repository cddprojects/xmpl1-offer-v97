function getSecureFormEndpoint() {
  const config = window.ZDALNYSTART_FORM_CONFIG;

  if (
    !config ||
    typeof config !== "object" ||
    typeof config.endpoint !== "string"
  ) {
    return null;
  }

  try {
    const endpoint = new URL(config.endpoint);
    return endpoint.protocol === "https:" ? endpoint.href : null;
  } catch {
    return null;
  }
}

const UNAVAILABLE_MESSAGE =
  "Wysyłanie aplikacji jest obecnie niedostępne. Spróbuj ponownie później.";
const form = document.querySelector("#application-form");

if (form) {
  const status = document.querySelector("#form-status");
  const submitButton = form.querySelector('button[type="submit"]');
  const configuredEndpoint = getSecureFormEndpoint();
  submitButton.disabled = !configuredEndpoint;
  status.textContent = configuredEndpoint ? "" : UNAVAILABLE_MESSAGE;

  form.addEventListener("submit", (event) => {
    event.preventDefault();

    const endpoint = getSecureFormEndpoint();
    if (!endpoint) {
      submitButton.disabled = true;
      status.textContent = UNAVAILABLE_MESSAGE;
      return;
    }

    if (!form.reportValidity()) {
      return;
    }

    status.textContent = "";
    form.action = endpoint;
    submitButton.disabled = true;
    form.submit();
  });
}
