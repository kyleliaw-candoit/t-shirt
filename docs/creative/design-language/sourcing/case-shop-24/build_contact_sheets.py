"""Place unchanged retained images on labeled SVG contact sheets."""
import pathlib,json,base64,html,subprocess,math,tempfile
from PIL import Image
ROOT=pathlib.Path(__file__).resolve().parent
def main():
 roster=json.loads((ROOT/'source-roster.json').read_text())
 for page in range(2):
  items=roster[page*12:(page+1)*12];cell=400;cols=3;w=cols*cell;h=math.ceil(len(items)/cols)*(cell+44)+40;name=f'retained-{page+1}'
  s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="100%" height="100%" fill="#f3f1eb"/><text x="12" y="26" font-family="sans-serif" font-size="20">{name}</text>']
  for i,p in enumerate(items):
   f=ROOT/p['image'];fmt=Image.open(f).format.lower().replace('jpg','jpeg');b=base64.b64encode(f.read_bytes()).decode();x=(i%cols)*cell;y=40+(i//cols)*(cell+44)
   s.append(f'<image x="{x+8}" y="{y}" width="{cell-16}" height="{cell-16}" preserveAspectRatio="xMidYMid meet" href="data:image/{fmt};base64,{b}"/>')
   s.append(f'<text x="{x+10}" y="{y+cell+2}" font-family="sans-serif" font-size="15">{html.escape(p["id"])}</text><text x="{x+10}" y="{y+cell+22}" font-family="sans-serif" font-size="13">{html.escape(p["title"][:49])}</text>')
  s.append('</svg>')
  with tempfile.TemporaryDirectory() as tmp:
   svg=pathlib.Path(tmp)/(name+'.svg');svg.write_text(''.join(s))
   subprocess.run(['inkscape',str(svg),'--export-filename='+str(ROOT/(name+'.png'))],check=True,capture_output=True)
  print(name+'.png')
if __name__=='__main__':main()
