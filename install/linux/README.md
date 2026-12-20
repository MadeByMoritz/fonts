# Installation unter Linux

Getestet in dieser Umgebung: Die Schriften werden von fontconfig erkannt (`fc-scan`), siehe `docs/PRUEFUNG.md`. Mit der Datei `60-moritz-fonts.conf` liefert `fc-match` für `sans-serif`, `system-ui` und „Moritz Beat“ ohne Gewichtsangabe Moritz Beat Light, für fett Moritz Beat Bold und für `monospace` Moritz Code. Die Wirkung als Schrift der Oberfläche in GNOME/KDE ist ungeprüft.

## Schriften installieren

Für das eigene Konto:

```sh
mkdir -p ~/.local/share/fonts/moritz
cp fonts/ttf/*.ttf ~/.local/share/fonts/moritz/
fc-cache -f
fc-list | grep -i moritz
```

Für alle Benutzer:

```sh
sudo mkdir -p /usr/local/share/fonts/moritz
sudo cp fonts/ttf/*.ttf /usr/local/share/fonts/moritz/
sudo fc-cache -f
```

Statt der statischen Dateien können die variablen aus `fonts/variable` kopiert werden. Bitte nicht beide zugleich installieren.

## Als Standardschrift setzen

Die Datei `60-moritz-fonts.conf` macht Moritz Beat zur bevorzugten serifenlosen Schrift und zur Schrift für `system-ui`, Moritz Code zur bevorzugten dicktengleichen Schrift (`monospace`) und Moritz Rhythm zur bevorzugten Serifenschrift (`serif`; ohne Gewichtsangabe ebenfalls Light). Die Regeln für Moritz Rhythm sind mit `fc-match` noch ungeprüft:

```sh
mkdir -p ~/.config/fontconfig/conf.d
cp install/linux/60-moritz-fonts.conf ~/.config/fontconfig/conf.d/
fc-cache -f
fc-match sans-serif
```

`fc-match sans-serif` muss danach `Moritz Beat` nennen. In GNOME lässt sich die Schrift der Oberfläche zusätzlich setzen:

```sh
gsettings set org.gnome.desktop.interface font-name "Moritz Beat 11"
gsettings set org.gnome.desktop.interface document-font-name "Moritz Beat 11"
```

In KDE: Systemeinstellungen → Schriftarten.

## Entfernen

```sh
rm -r ~/.local/share/fonts/moritz ~/.config/fontconfig/conf.d/60-moritz-fonts.conf
fc-cache -f
```
