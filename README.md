# Pi 5 Travel Router Manual

A beginner's build manual and pocket reference cards for a Raspberry Pi 5 travel router
running Raspberry Pi OS Trixie: a private Wi-Fi access point, WireGuard VPN with a kill switch,
and Pi-hole for DNS and DHCP.

Everything here uses placeholders (`<YOUR_USERNAME>`, `<VENUE_WIFI_NAME>`, example addresses
such as `192.168.77.1`). No real passwords, keys or network details are stored in this repo.

## What's in here

| Folder | Contents |
| --- | --- |
| `pdf/` | Finished PDFs. The full build manual, plus the pocket cards in three layouts (5x3 index cards, letter sheets with three cards per page, and the original card set). Each has a `-PRINT` version tuned for home printers. |
| `src/` | Sources. `data.py` holds the card content, `build.py` builds the card HTML, `small.py` builds the 5x3 and letter layouts, `style.css` styles them, and `cover*.html`, `banner.html` and `social-preview.html` are the cover, store banner and social preview designs. |
| `images/` | Rendered cover (screen and print), store banner, GitHub social preview (1280x640), and the cut-out photo used in them. |
| `promo/` | Teaser YouTube Short, its HTML source and render script, and the voiceover script. |

## Rebuilding the pocket cards

```sh
cd src
python3 build.py          # writes cards.html
python3 small.py card     # writes small-card.html (5x3 in pages)
python3 small.py sheet    # writes small-sheet.html (letter, 3 cards per page)
```

Open the HTML in Chromium and print to PDF with margins set to none and background graphics on.

## Related

- [RPi-Private-Router](https://github.com/Tim-Conroy/RPi-Private-Router): the router's scripts and configs.
- [pi5-wifi-lessons](https://github.com/Tim-Conroy/pi5-wifi-lessons): lessons learned along the way.
