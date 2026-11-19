# Polish Remote Jobs Landing Page Design

## Objective

Build a public-facing Polish recruitment landing page that preserves the reference page’s remote-work positioning and section flow while presenting a more contemporary, minimalist design. The page should lead with clear earning potential, help job seekers compare roles, and collect applications through a form prepared for later third-party integration.

## Audience and Traffic

- Polish-speaking job seekers interested in remote work.
- Visitors arriving primarily from Google Ads.
- Users may be seeking either additional income or regular full-time work.

The copy must remain suitable for Google Ads. It may emphasize money and financial flexibility, but it must not promise employment, guaranteed earnings, or specific personal outcomes.

## Brand and Visual Direction

Use the brand and operator name **ZdalnyStart**.

The visual system will use:

- Forest green for primary actions and structural emphasis.
- Clay/terracotta for earnings and editorial accents.
- Warm ivory and sage backgrounds.
- Large, readable Polish typography.
- Photorealistic remote-work imagery stored locally.
- Rounded editorial image crops and asymmetric layouts.
- Minimal borders and shadows.

The hero photograph must keep the person’s face and upper body visible and centered within its crop on desktop and mobile.

## Landing Page Structure

1. **Header**
   - ZdalnyStart logo.
   - Anchor navigation to jobs, process, benefits, and FAQ.
   - “Aplikuj teraz” CTA scrolling to the application form.

2. **Hero**
   - Money-first headline featuring an orientational rate of up to 55 PLN gross per hour.
   - Supporting copy explaining full-time and part-time remote roles.
   - Aspirational copy about strengthening a household budget, saving for goals, and gaining financial flexibility.
   - Explicit disclosure that rates are orientational and depend on role, contract, experience, and hours.
   - CTA to view jobs.

3. **Work Models**
   - Part-time and full-time options.
   - Direct explanations of typical hours and working arrangements.
   - Short income-focused sentence explaining how additional hours may support a monthly budget.

4. **Job Listings**
   - Six example remote roles in a responsive three-by-two grid.
   - Role type, duties, requirements, and orientational gross hourly rate.
   - Each card’s “Aplikuj” CTA scrolls to the form.
   - The section clearly states that availability may change.

5. **Application Form**
   - Name, email, and phone fields.
   - Required privacy/contact consent.
   - Native validation and accessible labels.
   - Clear third-party integration points in the implementation without exposing internal notes to visitors.
   - Successful submission will be compatible with redirecting to the Thank You page.

6. **Recruitment Process**
   - Choose an offer.
   - Submit an application.
   - Discuss the role if the profile meets current requirements.
   - Review pay, schedule, and duties before deciding.

7. **Benefits**
   - Clear role information.
   - Choice of working hours.
   - Online application and early recruitment stages.
   - Ability to review conditions before accepting an offer.
   - Photorealistic supporting image.

8. **Testimonials**
   - Use the seven customer-supplied testimonials with the provided names, roles, cities, star ratings, and exact meaning.
   - Feature Magda’s longer story in a larger editorial card.
   - Retain Ania’s balanced critical feedback to avoid an artificially perfect presentation.
   - Use a natural mix of anonymous profile avatars: cropped object/animal photographs and initials on muted backgrounds; do not use human faces.
   - Omit relative timestamps because they become inaccurate on a static page.
   - Display an individual-results disclaimer next to testimonials containing earnings or payout-timing claims.
   - Do not add invented quotes, photos, verification labels, or outcomes.

9. **FAQ**
   - Application cost.
   - Part-time availability.
   - Experience requirements.
   - Factors affecting pay.
   - What happens after submission.
   - Explicit statement that submitting an application does not guarantee employment.

10. **Footer**
   - Navigation and legal links.
   - Earnings disclaimer.
   - Copyright and working brand.

The redundant statistics strip, fabricated testimonials, repeated trust-card section, preview labels, and geography-specific audience claims are excluded.

## Secondary Pages

All secondary pages will use the same header, footer, colors, typography, and responsive behavior.

### Privacy Policy

Provide a structured Polish GDPR privacy notice covering:

- Controller identity and contact details.
- Purposes and legal bases.
- Data categories.
- Recipients and processors.
- Retention.
- User rights and complaint rights.
- International transfers, if applicable.
- Automated decision-making, if applicable.
- Contact information.

Identify the administrator as ZdalnyStart, al. Jana Pawła II 80/4, 00-175 Warszawa, Polska, with privacy correspondence directed to `rodo@zdalnystart.pl`. Retain current-recruitment and candidate contact data for no longer than 12 months after application, or until consent is withdrawn where consent applies; preserve data longer only to the extent required for legal obligations or claims. State that transfers outside the EEA are not planned and that any future transfer will use Chapter V GDPR safeguards after the policy is updated. State that no solely automated decision-making or profiling produces legal or similarly significant effects.

### Terms of Use

Cover:

- Service-provider identification.
- Informational purpose of the site.
- No guarantee of employment or earnings.
- Application and contact rules.
- Acceptable use.
- Intellectual property.
- Availability and liability.
- Complaints and contact.
- Governing law.

Identify the service provider and operator as ZdalnyStart, al. Jana Pawła II 80/4, 00-175 Warszawa, Polska. Use `rekrutacja@zdalnystart.pl` for candidate, general, and complaint correspondence. Complaints are reviewed within 14 calendar days.

### Thank You

Provide:

- Confirmation that the application was sent.
- Clear statement that submission is not an employment offer or guarantee.
- Explanation that contact occurs only where the profile matches an available role.
- Links back to jobs and the home page.

## Form Integration

The first implementation will include a complete native form UI and a documented integration hook. It will not persist personal data locally. The future third-party provider will own transport and database storage.

The implementation must not claim successful submission unless the integration reports success. The Thank You page is the intended success destination once the third-party integration is configured. The public site consists of four pages: Homepage, Privacy Policy, Terms of Use, and Thank You.

## Pre-launch Legal Review

Qualified Polish counsel should review the legal pages against the final hosting, form provider, and recruitment process before launch. This remains internal launch guidance and must not appear as a public warning banner.

## Accessibility and Responsive Behavior

- Semantic HTML landmarks and heading hierarchy.
- Keyboard-accessible links, controls, and FAQ disclosure widgets.
- Associated labels for every form field.
- Visible focus states.
- Sufficient color contrast.
- Descriptive image alternative text.
- No horizontal overflow at mobile widths.
- Comfortable font sizing and touch targets.

## Verification

Before completion:

- Validate every internal link and anchor.
- Confirm every page loads without missing assets.
- Test desktop and mobile layouts.
- Check the hero crop at desktop and mobile widths.
- Test native form validation.
- Confirm the four required public pages contain no legal placeholders or draft-warning banners.
- Confirm the operator address and role-based email addresses appear on the correct legal pages.
- Confirm navigation has no link to a separate contact destination.
- Confirm no unsupported guarantees, fabricated testimonials, or hidden local storage.
- Run an HTML/link check and manually inspect the public preview.
