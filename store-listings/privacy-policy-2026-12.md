# Privacy Policy update, ready to publish (smartbirdid.com/privacy/)

Store, 2026-12-04. Owner's scope: §6, §7, §10. Everything else is the live text (effective October 30, 2026, read
2026-12-04), unchanged. Not legal advice.

**Goes live:** the day point-in-time recovery (7 days) is on and read back in all four regions (NA, EU, AU, India). Cloud's
plan has no day for it yet; owner: after 12-23. Set "Effective date" to that day.

**Second update, Wed Jan 13, 2027** (AU's background functions move to Sydney, Cloud plan `d7b1b89`): in §10, replace the
Hong Kong sentence with "in the Australia edition, some requests from the app (such as signing in, account deletion and older
photo identification) are handled in Hong Kong;". Only if the move happens that day.

**Sources for each change**
- **§6:** 0.1° is about 11 km north to south, about 8 km east to west at 45° and about 5.5 km at 60°. Only iOS 5.1.6 and earlier
  use the legacy function, which gets the country, state, nearest city and month, with no coordinates (Cloud r765 `62af2d7`).
- **§7:** owner, 2026-12-04: no backups or exports; PITR 7 days in all four. Server logs are kept 30 days. They carry account
  IDs, never photos or coordinates (r765).
- **§10:**
  - databases: NA `nam5`, EU `eur3`, AU Sydney, India Mumbai;
  - member photos and sounds: EU `EU`, AU `australia-southeast1`, India `ASIA-SOUTH1` (Cloud `0d727cc`);
  - no bucket outside its region holds member data (Cloud `8d6f433`);
  - Firebase Authentication is in the US (r765 `b9fd934`);
  - the Hong Kong functions are listed in `cloud-2026-12-04-report.md` §2.

  The text says "stored in", never "only" or "never leaves", because sign-in, Photo ID and AU processing happen elsewhere.

---

Privacy Policy

Effective date: [the day PITR is on in all four regions]

Smart Bird ID (the “Service”) is operated by Yellow Cardinal Inc. (“Smart Bird ID”, “we”, “us”, or “our”). This Privacy Policy explains how we collect, use, disclose, and protect information when you use the Service.

## 1. Information We Collect

### Information you provide to us

We may collect information that you provide directly to us, including:

- Account information such as your email address, username, display name, and optional profile details.
- User content you upload or submit, such as photos, videos, sound recordings, comments, captions, notes, bird sightings, and other materials.
- Communications you send to us, including support requests, emails, and feedback.

### Information collected automatically

We may automatically collect certain information when you use the Service, including:

- Device and technical information, such as device type, operating system, app version, language, identifiers, and diagnostics.
- Usage information, such as interactions with features, screens viewed, crashes, performance data, and other analytics data.
- Location information if you allow it, including precise location, for example to record where a sighting happened or to show birds near you.

## 2. How We Use Information

We may use information to:

- Provide, operate, maintain, and improve Smart Bird ID.
- Enable bird identification, bird logging, community, learning, and other app features.
- Provide customer support and respond to questions or requests.
- Monitor performance, analyze usage, fix bugs, and improve safety and reliability.
- Protect the Service, our users, and our rights, including detecting misuse, fraud, abuse, or technical issues.
- Communicate with you about updates, features, policy changes, or other important notices.

## 3. User-Generated Content

The Service may allow you to upload or submit photos, videos, sound recordings, and other content (“User Content”).

User Content may be displayed within Smart Bird ID, including in community features, challenges, feeds, or similar areas of the Service.

We may review, moderate, remove, feature, or organize User Content to operate and improve the Service.

We may use User Content to promote Smart Bird ID on our website and official channels, including official social media accounts such as Instagram, YouTube, TikTok, Facebook, or similar platforms.

When appropriate, we may credit the contributor by username, display name, or general location.

If you would like your content removed from promotional use, contact us at hello@smartbirdid.com. We will make reasonable efforts to honor valid requests, subject to technical, legal, and operational constraints.

## 4. Sharing of Information

We may share information in the following situations:

- With service providers who help us operate the app, such as hosting, storage, analytics, crash reporting, artificial intelligence, and support tools.
- When required by law, regulation, legal process, or governmental request.
- To protect the rights, property, or safety of Yellow Cardinal Inc., Smart Bird ID, our users, or others.
- In connection with a merger, acquisition, financing, reorganization, bankruptcy, sale of assets, or similar business transaction.

## 5. Analytics and Third-Party Services

Smart Bird ID may use third-party services, including Firebase services provided by Google, to support analytics, diagnostics, crash reporting, hosting, storage, and performance monitoring.

Google Privacy Policy: https://policies.google.com/privacy?hl=en

Purchases and subscriptions are processed by Apple and Google, who keep their own records. We use Mux to deliver some videos and measure playback. If you sign in with Apple or Google, they provide us with the details needed to create your account.

## 6. AI Features

Photo identification uses artificial intelligence services from Google (Gemini) and OpenAI. When you identify a bird from a photo, we send the photo, including a cropped version if there is one, to these providers to get a result. We also send the region, the month and, if you’ve allowed location, an approximate location, rounded to about a tenth of a degree (about 11 km north to south, and less east to west). Older versions of the app send the nearest town or region instead. We don’t include your name, email address or account ID in these requests.

AI results can be wrong. Please don’t rely on them where a mistake could matter, such as deciding whether a bird is safe to handle.

Sound identification runs on your device, and your recordings aren’t sent to these AI services.

Google’s and OpenAI’s handling of this information is covered by their own terms and privacy policies.

OpenAI Privacy Policy: https://openai.com/policies/privacy-policy/

## 7. Data Retention

We retain information for as long as reasonably necessary to provide the Service, comply with legal obligations, resolve disputes, enforce agreements, and support legitimate business operations.

If you delete your account, you disappear from the app right away and your data is erased from our servers within 30 days. Comments you left on other people’s posts stay, but show as “Deleted user”. We keep a deletion record with no name, email or account details, so that a deleted account can’t come back. Crash reports and app statistics are kept by Google Firebase for a limited time. They don’t include your name or email, but they may include a device or account identifier. Apple and Google keep their own purchase records. Deleting your account doesn’t cancel a subscription.

We don’t keep backups or exports of our databases. Deleted information can be recovered for up to 7 days, for safety, and is then gone. Our server logs may include your account ID, but not your photos or locations. They are kept for 30 days.

## 8. Data Security

We use reasonable administrative, technical, and organizational safeguards designed to protect information. However, no method of transmission over the Internet or method of electronic storage is completely secure.

## 9. Children’s Privacy

Smart Bird ID is intended for a general audience and may be used by children with the supervision of a parent or guardian.

We do not knowingly collect personal information from children under the age of 13 without appropriate parental consent where required by law. Parents and guardians should supervise children when using the Service and when sharing any content through it.

If you believe that a child has provided personal information without appropriate consent, please contact us at hello@smartbirdid.com, and we will take reasonable steps to investigate and, when appropriate, remove the information.

## 10. International Users

Where your information is stored depends on your edition of the app. Your profile, your posts and the birds you save, with their photos, sounds and places, are stored in the United States for the North America edition, in the European Union for the UK & Europe edition, in Australia for the Australia edition, and in India for the India edition.

Some processing happens elsewhere: sign-in is handled in the United States; photo identification sends the photo and an approximate location to Google and OpenAI (see section 6); in the Australia edition, notifications, the checks that remove exact locations from posts, account deletion and some requests from the app (such as signing in and older photo identification) are handled in Hong Kong; and notifications and server logs use Google services that aren’t kept in one country.

We and our service providers may also process information in Canada and other countries where we operate, which may have different data protection laws from yours. When you create an account or start a backup, we ask you to agree to this.

## 11. Your Choices

- You can manage device permissions, such as camera, microphone, photos, and location, in your device settings.
- You can delete your account and its data at any time in the app, under Settings → Account → Delete account, or by email. See https://smartbirdid.com/account-deletion/ for details.
- You may request access to or correction of your information by contacting us.
- You may request removal of certain User Content, subject to our legal and operational obligations.

## 12. Changes to This Privacy Policy

We may update this Privacy Policy from time to time. If we make changes, we will post the updated version on this page and update the effective date above.

## 13. Contact

If you have any questions about this Privacy Policy, please contact us at:

hello@smartbirdid.com
