# Mobile App Store Optimization (ASO)

If Android or iOS applications exist, audit:

- App name, subtitle, short description and full description.
- Relevant keywords and search intent.
- App category and target audience.
- App icon, screenshots, feature graphics and preview videos.
- Store listing conversion opportunities.
- Localized store listings where justified.
- Ratings, reviews and user feedback.
- App indexing, deep links, Android App Links and iOS Universal Links.
- Website-to-app conversion and installation flows.
- Google Play Data Safety and Apple App Privacy disclosures.
- Store policies, permissions and account deletion requirements.
- SDK versions, target API requirements and release configuration.

Use Play Console and App Store Connect data when authorized and available.

Ensure website SEO and app store optimization support each other without duplicating or misrepresenting product capabilities.

## Mobile security (when applicable)

Apply OWASP MASVS/MASTG from the registry. Additionally check:

- Permissions are minimal and justified at runtime; photo/file access uses platform pickers where possible instead of broad storage access.
- Sensitive data lives in platform secure storage (Keychain/Keystore), never in plain preferences or logs.
- Deep links / App Links are verified and cannot be hijacked to reset passwords or bypass auth.
- Network security: TLS enforced, certificate pinning where justified, cleartext traffic off.
- WebViews cannot be abused to bypass store billing rules or platform policies.
- Digital goods billing follows the store's current payments policy for every target region (for example Play Billing or an officially enrolled alternative-billing program with its reporting and fee requirements). A third-party payment WebView on its own is not a compliant billing implementation.
- Crash handling, offline behaviour and background-sync recovery do not lose user data or re-grant entitlements.

