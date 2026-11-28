from playwright.sync_api import sync_playwright
import json,hashlib,time
from pathlib import Path
root=Path(__file__).parent
html='''<canvas width="480" height="480"></canvas><script>
const c=document.querySelector('canvas'),g=c.getContext('webgl2',{preserveDrawingBuffer:true});
if(!g)throw Error('no WebGL2');
function shader(type,src){const s=g.createShader(type);g.shaderSource(s,src);g.compileShader(s);if(!g.getShaderParameter(s,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(s));return s;}
const p=g.createProgram();g.attachShader(p,shader(g.VERTEX_SHADER,`#version 300 es
void main(){vec2 v=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(v*2.-1.,0.,1.);}`));
g.attachShader(p,shader(g.FRAGMENT_SHADER,`#version 300 es
precision highp float;out vec4 frag;uniform float angle;uniform int steps;
float hash(vec3 p){p=fract(p*.1031);p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);}
float noise(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(hash(i),hash(i+vec3(1,0,0)),f.x),mix(hash(i+vec3(0,1,0)),hash(i+vec3(1,1,0)),f.x),f.y),mix(mix(hash(i+vec3(0,0,1)),hash(i+vec3(1,0,1)),f.x),mix(hash(i+vec3(0,1,1)),hash(i+vec3(1,1,1)),f.x),f.y),f.z);}
vec3 rot(vec3 p){float a=cos(angle),b=sin(angle);return vec3(a*p.x+b*p.z,p.y,-b*p.x+a*p.z);}
void main(){vec2 uv=(gl_FragCoord.xy/480.-.5)*2.8;vec3 bg=vec3(.18,.20,.22);vec3 o=rot(vec3(uv,3.)),d=rot(vec3(0,0,-1));vec3 sc=vec3(.83,1.,.73);vec3 q=o/sc,v=d/sc;float A=dot(v,v),B=dot(q,v),C=dot(q,q);float h=B*B-A*(C-1.21);if(h<0.){frag=vec4(bg,1);return;}float lo=(-B-sqrt(h))/A,hi=(-B+sqrt(h))/A;float dt=(hi-lo)/float(steps);vec4 acc=vec4(0);for(int j=0;j<64;j++){if(j>=steps)break;vec3 x=o+d*(lo+(float(j)+.5)*dt),y=x/sc;float r=length(y);vec3 n=normalize(y);float diffuse=.40+.60*max(0.,dot(n,normalize(vec3(-.5,.8,.7))));float clump=noise(n*36.+vec3(0.,r*9.,0.));float micro=noise(n*115.);float edge=1.+.095*(clump*.72+micro*.28);float rho=(1.-smoothstep(edge-.055,edge,r))*smoothstep(.88,1.,r)*65.;vec3 color=vec3(.93,.85,.72)*diffuse*(.78+.22*clump);if(r<1.){rho=180.;color=vec3(.89,.78,.63)*diffuse*(.85+.15*clump);}float a=1.-exp(-rho*dt);acc.rgb+=(1.-acc.a)*a*color;acc.a+=(1.-acc.a)*a;if(acc.a>.995)break;}frag=vec4(acc.rgb+(1.-acc.a)*bg,1);}`));g.linkProgram(p);if(!g.getProgramParameter(p,g.LINK_STATUS))throw Error(g.getProgramInfoLog(p));g.useProgram(p);g.viewport(0,0,480,480);const A=g.getUniformLocation(p,'angle'),S=g.getUniformLocation(p,'steps');
window.draw=(a,s)=>{g.uniform1f(A,a);g.uniform1i(S,s);g.drawArrays(g.TRIANGLES,0,3);let px=new Uint8Array(4);g.readPixels(240,240,1,1,g.RGBA,g.UNSIGNED_BYTE,px);return {pixel:[...px],error:g.getError()};};
window.renderer=()=>{let e=g.getExtension('WEBGL_debug_renderer_info');return e?g.getParameter(e.UNMASKED_RENDERER_WEBGL):g.getParameter(g.RENDERER);};
</script>'''
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=False,args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
 page=b.new_page(viewport={'width':500,'height':500});page.set_content(html);page.wait_for_function('typeof window.draw === "function"');print(page.evaluate('renderer()'))
 for s in (16,32,64):
  for i,a in enumerate((0,1.57,3.14)):
   t=time.perf_counter();out=page.evaluate('([a,s])=>draw(a,s)',[a,s]);ms=round((time.perf_counter()-t)*1000,1);f=root/f'{s}-{i}.png';page.locator('canvas').screenshot(path=str(f));print(json.dumps(dict(steps=s,angle=a,ms=ms,sha=hashlib.sha256(f.read_bytes()).hexdigest(),**out)))
 b.close()
