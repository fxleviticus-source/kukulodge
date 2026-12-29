# Kuku Royal Lodge: demo website (Nova Web Studio)

8 static pages: Home, Rooms, Facilities, Dining, Events, Around Ndola, Gallery, Contact.
Same design system as the Golden Days demo, with a text wordmark and sun mark in place of a logo.

Edit `config/site.json`, then run `python3 build.py` to rebuild the pages.
Open `index.html` in a browser, or upload the folder to Netlify Drop.

## Needs confirming with the lodge (nothing here was invented)
All facts come from third-party travel listings (Expedia etc.), not from the lodge.
- **Phone, WhatsApp, email, Facebook, Instagram:** none were found. Fill `phone`, `wa` (digits with country code, e.g. 260977000000), `email` and `social` in `config/site.json`. Until then: Call and WhatsApp buttons are hidden, and the Enquire button opens WhatsApp without a number.
- **Rates:** shown as "Rate on request".
- **Rooms and facilities:** Economy Double (30 m2) and Executive Double (45 m2), pool, restaurant and bar, meeting rooms, shuttle (about USD 15 per person one way) and laundry all need checking.
- **Check-in/out and breakfast hours:** check-in from 12:30 PM, check-out by 10 AM, breakfast 7 to 10 AM.
- **Menus, meeting-room capacity, packages.**
- **Photos:** free Unsplash stock images, labelled as stock on the site. Replace with the lodge's own photos.
- **Logo:** none exists. Add one later in place of the text wordmark.
- **Domain:** replace YOUR-DOMAIN.com in `config/site.json`.
- The review rating found online (7.6/10 from 5 reviews) is deliberately not shown.
