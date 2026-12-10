# Live DemoQA browser observations

These JPEGs are genuine hosted-browser screenshots of
https://demoqa.com/automation-practice-form captured on 9 December 2026.
They are browser interactions, not executions of the lab Python scripts.
The main output report distinguishes these observations from its local
Selenium demonstrations.

| Files | Observed state |
| --- | --- |
| `empty_form.jpg` / `empty_form.json` | Required fields after submitting an empty form; native validity and visible validation styles were recorded. |
| `filled_form.jpg` / `filled_form.json` | Sample text entered and a radio option selected. |
| `selection_initial.jpg` / `selection_initial.json` | Initial checkbox and radio selection state. |
| `selection_final.jpg` / `selection_final.json` | State after changing the radio choice and toggling the checkbox. |
| `phone_letters.jpg` / `phone_letters.json` | Alphabetical phone input: invalid pattern state and no success modal. |

The JSON files contain read-only DOM observations. Some field values were
redacted by the hosted browser; those values were left redacted. The original
JPEG bytes are retained. No screenshot was fabricated or altered to imply a
passing result.
