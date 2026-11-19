# ZdalnyStart

## Local preview

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Open `http://127.0.0.1:8000/`.

## Form integration

Define `window.ZDALNYSTART_FORM_CONFIG.endpoint` as the third-party form provider's full `https:` POST endpoint before `assets/js/site.js` runs. The form stays disabled when this configuration is missing, malformed, or not HTTPS.

For example, place the configuration script before the site script:

```html
<script>
  window.ZDALNYSTART_FORM_CONFIG = {
    endpoint: "https://forms.example.com/applications",
  };
</script>
<script src="assets/js/site.js" defer></script>
```

Configure the provider to redirect successful submissions to the full deployed Thank You URL, including any hosting subpath (for example, `https://example.com/zdalnystart/thank-you/`). The site does not perform a local success redirect.

## Pre-launch legal review

Before launch, have qualified Polish counsel review the Privacy Policy and Terms of Use for the deployed service, its actual providers, and its recruitment process. Keep this recommendation in project documentation rather than displaying a draft warning to visitors.

Confirm that `zdalnystart.pl` is controlled by the operator and that the `rekrutacja@zdalnystart.pl` and `rodo@zdalnystart.pl` mailboxes are active before publishing the site.

## Tests

```bash
python3 -m unittest discover -s tests -v
node --test tests/form.test.js
```
