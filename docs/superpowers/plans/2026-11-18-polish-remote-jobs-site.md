# ZdalnyStart Launch Legal Details Implementation Plan

> **For agentic workers:** Implement this plan inline with test-first changes and one final commit.

**Goal:** Prepare the Polish static site for launch by publishing complete operator and legal details, reducing the public site contract to four pages, and preserving the application and Thank You flows.

**Architecture:** Keep the dependency-free HTML/CSS/JavaScript structure. Treat `tests/test_site.py` as the public-page and legal-content contract, while the existing Node tests continue to lock the fail-closed form behavior.

**Tech Stack:** HTML5, CSS3, vanilla JavaScript, Python 3 `unittest`, Node.js test runner

## Global Constraints

- Brand and operator: ZdalnyStart.
- Postal address: al. Jana Pawła II 80/4, 00-175 Warszawa, Polska.
- Candidate, general, and complaint email: `rekrutacja@zdalnystart.pl`.
- Privacy email: `rodo@zdalnystart.pl`.
- Require exactly four public pages: Homepage, Privacy Policy, Terms of Use, and Thank You.
- Keep the application form and Thank You behavior unchanged.
- Do not add KRS, NIP, REGON, a company suffix, phone number, domain ownership claims, or inbox-operability claims.
- Keep legal-review guidance in project documentation, never in a visitor-facing warning.
- Make one commit and do not push.

---

## File Structure

- `index.html` — homepage, jobs, and unchanged application form.
- `privacy-policy/index.html` — complete Polish privacy notice.
- `terms-of-service/index.html` — complete Polish terms.
- `thank-you/index.html` — unchanged application confirmation behavior.
- `assets/css/site.css` — shared styles without obsolete standalone-information-page selectors.
- `tests/test_site.py` — four-page, legal-detail, placeholder, and reference contract.
- `tests/form.test.js` — unchanged form transport behavior tests.
- `README.md` — preview, integration, test, and internal legal-review guidance.
- `docs/superpowers/specs/2026-11-17-polish-remote-jobs-landing-design.md` — launch-ready design decisions.

### Task 1: Define the launch contract

**Files:**
- Modify: `tests/test_site.py`

**Interfaces:**
- Consumes: repository root and public HTML.
- Produces: assertions for the four-page site and exact legal details.

- [ ] Replace the required-page list with the Homepage, Privacy Policy, Terms of Use, and Thank You files.
- [ ] Assert that the former standalone information directory does not exist.
- [ ] Assert that every public HTML file has no incomplete legal marker, public draft warning, or meta description beginning with “Projekt”.
- [ ] Assert that the privacy page contains the postal address and a `mailto:` link for `rodo@zdalnystart.pl`.
- [ ] Assert that the terms page contains the postal address and a `mailto:` link for `rekrutacja@zdalnystart.pl`.
- [ ] Assert that public pages, CSS, README, design spec, and this plan contain no link to the removed route.
- [ ] Run the focused tests and confirm they fail for the missing launch content:

```bash
python3 -m unittest \
  tests.test_site.SiteContractTests.test_only_four_required_public_pages_exist \
  tests.test_site.SiteContractTests.test_public_html_has_no_legal_placeholders_or_draft_warnings \
  tests.test_site.SiteContractTests.test_legal_pages_contain_operator_address_and_correct_emails \
  tests.test_site.SiteContractTests.test_removed_contact_page_is_not_referenced -v
```

### Task 2: Publish complete legal copy and simplify navigation

**Files:**
- Modify: `privacy-policy/index.html`
- Modify: `terms-of-service/index.html`
- Modify: `index.html`
- Modify: `thank-you/index.html`
- Modify: `assets/css/site.css`
- Delete: the former standalone information page

**Interfaces:**
- Produces: visitor-facing legal pages with complete operator details.
- Preserves: `window.ZDALNYSTART_FORM_CONFIG.endpoint` and the existing form guard:

```javascript
event.preventDefault();
return endpoint.protocol === "https:" ? endpoint.href : null;
form.submit();
```

- Preserves: the homepage submit control contract:

```html
<button class="btn" type="submit" disabled>Wyślij aplikację</button>
```

- [ ] Replace the privacy draft description and all incomplete sections with complete Polish copy.
- [ ] State the 12-month maximum recruitment/contact retention period, consent withdrawal rule, and limited legal-obligation/claims extension.
- [ ] State that no transfer outside the EEA is planned and describe the Chapter V GDPR safeguard and policy-update condition for any future transfer.
- [ ] State that there are no solely automated decisions or profiling with legal or similarly significant effects.
- [ ] Replace the terms draft description and operator, correspondence, and complaint details.
- [ ] State that complaints are reviewed within 14 calendar days.
- [ ] Remove visitor-facing draft warnings.
- [ ] Limit header/footer destinations to Homepage, Jobs, Privacy Policy, and Terms of Use as context permits; retain existing application/jobs CTAs.
- [ ] Remove the obsolete page and its now-unused CSS.
- [ ] Run the focused Python tests until they pass.

### Task 3: Align documentation

**Files:**
- Modify: `README.md`
- Modify: `docs/superpowers/specs/2026-11-17-polish-remote-jobs-landing-design.md`
- Modify: `docs/superpowers/plans/2026-11-18-polish-remote-jobs-site.md`

- [ ] Document the exact operator, address, role inboxes, legal statements, and four-page public contract.
- [ ] Remove requirements for incomplete legal markers or a fifth public page.
- [ ] Keep qualified Polish legal review as an internal pre-launch recommendation.
- [ ] Continue to document the fail-closed HTTPS form integration and Thank You redirect handoff.

### Task 4: Verify and commit

- [ ] Run all Python tests:

```bash
python3 -m unittest discover -s tests -v
```

- [ ] Run all Node tests:

```bash
node --test tests/form.test.js
```

- [ ] Run whitespace validation:

```bash
git diff --check
```

- [ ] Start a bounded loopback HTTP server, request all four pages and their local references, then stop the server even on failure.
- [ ] Confirm no temporary HTTP server remains.
- [ ] Write the full implementation report under `.superpowers/sdd/`.
- [ ] Stage all intended tracked changes and create one descriptive commit without pushing.
