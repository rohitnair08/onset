import base64, io, re
from PIL import Image, ImageOps, ImageEnhance
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
def img(name, w=900, crop=None, contrast=1.15, bright=1.0):
    im = Image.open(name+'.jpg').convert('L')
    if crop: 
        W,H=im.size; l,t,r,b=crop; im=im.crop((int(l*W),int(t*H),int(r*W),int(b*H)))
    im = ImageOps.autocontrast(im, cutoff=0.5)
    im = ImageEnhance.Contrast(im).enhance(contrast)
    im = ImageEnhance.Brightness(im).enhance(bright)
    if im.width>w: im=im.resize((w,int(im.height*w/im.width)), Image.LANCZOS)
    buf=io.BytesIO(); im.save(buf,'JPEG',quality=74,optimize=True,progressive=True)
    return 'data:image/jpeg;base64,'+base64.b64encode(buf.getvalue()).decode()
t=open('template.html').read()
subs={
 'F_IS':b64('fonts/is.woff2'),'F_ISI':b64('fonts/isi.woff2'),'F_PM4':b64('fonts/pm4.woff2'),
 'F_PM5':b64('fonts/pm5.woff2'),'F_IT':b64('fonts/it.woff2'),
 'I_PROJ':img('projector'),'I_STREET':img('street',bright=1.05),'I_DESERT':img('desert'),
 'I_DUSK':img('dusk'),'I_CAMERA':img('camera'),
}
for k,v in subs.items(): t=t.replace('{{'+k+'}}',v)
assert '{{' not in t, re.findall(r'\{\{\w+\}\}',t)
open('../index.html','w').write(t); print(len(t)//1024,'KB')
