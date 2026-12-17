![AZWORX SCIENCE — robotics repository header](https://raw.githubusercontent.com/AZWORXSCIENCE/.github/8484d5889581d0a60b0e62708364656e65051f30/branding/repositories/robotics/header.svg)

# robotics
Robotika

**Draft-active · Applied & Advanced Sciences** — Virtual robotics, kinematics and control concepts. Core [1.2.0](https://github.com/AZWORXSCIENCE/core/tree/538f9dc36969837593076d0c4921b22f181a10e8) pinned. Founder provided Gemini research; ChatGPT performed engineering integration. All content is an educational draft, L0 / NOASSERTION. No scientific certification, release, blanket license grant or hazardous real-world procedures. Human scientific and rights reviews remain pending.

## Mission 08 — six concept packages

- [coordinate systems](concepts/coordinate-systems/theory.md) · `robotics.fundamentals.coordinate-systems` · [Bahasa Indonesia](concepts/coordinate-systems/learn.id.md)
- [kinematics](concepts/kinematics/theory.md) · `robotics.fundamentals.kinematics` · [Bahasa Indonesia](concepts/kinematics/learn.id.md)
- [virtual sensors](concepts/virtual-sensors/theory.md) · `robotics.fundamentals.virtual-sensors` · [Bahasa Indonesia](concepts/virtual-sensors/learn.id.md)
- [actuators](concepts/actuators/theory.md) · `robotics.fundamentals.actuators` · [Bahasa Indonesia](concepts/actuators/learn.id.md)
- [feedback control](concepts/feedback-control/theory.md) · `robotics.fundamentals.feedback-control` · [Bahasa Indonesia](concepts/feedback-control/learn.id.md)
- [virtual robot simulation](concepts/virtual-robot-simulation/theory.md) · `robotics.fundamentals.virtual-robot-simulation` · [Bahasa Indonesia](concepts/virtual-robot-simulation/learn.id.md)

## Reproduce engineering checks

With Core checked out at the pinned revision:

```sh
python path/to/core/validator.py concepts/*/concept.json
python -I -B tests/run_cases.py .
```

[Mission plan](MISSION_08_PLAN.md) · [Research summary](RESEARCH_SUMMARY.md) · [Integration evidence](evidence/mission-08-integration.json) · [Source registry](SOURCE_REGISTRY.json) · [Contributing](CONTRIBUTING.md) · [Agent instructions](AGENTS.md).

[Organization registry](https://github.com/AZWORXSCIENCE/science/blob/main/registry/repositories.json) · [Governance V2.1](https://github.com/AZWORXSCIENCE/science/blob/main/decisions/0002-governance-v2.1.md) · [Multi-license policy](https://github.com/AZWORXSCIENCE/science/blob/main/LICENSING.md). Existing Atlas branding preserved.
