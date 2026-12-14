import html
# Each card: (number, kicker, title, list of blocks). Block kinds: ("p", text), ("cmd", text), ("warn", text), ("ok", text), ("steps", [..])
C = []
def card(kicker, title, *blocks): C.append((kicker, title, blocks))

card("START HERE", "Which card do I need?",
  ("p", "Answer top to bottom. Stop at the first yes."),
  ("steps", [
    "<b>Pi just powered on?</b> Card 2",
    "<b>On Starlink or at home?</b> Card 7",
    "<b>New hotel, RV park, café or campground Wi-Fi?</b> Card 3 to find it",
    "<b>Network shows no lock / no password?</b> Card 4",
    "<b>It needs a password?</b> Card 5",
    "<b>A web page asks for a room number, site code or \"Accept\"?</b> Card 6",
    "<b>Leaving the place?</b> Card 8",
    "<b>Something's wrong?</b> Cards 9 and 10",
  ]),
  ("p", "Commands run <b>on the Pi</b>. Replace anything in &lt;angle brackets&gt;, brackets included."))

card("EVERY POWER-UP", "Connect to your router",
  ("steps", [
    "Wait 2 minutes after plugging in.",
    "Join <b>your private Wi-Fi</b> on your laptop or phone (never the hotel's).",
    "Open Terminal (or an SSH app on your phone) and log in:",
  ]),
  ("cmd", "ssh &lt;YOUR_USERNAME&gt;@192.168.&lt;N&gt;.1"),
  ("steps", ["Check you're protected:"]),
  ("cmd", "sudo travel-vpn status"),
  ("ok", "Tunnel: UP · Kill switch: ON · a VPN address"),
  ("p", "Shutting down: <code>sudo shutdown -h now</code>, wait for the green light to stop, then unplug."))

card("STEP 1 AT ANY VENUE", "Find the network",
  ("cmd", "sudo nmcli dev wifi rescan ifname wlan0\nnmcli -f SSID,SIGNAL,SECURITY \\\n  dev wifi list ifname wlan0"),
  ("p", "Read the <b>SECURITY</b> column:"),
  ("table", [("--", "Open: card 4 (then maybe card 6)"), ("WPA2", "Password: card 5"), ("WPA3", "Password: card 5, use <code>sae</code>"), ("WPA2 WPA3", "Password: card 5")]),
  ("p", "Pick the strongest SIGNAL with the venue's exact name. Ask staff if two look alike. Ignore names like \"FREE WIFI\" that staff don't confirm."),
  ("p", "Pick a short profile name you'll remember: <code>HOTEL</code>, <code>RVPARK</code>, <code>CAFE</code>."))

card("NO PASSWORD", "Open Wi-Fi (café, RV park, lobby)",
  ("p", "Save it. This is <b>one</b> command, copy all of it:"),
  ("cmd", "sudo nmcli con add type wifi ifname wlan0 \\\n  con-name CAFE ssid \"&lt;VENUE_WIFI_NAME&gt;\""),
  ("p", "Connect and check:"),
  ("cmd", "sudo nmcli con up CAFE\nsudo travel-vpn status"),
  ("ok", "Handshake a few seconds ago: you're done, protected."),
  ("warn", "\"No handshake\" or no internet? Open networks usually have a login page. Go to card 6."))

card("WITH A PASSWORD", "Password Wi-Fi (hotel, RV park, café)",
  ("p", "The first line asks for the password without showing it:"),
  ("cmd", "read -rsp \"Wi-Fi password: \" PSK; echo\nsudo nmcli con add type wifi ifname wlan0 \\\n  con-name HOTEL ssid \"&lt;VENUE_WIFI_NAME&gt;\" \\\n  wifi-sec.key-mgmt wpa-psk wifi-sec.psk \"$PSK\"\nunset PSK"),
  ("p", "Network says <b>WPA3</b> only? Use <code>sae</code> instead of <code>wpa-psk</code>."),
  ("cmd", "sudo nmcli con up HOTEL\nsudo travel-vpn status"),
  ("warn", "Joined but no handshake? There's also a login page: card 6."),
  ("p", "Password changed? Update the saved profile:"),
  ("cmd", "read -rsp \"New password: \" PSK; echo\nsudo nmcli con modify HOTEL wifi-sec.psk \"$PSK\"\nunset PSK"))

card("LOGIN PAGE", "Room number, site code, \"Accept\"",
  ("p", "Hotels, RV parks and airports often show a sign-in page first. The VPN can't connect until you get past it."),
  ("cmd", "sudo travel-vpn off"),
  ("warn", "You are NOT protected now. Be quick, and don't log in to anything else."),
  ("steps", [
    "On your phone (on your private Wi-Fi), open <b>http://neverssl.com</b>",
    "The venue's page appears. Enter room number, last name, site or access code, or tap Accept.",
    "Turn protection back on:",
  ]),
  ("cmd", "sudo travel-vpn on\nsudo travel-vpn status"),
  ("p", "Page comes back tomorrow? Many expire every 24 hours. Repeat this card."))

card("STARLINK & HOME", "Nothing to do, usually",
  ("p", "The Pi picks Starlink first (priority 10), then home Wi-Fi. Starlink has no login page."),
  ("steps", ["Turn the dish on and wait 2 to 3 minutes for it to find satellites.", "Then check:"]),
  ("cmd", "sudo travel-vpn status"),
  ("p", "Still on the old network? Switch by hand:"),
  ("cmd", "sudo nmcli con up STARLINK"),
  ("p", "Check what you're connected to:"),
  ("cmd", "iw dev wlan0 link | grep SSID"),
  ("warn", "Never join your devices to the Starlink Wi-Fi directly. Only the Pi does that."))

card("LEAVING", "Clean up when you check out",
  ("p", "Delete the venue's profile so the Pi never rejoins it by surprise:"),
  ("cmd", "sudo nmcli con delete HOTEL"),
  ("p", "See everything the Pi has saved:"),
  ("cmd", "nmcli -f NAME,TYPE,AUTOCONNECT con show"),
  ("ok", "Keep: STARLINK, your home profile, wg0, lo."),
  ("warn", "Your own private Wi-Fi name must NEVER appear in this list. If it does, delete it (card 9)."),
  ("p", "Then power down before packing: <code>sudo shutdown -h now</code>"))

card("QUICK FIXES 1", "Connected but no internet",
  ("table", [
    ("No handshake", "Login page: card 6. Still stuck: venue may block VPNs; try another network or ask the front desk"),
    ("Full bars, nothing loads", "Pi joined its own Wi-Fi. Check <code>iw dev wlan0 link</code>. If it shows your private name: <code>sudo nmcli con delete \"&lt;PRIVATE_WIFI_NAME&gt;\"</code> then <code>sudo nmcli con up STARLINK</code> (or your venue profile)"),
    ("Some sites half-load", "Add <code>MTU = 1380</code> under [Interface] in /etc/wireguard/wg0.conf, then <code>sudo travel-vpn on</code>"),
  ]),
  ("p", "Full health check, read any FAIL line:"),
  ("cmd", "sudo travel-vpn check"))

card("QUICK FIXES 2", "Errors you might see",
  ("table", [
    ("not authorized", "Add <code>sudo</code> in front"),
    ("unknown connection", "You typed the Wi-Fi name. Use the profile name (HOTEL, CAFE)"),
    ("key-mgmt: property is missing", "Use the full card 5 command"),
    ("N other connections with the name", "Duplicates: <code>nmcli con show</code>, then <code>sudo nmcli con delete uuid &lt;UUID&gt;</code>"),
    ("Scanning not allowed", "Wait 30 to 60 seconds, rescan"),
    ("SSH hangs at Connecting", "Your laptop is on the venue Wi-Fi. Rejoin your private Wi-Fi"),
    ("No answer at all", "Restart: unplug, wait 10 s, plug in, wait 2 min"),
  ]))

card("VENUE TIPS", "Hotels, RV parks, cafés",
  ("table", [
    ("Hotel", "Login page with room number and last name, often every 24 h. Pick the access point for your floor (strongest signal). Wired port in the room? The Pi can't use it in this build: stick with Wi-Fi"),
    ("RV park / campground", "Signal is often weak: place the Pi near a window facing the park's antenna. Many sell daily or weekly codes on a login page (card 6). Starlink beats a weak park signal"),
    ("Café", "Password is often on the receipt or a sign. Sessions may time out after 1 to 2 hours: repeat card 6"),
    ("Airport", "Free Wi-Fi with a login page and a time limit. Card 4, then card 6"),
  ]))

card("GOOD HABITS", "Stay safe on the road",
  ("steps", [
    "Check <code>sudo travel-vpn status</code> each time you arrive somewhere new.",
    "Portal mode (<code>off</code>) only for the login page, then straight back <code>on</code>.",
    "Test your private Wi-Fi from your phone, never from the Pi.",
    "Don't run a VPN app on your devices too. The router already protects them.",
    "Banking app blocked? Turn Wi-Fi off on the phone, use mobile data for that app, turn Wi-Fi back on.",
    "Delete each venue profile when you leave (card 8).",
    "Shut down with <code>sudo shutdown -h now</code>, never just pull the plug.",
  ]),
  ("p", "Your private Wi-Fi is WPA3-only. Guests with older phones may not be able to join."))

def block(b):
    k, v = b
    if k == "p": return f'<p>{v}</p>'
    if k == "cmd": return f'<pre>{v}</pre>'
    if k == "warn": return f'<div class="warn">{v}</div>'
    if k == "ok": return f'<div class="ok">{v}</div>'
    if k == "steps": return '<ol>' + ''.join(f'<li>{x}</li>' for x in v) + '</ol>'
    if k == "table": return '<table>' + ''.join(f'<tr><th>{a}</th><td>{b}</td></tr>' for a, b in v) + '</table>'

cards = []
for i, (kick, title, blocks) in enumerate(C, 1):
    cards.append(f'''<div class="card"><div class="head"><span class="num">{i}</span><span class="kick">{kick}</span></div>
<h2>{title}</h2>{''.join(block(b) for b in blocks)}
<div class="foot">Private Travel Router · Pocket Cards · Bros Who Know Stuff</div></div>''')

pages = []
for j in range(0, len(cards), 4):
    pages.append('<div class="sheet">' + ''.join(cards[j:j+4]) + '</div>')

css = open('style.css').read()
open('cards.html', 'w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(pages)}</body></html>')
print(len(cards), "cards")
