<p align="center">
  <img src="images/social-preview-1280x640.png" alt="The Private Travel Router: a beginner's build manual by Tim Conroy" width="100%">
</p>

<h1 align="center">The Private Travel Router</h1>

<p align="center">
  <b>Turn a Raspberry Pi 5 into your own WPA3-only, ad-blocking VPN travel router.</b><br>
  Step by step. No technical background needed.
</p>

<p align="center">
  <a href="https://github.com/Tim-Conroy/pi5-travel-router-manual/releases/latest/download/Pi5-Travel-Router-Build-Manual.pdf"><b>⬇ Download the manual (PDF)</b></a>
  &nbsp;·&nbsp;
  <a href="pdf/Pocket-Cards-3x5-index-card.pdf">Pocket cards</a>
  &nbsp;·&nbsp;
  <a href="promo/Travel-Router-Teaser-Short.mp4">Watch the teaser</a>
</p>

---

## Who it's for

You travel, and you connect to Wi-Fi you don't control: hotels, RV parks, campgrounds,
cafés, or a Starlink Mini on the road. You want every phone, laptop and tablet you own
protected on those networks, without installing a VPN app on each one, and you've never
built anything like this before.

If you can follow a recipe and copy a command, you can build this. Every step tells you
exactly what to type and what you should see before you move on. Plan on 3 to 4 hours,
most of it waiting for downloads.

## What you build

A pocket-sized router that sits between your devices and any public Wi-Fi:

- **Your own private Wi-Fi, WPA3 only.** No WPA2 fallback, so no offline password cracking.
- **Full-tunnel WireGuard VPN.** Every device's traffic is encrypted. The hotel or Starlink
  sees only scrambled traffic heading to your VPN provider (the manual uses Proton VPN).
- **Kill switch.** If the VPN drops, the internet stops instead of leaking unprotected traffic.
- **Pi-hole.** Hands out addresses and blocks ads, trackers and malware sites for every device.
- **Locked-down Pi.** A firewall that blocks anyone on the outside network, plus SSH key
  login and other hardening.

```
Your devices ──WPA3──▶ Pi 5 travel router ══ encrypted VPN tunnel ══▶ Internet
                        (hotel / café / Starlink Wi-Fi sees only the tunnel)
```

Written for **Raspberry Pi OS Trixie (Debian 13)**, **Pi-hole v6**, hostapd, WireGuard and nftables.

## What's in the manual

| | |
| --- | --- |
| **Before you start** | How it works in plain words, how to read the manual, shopping list |
| **Step 1** | Put Raspberry Pi OS (Trixie) on the microSD card |
| **Step 2** | Update the Pi and install the software |
| **Step 3** | Set up the uplink Wi-Fi (home, Starlink) |
| **Step 4** | Create your private WPA3-only Wi-Fi |
| **Step 5** | Install Pi-hole for addresses and ad blocking |
| **Step 6** | Set up the VPN tunnel (WireGuard) |
| **Step 7** | Turn on the firewall and kill switch, then the VPN |
| **Step 8** | Harden the Pi |
| **Step 9** | Check everything works |
| **Daily use** | Home, Starlink, hotels, cafés and campgrounds, including Wi-Fi login pages |
| **Troubleshooting** | What you'll see, why, and the fix |
| **Appendix** | A private worksheet for your own names and passwords |

## Parts list

| Item | Notes |
| --- | --- |
| Raspberry Pi 5, 4 GB or 8 GB | 2 GB works; 4 GB gives headroom |
| Official Raspberry Pi 27 W USB-C power supply | Weak power causes random Wi-Fi drops. In a car or RV, use a 5 V / 5 A USB-C supply |
| Raspberry Pi Active Cooler, or a case with a fan | Keeps the Pi from slowing down when hot |
| microSD card, 32 GB or larger, A2 rated | An NVMe SSD on an M.2 HAT+ is an optional upgrade |
| **ALFA AWUS036ACS** USB Wi-Fi adapter | Broadcasts your private WPA3 Wi-Fi. Its driver is built into Raspberry Pi OS. The manual was written and checked against this exact model |
| A computer with an SD card reader | Windows, Mac or Linux |
| Monitor with micro-HDMI cable and a USB keyboard | First setup only, strongly recommended |
| A phone with mobile data | To read the manual while your laptop is on the Pi's Wi-Fi |

You'll also need a **VPN account that offers WireGuard config files** (the manual uses
Proton VPN Plus; the whole router counts as one device). A Starlink Mini or other portable
internet is optional.

## Pocket cards

Twelve 5×3 cards for the road, so you don't need the full manual once the router is built:
which card to use, connecting at every power-up, finding a venue's network, open and
password Wi-Fi, hotel login pages, Starlink and home, checking out, quick fixes, venue tips
and good habits.

| Format | Screen | Home printer |
| --- | --- | --- |
| 5×3 index cards (one per page) | [PDF](pdf/Pocket-Cards-3x5-index-card.pdf) | [PDF](pdf/Pocket-Cards-3x5-index-card-PRINT.pdf) |
| Letter sheets, three cards per page, cut along the lines | [PDF](pdf/Pocket-Cards-3x5-letter-sheets.pdf) | [PDF](pdf/Pocket-Cards-3x5-letter-sheets-PRINT.pdf) |
| Original card set | [PDF](pdf/Travel-Router-Pocket-Cards.pdf) | [PDF](pdf/Travel-Router-Pocket-Cards-PRINT.pdf) |

The **-PRINT** versions are tuned for home printers.

## The teaser

A 30-second vertical Short introducing the build:
[Travel-Router-Teaser-Short.mp4](promo/Travel-Router-Teaser-Short.mp4)
([voiceover script](promo/Voiceover-Script.pdf)).

## Your privacy

Every network name, password, key and address in the manual and cards is a placeholder,
such as `<YOUR_USERNAME>` or `192.168.77.1`. Keep your real values in the worksheet at
the back of the manual, somewhere private, and never paste them into GitHub, a video or
any other public place.

## Repo layout

| Folder | Contents |
| --- | --- |
| `pdf/` | The manual and pocket cards, screen and print versions |
| `src/` | Card sources: `data.py` (content), `build.py` and `small.py` (layouts), `style.css`, plus the cover, banner and social preview designs as HTML |
| `images/` | Rendered cover, store banner, social preview and photo |
| `promo/` | The teaser Short, its HTML source and render script, and the voiceover script |

To rebuild the pocket cards: `cd src`, then `python3 build.py`, `python3 small.py card` or
`python3 small.py sheet`. Open the HTML in Chromium and print to PDF with margins set to
none and background graphics on.

## Related

- [RPi-Private-Router](https://github.com/Tim-Conroy/RPi-Private-Router): the router scripts the manual installs.

## License

Free to download, print and share under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).
Please credit Tim Conroy / Bros Who Know Stuff, and don't sell it.

## Disclaimer

Provided as is, for educational use, with no warranty. You build and use the router at your
own risk. Follow your local laws and each network's rules; some countries restrict VPN use.
No security tool is perfect: this greatly reduces risk on shared networks but doesn't make
you anonymous. Raspberry Pi, ALFA Network, Proton VPN, Pi-hole, WireGuard and Starlink are
trademarks of their owners; this project isn't affiliated with or endorsed by any of them.

---

<p align="center">© 2026 Tim Conroy · Bros Who Know Stuff · Edition 1.0 · CC BY-NC 4.0</p>
