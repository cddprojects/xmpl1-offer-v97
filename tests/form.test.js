const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const SCRIPT = fs.readFileSync(
  path.join(__dirname, "..", "assets", "js", "site.js"),
  "utf8",
);

function loadFormScript(config, { includeConfig = true } = {}) {
  const eventLog = [];
  const status = { textContent: "" };
  const submitButton = { disabled: true };
  const listeners = {};
  const form = {
    action: "",
    disabledAtNativeSubmit: null,
    nativeSubmitCount: 0,
    reportValidity: () => true,
    addEventListener(type, listener) {
      listeners[type] = listener;
    },
    querySelector(selector) {
      assert.equal(selector, 'button[type="submit"]');
      return submitButton;
    },
    submit() {
      this.disabledAtNativeSubmit = submitButton.disabled;
      this.nativeSubmitCount += 1;
    },
  };
  const window = {};

  if (includeConfig) {
    let currentConfig = config;
    Object.defineProperty(window, "ZDALNYSTART_FORM_CONFIG", {
      configurable: true,
      get() {
        eventLog.push("read-config");
        return currentConfig;
      },
      set(value) {
        currentConfig = value;
      },
    });
  }

  const document = {
    querySelector(selector) {
      if (selector === "#application-form") return form;
      if (selector === "#form-status") return status;
      throw new Error(`Unexpected selector: ${selector}`);
    },
  };

  vm.runInNewContext(SCRIPT, { document, URL, window });
  eventLog.length = 0;

  function dispatchSubmit() {
    const event = {
      preventDefault() {
        eventLog.push("prevent-default");
      },
    };
    listeners.submit(event);
  }

  return { dispatchSubmit, eventLog, form, status, submitButton };
}

test("empty endpoint keeps submission disabled and fails closed", () => {
  const page = loadFormScript({ endpoint: "" });

  assert.equal(page.submitButton.disabled, true);
  assert.equal(
    page.status.textContent,
    "Wysyłanie aplikacji jest obecnie niedostępne. Spróbuj ponownie później.",
  );
  page.dispatchSubmit();

  assert.equal(page.eventLog[0], "prevent-default");
  assert.equal(page.form.nativeSubmitCount, 0);
  assert.match(page.status.textContent, /niedostępne/i);
});

test("missing endpoint is handled without throwing", () => {
  const page = loadFormScript({});

  assert.equal(page.submitButton.disabled, true);
  assert.doesNotThrow(() => page.dispatchSubmit());
  assert.equal(page.eventLog[0], "prevent-default");
  assert.equal(page.form.nativeSubmitCount, 0);
});

test("missing and malformed configuration are handled without throwing", () => {
  for (const setup of [
    { includeConfig: false },
    { config: null },
    { config: "https://forms.example/apply" },
    { config: { endpoint: 42 } },
  ]) {
    const page = loadFormScript(setup.config, setup);
    assert.equal(page.submitButton.disabled, true);
    assert.doesNotThrow(() => page.dispatchSubmit());
    assert.equal(page.form.nativeSubmitCount, 0);
  }
});

test("non-HTTPS endpoint cannot submit personal data", () => {
  const page = loadFormScript({ endpoint: "http://forms.example/apply" });

  assert.equal(page.submitButton.disabled, true);
  page.dispatchSubmit();

  assert.equal(page.eventLog[0], "prevent-default");
  assert.equal(page.form.nativeSubmitCount, 0);
  assert.equal(page.form.action, "");
});

test("valid HTTPS endpoint enables and submits only after fail-closed guard", () => {
  const page = loadFormScript({
    endpoint: "https://forms.example/apply?campaign=remote",
  });

  assert.equal(page.submitButton.disabled, false);
  page.dispatchSubmit();

  assert.deepEqual(page.eventLog.slice(0, 2), [
    "prevent-default",
    "read-config",
  ]);
  assert.equal(
    page.form.action,
    "https://forms.example/apply?campaign=remote",
  );
  assert.equal(page.form.disabledAtNativeSubmit, true);
  assert.equal(page.submitButton.disabled, true);
  assert.equal(page.form.nativeSubmitCount, 1);
  assert.equal(page.status.textContent, "");
});
