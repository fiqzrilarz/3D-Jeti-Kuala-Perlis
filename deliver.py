from pathlib import Path
from base64 import b64encode
from zipfile import ZipFile,ZIP_DEFLATED
import re,json
web=Path('web')
def enc(name):return b64encode((web/name).read_bytes()).decode()
libs=['node_modules/three/LICENSE','node_modules/lucide/LICENSE','node_modules/@fontsource-variable/manrope/LICENSE']
lic='\n\n'.join(Path(p).read_text() for p in libs)
p=web/'Panduan.txt'
p.write_text('\ufeff'+p.read_text().lstrip('\ufeff'))
html=(web/'index.html').read_text()
css=(web/'style.css').read_text().replace('url(manrope.woff2)','url(data:font/woff2;base64,'+enc('manrope.woff2')+')')
html=html.replace('<link rel="stylesheet" href="style.css">','<style>'+css+'</style>')
html=re.sub('<a href="Kuala-Perlis.zip".*?</a>','',html)
js=(web/'app.js').read_text().replace('.load("Kuala-Perlis.glb",','.load(offlineMain,')
src="""<script>
const embedded=JSON.parse(document.getElementById('assets').textContent)
let offlineMain
for(let link of document.querySelectorAll('a')){
 let file=link.getAttribute('href')
 let bytes=Uint8Array.from(atob(embedded[file]),c=>c.charCodeAt(0))
 let url=URL.createObjectURL(new Blob([bytes], {type:file.endsWith('glb')?'model/gltf-binary':'text/plain;charset=UTF-8'}))
 link.href=url
 if(link.hasAttribute('download')) link.download=file
 if(file==='Kuala-Perlis.glb') offlineMain=url
}
</script>"""
data={n:enc(n) for n in ['Kuala-Perlis.glb','Terminal.glb','Feri.glb','Collision.glb','Panduan.txt']}
html=html.replace('<script src="app.js" defer></script>','<script type="application/json" id="assets">'+json.dumps(data)+'</script>'+src+'<script>'+js.replace('</script>','<\\/script>')+'</script><!--'+lic+'-->')
Path('Jeti-Offline.html').write_text(html)
with ZipFile('web/Kuala-Perlis.zip','w',ZIP_DEFLATED,compresslevel=7) as z:
 for n in [*data,'Kuala-Perlis.blend']:z.write(web/n,n)
 for n in ['geometry.py','bake.py','build.py','pack_blender.py','validate.cjs','viewer.js','package.json','package-lock.json']:z.write(n,'sumber/'+n)
 for n in ['style.css','index.html','manrope.woff2']:z.write(web/n,'sumber/'+n)
 z.writestr('sumber/Lesen.txt',lic)
 z.write('endstart.jpg','Paparan.jpg')
with ZipFile('web/Kuala-Perlis.zip') as z:assert z.testzip()==None
