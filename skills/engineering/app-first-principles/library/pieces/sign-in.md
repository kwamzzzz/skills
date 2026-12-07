# Shared piece: sign-in and accounts

The rules live in one place: `house-style` rule 10, "Sign-in and sign-up screens meet the standard checklist" (`~/.claude/skills/house-style/SKILL.md`). Read it and turn each of its bullets into a Checklist item, with its Because taken from the rule's "Why". Don't copy the bullets here: two lists drift apart.

Beyond rule 10, a full account system also needs (each a Checklist item):

- **Sign out**, findable from any screen. Because people share devices.
- **Change password and email** from settings. Because addresses and passwords change, and a locked-in account gets abandoned.
- **Delete account**, with a clear warning of what is lost. Because people expect to leave cleanly, and the App Store and Google Play require it for apps with accounts.
- **Stay signed in** between visits, unless the person signs out. Because signing in every time feels broken.
- **Email check** (a confirmation link or code) before the account is trusted. Because a typo in an email address otherwise locks the person out for good.

Sketch for the page: sign-in screen with email field, password field with Show button, "Forgot password?" link, Sign in button, "Create account" link.
