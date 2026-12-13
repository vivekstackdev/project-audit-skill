# Privacy & Legal Compliance Audit

Determine applicability from the actual business, jurisdiction, audience and data processing — never assume. Verify current requirements from official sources and record the source and date. Distinguish technical findings from matters that need qualified legal review; this module is an engineering checklist, not legal advice.

## Data inventory

Create a complete data map covering:

- Registration, contact and feedback forms.
- Personal and business information.
- Payment, subscription and invoice information.
- Uploaded files, images and media (including photos of people).
- Device information, permissions and identifiers.
- Cookies, localStorage, sessionStorage and mobile storage.
- Analytics, advertising, tracking pixels and third-party SDKs.
- Email, SMS, WhatsApp/chat and other external integrations.
- Server logs, IP addresses, databases, queues and backups.
- AI providers and any external data processing.

| Data | Collection Source | Purpose | Storage | Third-Party Sharing | Retention | Risk |
|---|---|---|---|---|---|---|

## Privacy checks

- Data minimization: collect only what a stated purpose needs.
- Privacy notices and consent where required; consent must be specific and withdrawable.
- Permission requests and consent withdrawal paths.
- Data access/copy, correction, deletion and grievance handling — including an in-product path where feasible, not only an email address.
- Retention limits that are actually enforced by jobs/lifecycle rules, and deletion that covers files, backups and derived data, with honest exceptions (for example tax records).
- Public-route problems: legal/deletion pages must stay reachable signed-out.
- Third-party processors named accurately in disclosures, including every active sub-processor that receives personal data.
- Cross-border transfers and processor contracts where applicable.
- Children's privacy requirements where applicable; age gates/attestations enforced by the backend, not only stated in copy.
- Sensitive data protection: hashing, encryption, token storage, log redaction.
- Consistency between actual collection (code, SDKs, network calls) and published disclosures.

## India — check current official sources for

- Digital Personal Data Protection Act, 2023 and the applicable DPDP Rules, including commencement status.
- Information Technology Act and IT (Intermediary) Rules — grievance officer/contact, publishing rules, complaint handling timelines where applicable.
- CERT-In directions (incident reporting, log retention) where applicable.
- Consumer Protection Act and E-Commerce Rules — seller/grievance details, refund and cancellation disclosures, pricing transparency.
- Misleading advertisement guidelines — marketing claims, counts, ratings and guarantees need evidence.
- GST, taxation and invoicing requirements; payment gateway and recurring-payment mandate rules.
- Intellectual property and copyright requirements for user content and AI outputs.

For other markets, assess relevant privacy, consumer protection and industry-specific regulations (for example GDPR/ePrivacy in the EU) where applicable.

## Legal pages to review (only those that apply)

Privacy Policy, Terms of Service/Use, Refund & Cancellation Policy, Contact & Grievance Information, Cookie Policy (only if cookies/storage actually used — disclose actual storage, do not force a banner where no non-essential tracking exists), Acceptable Use Policy, Subscription Terms, Data Processing Agreement, Shipping/Returns or other business-specific policies.

Verify each page: reachable signed-out and signed-in, linked from signup/login/footer/checkout where users need it, no broken routes, governing law/jurisdiction where appropriate, and no contradictions with checkout UI, FAQs or in-app copy (for example expiry or refund wording must match everywhere).

## Classification

Classify every legal finding as: currently mandatory / future requirement / recommended practice / not applicable / requires professional legal verification.

Never invent company names, registration numbers, GST numbers, addresses, phone numbers or legal claims. Use placeholders and request missing owner information. Never publish a home address on a website merely because a store listing or form asks for one — confirm the exact legal requirement for that surface first.
