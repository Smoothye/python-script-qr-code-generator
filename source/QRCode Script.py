import segno

qr_link = input("Link: ").strip()
qr_name = input("Nume QR (nume.extensie | eg: .svg .png .pdf): ").strip()

#optional
save_path = input("Locatie QR (default=\"QR Code Script\\outputs\\\"): ").strip() or "outputs\\"
qr_light = input("Culoare foreground QR (format hexa #RRGGBB | default=white): ").strip() or "#FFFFFF"
qr_dark = input("Culoare background QR (format hexa #RRGGBB) | default=black): ").strip() or "#000000"
qr_scale = int(input("Marime QR (default=5): ").strip() or "5")
qr_border = int(input("Marime border QR (numarul de pixeli | default=4): ").strip() or "4")

qr_code = segno.make_qr(content=qr_link)
qr_code.save(out="outputs\\"+qr_name, scale=qr_scale, border=qr_border, light=qr_light, dark=qr_dark)
