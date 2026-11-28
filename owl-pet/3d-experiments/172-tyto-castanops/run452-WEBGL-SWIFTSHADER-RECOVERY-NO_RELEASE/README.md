# Run452 — WebGL2 runtime recovery — NO_RELEASE

2026-11-29 (China date). Re-read main AGENTS, STATUS (207/251; 1572 numbered versions), README opening production records, #172 v3 species research and review, and Run451 (parent commit 7ca8a7ae848bf7983f566339e60ef2e4bea179f2). Confirmed main design/concepts/172-tyto-castanops-v3.png blob 5126b4bbc2d637aad4848b6c8a3825e7ef9bd05b. Fetched and displayed the existing transparent reference crop at commit 5620aa3096006046940d3fcff63a29022be17017 (blob d8a969a3fe0d9a7955196e4cd8f4327cd20f8534). Cream thick down, developed heart-shaped mask with tawny rim, dark eyes, pale bill, concealed tail and wings, supported feet. Age unknown, no inferred exact developmental stage or unseen side/rear ground truth.

## Actual environment experiment

Run451 Chromium --dump-dom timed out with EGL_NOT_INITIALIZED. This run inspected available installed tooling: Chromium, Node, Xvfb, Playwright, VTK, trimesh, torch; no Blender/bpy, moderngl, PyOpenGL or pyrender. Chromium ships libvk_swiftshader.so and vk_swiftshader_icd.json. Tested three new launch modes using a Playwright mobile-emulated context and actual WebGL2 shader compilation, drawing and framebuffer readback, not just context availability. No external assets or paid services used.

Actual stdout:
```
xvfb-swiftshader {"webgl2": true, "renderer": "ANGLE (Google, Vulkan 1.3.0 (SwiftShader Device (Subzero) (0x0000C0DE)), SwiftShader driver)", "texture": 8192, "linked": true, "pixel": [255, 128, 0, 255], "error": 0, "dpr": 2, "width": 398, "height": 862}
xvfb-desktop {"webgl2": false}
headless-swiftshader-webgl {"webgl2": true, "renderer": "ANGLE (Google, Vulkan 1.3.0 (SwiftShader Device (Subzero) (0x0000C0DE)), SwiftShader driver)", "texture": 8192, "linked": true, "pixel": [255, 128, 0, 255], "error": 0, "dpr": 2, "width": 398, "height": 862}
```

A valid shader output was read from the canvas in two modes. ANGLE desktop GL failed. This establishes a functioning local software WebGL2 QA path, not an actual mobile GPU or performance qualification, and not proof that any owl model passes. Requested viewport was 390x844, actual inner dimensions reported 398x862; adjust HTML layout in future tests. Prefer headless swiftshader-webgl with Playwright, avoid repeating the timed-out dump-dom probe.

## Reproduction
```python
import json
from playwright.sync_api import sync_playwright
html='''<canvas id="c" width="390" height="844"></canvas><script>window.test=()=>{const g=document.getElementById('c').getContext('webgl2',{preserveDrawingBuffer:true});if(!g)return {webgl2:false};let ex=g.getExtension('WEBGL_debug_renderer_info');const v=g.createShader(g.VERTEX_SHADER);g.shaderSource(v,'#version 300 es\\nvoid main(){gl_Position=vec4(0.,0.,0.,1.);gl_PointSize=20.;}');g.compileShader(v);const f=g.createShader(g.FRAGMENT_SHADER);g.shaderSource(f,'#version 300 es\\nprecision mediump float;out vec4 c;void main(){c=vec4(1.,.5,0.,1.);}');g.compileShader(f);const p=g.createProgram();g.attachShader(p,v);g.attachShader(p,f);g.linkProgram(p);g.useProgram(p);g.clearColor(0,0,0,1);g.clear(g.COLOR_BUFFER_BIT);g.drawArrays(g.POINTS,0,1);let pixel=new Uint8Array(4);g.readPixels(195,422,1,1,g.RGBA,g.UNSIGNED_BYTE,pixel);return {webgl2:true,renderer:ex?g.getParameter(ex.UNMASKED_RENDERER_WEBGL):g.getParameter(g.RENDERER),texture:g.getParameter(g.MAX_TEXTURE_SIZE),linked:g.getProgramParameter(p,g.LINK_STATUS),pixel:Array.from(pixel),error:g.getError(),dpr:devicePixelRatio,width:innerWidth,height:innerHeight};}</script>'''
with sync_playwright() as p:
 for label,headless,flags in [('xvfb-swiftshader',False,['--use-gl=angle','--use-angle=swiftshader']),('xvfb-desktop',False,['--use-gl=angle','--use-angle=gl']),('headless-swiftshader-webgl',True,['--use-gl=angle','--use-angle=swiftshader-webgl'])]:
  b=None
  try:
   b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=headless,args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader']+flags,timeout=7000)
   pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
   pg.set_content('<meta name="viewport" content="width=device-width,initial-scale=1">'+html,timeout=5000)
   print(label,json.dumps(pg.evaluate('window.test()')),flush=True)
  except Exception as e: print(label,str(e)[:1600],flush=True)
  finally:
   if b:b.close()
```

Run with Xvfb :89 -screen 0 1280x1024x24 -nolisten tcp, DISPLAY=:89 and timeout 32s python probe.py. Headless mode can be tested separately without Xvfb. Script above omits unused imports from original, no functional change.

## Decision

ART_REJECTED / NO_RELEASE remains. No newly acquired or generated character mesh; no new sample. Actual asset availability, credible feather geometry/appearance, side/rear consistency and physical mobile performance are unresolved. No further edits to rejected base mesh. The recovered runtime is a useful enabling step, not a character result. Next candidate should use this QA path after source/license and visual gate. No paid calls, no main, production, concept or deployment changes. Archive independently; do not notify as completed character.
