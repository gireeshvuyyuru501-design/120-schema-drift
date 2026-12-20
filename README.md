# 120 · Schema Drift

Measures changes in category frequencies using total variation distance. A feed can shift even when its column names stay the same.

**Author** [Girish Vuyyuru](https://github.com/gireeshvuyyuru501-design) · [GitHub repository](https://github.com/gireeshvuyyuru501-design/120-schema-drift) · [MIT license](LICENSE)

## Tools and verification

- Python 3.10+ and its standard HTTP server for local analysis
- HTML, CSS and JavaScript for the browser interface
- Python unittest and Playwright for automated checks
- Optional Ollama summaries with `qwen2.5:3b`. Verification used a mock. The ranking runs independently of Ollama.

## Screenshots

| [Sample input](example.json) | [Second scenario](scenario.json) |
| --- | --- |
| [![120 · Schema Drift sample results](demo.png)](demo.png) | [![120 · Schema Drift results after changing inputs](scenario.png)](scenario.png) |

## Business problem
Data teams need to detect categorical distribution changes that could indicate incoming feed drift.

## Solution
The app measures distance from a reference distribution and ranks feeds requiring review.

## Architecture
Browser interface → local Python HTTP handler → Schema Drift engine → ranked JSON response.

## Run
Use Python 3.10+ with no package installation. From this directory run `python -m unittest -v`, then `python app.py`. Open http://127.0.0.1:8127 and stop with Ctrl+C before switching projects.

## Walkthrough
Edit the synthetic JSON in the left panel and rerun. The default leading row is **Channel** at 50 on a 0–100 scale (Distribution shift). Change one input and inspect the underlying evidence. Export the results for review.

## Implementation
Total variation distance between reference and incoming categorical distributions. See [engine.py](engine.py) and [sample input](example.json). Browser → local Python HTTP handler → analysis → ranked JSON. POST /run accepts the example schema. Optional POST /brief sends the computed rows to local Ollama qwen2.5:3b with a 2048-token context and 180-second timeout. Generated text never changes the ranking.

## Boundaries
Only categorical frequency changes are measured. Sample size affects reliability. Use synthetic inputs only. No authentication, persistence, or automatic business actions. Review generated text against the numbers. Before rollout, evaluate on held-out examples with domain owners and add access controls.

## Second run
Paste [scenario.json](scenario.json) into the input panel and select Run analysis.
