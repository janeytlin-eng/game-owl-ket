# Run475 postmortem

## What actually happened

The call to `/lambda` returned:

```json
{"env_map": "/tmp/gradio/<input-hash>/rightmost_baby_owl_512_rgba.png", "__type__": "update"}
```

The API schema identifies the input parameter as **HDR Env Map**, and the live Gradio dependency graph confirms that this endpoint is attached to the HDR Env Map file selector (component 20, event `change`). It is not a model-generation endpoint. The earlier script's inference from the output type `Litmodel3d` was incorrect because it ignored the input component label and event target.

## Actual SF3D event graph

- Component 7: Input Image.
- Component 9: Foreground Ratio.
- Component 13: Run button.
- Components 1 and 2: hidden state.
- Component 8: Preview Background Removal.
- Component 16: 3D Model.
- Dependency 4: image change → `/requires_bg_remove`, inputs [7, 9], outputs [13, 1, 2, 8, 16, 17].
- Dependency 5: Run click → `/run_button`, inputs [13, 7, 2, 9, 10, 11, 12], outputs [13, 1, 2, 8, 16, 17].
- Dependency 2: HDR Env Map file change → `/lambda`, input [20], output [16].

The public API schema omits hidden State parameters. A correct automated call must preserve the same Gradio session and let the image-change callback populate state before invoking Run. Run474 attempted the UI path but captured a persistent Error and no GLB. Run475 did not invoke the actual generation endpoint.

## Decision

Do not retry `/lambda`. If SF3D is revisited, instrument the actual browser queue/event lifecycle around `/requires_bg_remove` and `/run_button` and capture the server-side error; otherwise use another free model. No asset was generated, no paid resource was used, and no release is authorized.
