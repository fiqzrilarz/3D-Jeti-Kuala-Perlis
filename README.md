# Jeti Kuala Perlis

[**Buka paparan 3D interaktif**](https://fiqzrilarz.my/3D-Jeti-Kuala-Perlis/web/) · [Muat turun pakej aset](https://fiqzrilarz.my/3D-Jeti-Kuala-Perlis/web/Kuala-Perlis.zip)

Model 3D Terminal Feri Kuala Perlis untuk game dan paparan interaktif berasaskan Three.js. Seret untuk putar, skrol untuk zum dan klik dua kali untuk fokus. Pilih **Lapisan** untuk menyorokkan bumbung atau melihat terminal tanpa kenderaan, landskap dan feri.

![Paparan keseluruhan terminal dan dermaga](endstart.jpg)

## Buka model

Muat turun [Jeti-Offline.html](Jeti-Offline.html) melalui **Download raw file**, kemudian buka fail itu dalam pelayar yang menyokong WebGL 2. Semua bahan paparan disertakan.

Untuk menjalankan laman daripada salinan repo, gunakan `python -m http.server 3000 --directory web` dan buka [localhost:3000](http://localhost:3000/). Kod web sudah dibina.

## Aset

| Fail | Kegunaan |
| --- | --- |
| [Pakej ZIP](web/Kuala-Perlis.zip) | Aset, sumber dan panduan import |
| [Model lengkap](web/Kuala-Perlis.glb) | 89,094 segi tiga termasuk feri, landskap dan kenderaan |
| [Terminal](web/Terminal.glb) | 72,344 segi tiga untuk persekitaran statik |
| [Feri](web/Feri.glb) | Model berasingan dengan titik asal pada paras air |
| [Collision](web/Collision.glb) | Mesh perlanggaran asas, semak semula sebelum digunakan dalam game |
| [Blender](web/Kuala-Perlis.blend) | Model boleh sunting dengan tekstur terbina dalam |

Model menggunakan meter. Fasad merujuk foto tahun 2019 dan jejak bangunan dianggarkan daripada imej udara. Ketinggian, susun atur dalaman, peralatan dermaga dan feri ialah tafsiran untuk game. Baca [panduan import dan sumber rujukan](web/Panduan.txt) untuk butiran.

## Pembangunan

Kod paparan berada dalam `viewer.js`. Untuk membina semula dan menyemak GLB, jalankan arahan berikut dari akar projek.

```sh
npm ci
npx esbuild viewer.js --bundle --minify --outfile=web/app.js
node validate.cjs
```

Untuk menjana semula geometri, gunakan Linux, Python 3.12, fon DejaVu dan Blender 4.3.2. Arahan ini menggantikan fail model dan pakej yang dijana.

```sh
python -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 python build.py
blender -b --factory-startup --python pack_blender.py
python deliver.py
```

[Notis pihak ketiga](THIRD-PARTY-NOTICES.txt) meliputi Three.js, Lucide dan Manrope.
