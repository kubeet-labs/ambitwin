# Changelog

## [0.6.1-alpha](https://github.com/kubeet-labs/ambitwin-backend/compare/dashboard-v0.6.0-alpha...dashboard-v0.6.1-alpha) (2026-12-22)


### Features

* **ci:** tag every image with the stack version ([#632](https://github.com/kubeet-labs/ambitwin-backend/issues/632)) ([36ccab1](https://github.com/kubeet-labs/ambitwin-backend/commit/36ccab170ba702bf96ff30df624720c65dd77be0))
* **dashboard:** let editors choose a building's cards ([#542](https://github.com/kubeet-labs/ambitwin-backend/issues/542)) ([e35402e](https://github.com/kubeet-labs/ambitwin-backend/commit/e35402ea42927c15524d4a6d9c81f07100dfae0a))
* device UI dashboard tracking ([#465](https://github.com/kubeet-labs/ambitwin-backend/issues/465)) ([acdf9d3](https://github.com/kubeet-labs/ambitwin-backend/commit/acdf9d39cdcb1fadc99aa99d35c27e5279ca8203))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* live WiFi device positions in the dashboard ([#494](https://github.com/kubeet-labs/ambitwin-backend/issues/494)) ([ef0f775](https://github.com/kubeet-labs/ambitwin-backend/commit/ef0f7754cd7951c5df19d9656ed669d2a9ef6918))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* **ci:** tear down integration stacks when tests fail ([#466](https://github.com/kubeet-labs/ambitwin-backend/issues/466)) ([83f4264](https://github.com/kubeet-labs/ambitwin-backend/commit/83f42645547ba901109d11077e8c17025cb28878))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **dashboard:** check access to building preferences ([#543](https://github.com/kubeet-labs/ambitwin-backend/issues/543)) ([5f1cba1](https://github.com/kubeet-labs/ambitwin-backend/commit/5f1cba1977d56e0536a2c92a1b044b11ff6f5246))
* **deps:** bump serde_json for RUSTSEC-2026-0649 ([#573](https://github.com/kubeet-labs/ambitwin-backend/issues/573)) ([fe66395](https://github.com/kubeet-labs/ambitwin-backend/commit/fe66395edd76e1fe6db8b7494806755ff43dff85))
* **deps:** bump url past RUSTSEC-2026-0592 ([#529](https://github.com/kubeet-labs/ambitwin-backend/issues/529)) ([6fb02dd](https://github.com/kubeet-labs/ambitwin-backend/commit/6fb02dd349a977671b152e25d49d0c20d271a1b4))
* **deps:** update dashboard ([#534](https://github.com/kubeet-labs/ambitwin-backend/issues/534)) ([82e8219](https://github.com/kubeet-labs/ambitwin-backend/commit/82e82193b4fa09865e690b653dec017679176143))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* metrics catalog ([#422](https://github.com/kubeet-labs/ambitwin-backend/issues/422)) ([a5cab7e](https://github.com/kubeet-labs/ambitwin-backend/commit/a5cab7ec455a5919308b1d98b598be5ef1a2e0b5))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))


### Performance Improvements

* **ci:** faster and smaller CI pipeline ([#586](https://github.com/kubeet-labs/ambitwin-backend/issues/586)) ([675f74c](https://github.com/kubeet-labs/ambitwin-backend/commit/675f74cdabb79210c48ca570f9eec4e869c55432))

## [0.6.0](https://github.com/kubeet-labs/ambitwin-backend/compare/dashboard-v0.5.0...dashboard-v0.6.0) (2026-12-22)


### Features

* **ci:** tag every image with the stack version ([#632](https://github.com/kubeet-labs/ambitwin-backend/issues/632)) ([36ccab1](https://github.com/kubeet-labs/ambitwin-backend/commit/36ccab170ba702bf96ff30df624720c65dd77be0))
* **dashboard:** let editors choose a building's cards ([#542](https://github.com/kubeet-labs/ambitwin-backend/issues/542)) ([e35402e](https://github.com/kubeet-labs/ambitwin-backend/commit/e35402ea42927c15524d4a6d9c81f07100dfae0a))
* device UI dashboard tracking ([#465](https://github.com/kubeet-labs/ambitwin-backend/issues/465)) ([acdf9d3](https://github.com/kubeet-labs/ambitwin-backend/commit/acdf9d39cdcb1fadc99aa99d35c27e5279ca8203))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* live WiFi device positions in the dashboard ([#494](https://github.com/kubeet-labs/ambitwin-backend/issues/494)) ([ef0f775](https://github.com/kubeet-labs/ambitwin-backend/commit/ef0f7754cd7951c5df19d9656ed669d2a9ef6918))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* **ci:** tear down integration stacks when tests fail ([#466](https://github.com/kubeet-labs/ambitwin-backend/issues/466)) ([83f4264](https://github.com/kubeet-labs/ambitwin-backend/commit/83f42645547ba901109d11077e8c17025cb28878))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **dashboard:** check access to building preferences ([#543](https://github.com/kubeet-labs/ambitwin-backend/issues/543)) ([5f1cba1](https://github.com/kubeet-labs/ambitwin-backend/commit/5f1cba1977d56e0536a2c92a1b044b11ff6f5246))
* **deps:** bump serde_json for RUSTSEC-2026-0649 ([#573](https://github.com/kubeet-labs/ambitwin-backend/issues/573)) ([fe66395](https://github.com/kubeet-labs/ambitwin-backend/commit/fe66395edd76e1fe6db8b7494806755ff43dff85))
* **deps:** bump url past RUSTSEC-2026-0592 ([#529](https://github.com/kubeet-labs/ambitwin-backend/issues/529)) ([6fb02dd](https://github.com/kubeet-labs/ambitwin-backend/commit/6fb02dd349a977671b152e25d49d0c20d271a1b4))
* **deps:** update dashboard ([#534](https://github.com/kubeet-labs/ambitwin-backend/issues/534)) ([82e8219](https://github.com/kubeet-labs/ambitwin-backend/commit/82e82193b4fa09865e690b653dec017679176143))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* metrics catalog ([#422](https://github.com/kubeet-labs/ambitwin-backend/issues/422)) ([a5cab7e](https://github.com/kubeet-labs/ambitwin-backend/commit/a5cab7ec455a5919308b1d98b598be5ef1a2e0b5))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))


### Performance Improvements

* **ci:** faster and smaller CI pipeline ([#586](https://github.com/kubeet-labs/ambitwin-backend/issues/586)) ([675f74c](https://github.com/kubeet-labs/ambitwin-backend/commit/675f74cdabb79210c48ca570f9eec4e869c55432))

## [0.5.0](https://github.com/kubeet-labs/ambitwin-backend/compare/dashboard-v0.4.0...dashboard-v0.5.0) (2026-12-22)


### Features

* **ci:** tag every image with the stack version ([#632](https://github.com/kubeet-labs/ambitwin-backend/issues/632)) ([36ccab1](https://github.com/kubeet-labs/ambitwin-backend/commit/36ccab170ba702bf96ff30df624720c65dd77be0))
* **dashboard:** let editors choose a building's cards ([#542](https://github.com/kubeet-labs/ambitwin-backend/issues/542)) ([e35402e](https://github.com/kubeet-labs/ambitwin-backend/commit/e35402ea42927c15524d4a6d9c81f07100dfae0a))
* device UI dashboard tracking ([#465](https://github.com/kubeet-labs/ambitwin-backend/issues/465)) ([acdf9d3](https://github.com/kubeet-labs/ambitwin-backend/commit/acdf9d39cdcb1fadc99aa99d35c27e5279ca8203))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* live WiFi device positions in the dashboard ([#494](https://github.com/kubeet-labs/ambitwin-backend/issues/494)) ([ef0f775](https://github.com/kubeet-labs/ambitwin-backend/commit/ef0f7754cd7951c5df19d9656ed669d2a9ef6918))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* **ci:** tear down integration stacks when tests fail ([#466](https://github.com/kubeet-labs/ambitwin-backend/issues/466)) ([83f4264](https://github.com/kubeet-labs/ambitwin-backend/commit/83f42645547ba901109d11077e8c17025cb28878))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **dashboard:** check access to building preferences ([#543](https://github.com/kubeet-labs/ambitwin-backend/issues/543)) ([5f1cba1](https://github.com/kubeet-labs/ambitwin-backend/commit/5f1cba1977d56e0536a2c92a1b044b11ff6f5246))
* **deps:** bump serde_json for RUSTSEC-2026-0649 ([#573](https://github.com/kubeet-labs/ambitwin-backend/issues/573)) ([fe66395](https://github.com/kubeet-labs/ambitwin-backend/commit/fe66395edd76e1fe6db8b7494806755ff43dff85))
* **deps:** bump url past RUSTSEC-2026-0592 ([#529](https://github.com/kubeet-labs/ambitwin-backend/issues/529)) ([6fb02dd](https://github.com/kubeet-labs/ambitwin-backend/commit/6fb02dd349a977671b152e25d49d0c20d271a1b4))
* **deps:** update dashboard ([#534](https://github.com/kubeet-labs/ambitwin-backend/issues/534)) ([82e8219](https://github.com/kubeet-labs/ambitwin-backend/commit/82e82193b4fa09865e690b653dec017679176143))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* metrics catalog ([#422](https://github.com/kubeet-labs/ambitwin-backend/issues/422)) ([a5cab7e](https://github.com/kubeet-labs/ambitwin-backend/commit/a5cab7ec455a5919308b1d98b598be5ef1a2e0b5))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))


### Performance Improvements

* **ci:** faster and smaller CI pipeline ([#586](https://github.com/kubeet-labs/ambitwin-backend/issues/586)) ([675f74c](https://github.com/kubeet-labs/ambitwin-backend/commit/675f74cdabb79210c48ca570f9eec4e869c55432))

## [0.4.0](https://github.com/kubeet-labs/ambitwin-backend/compare/dashboard-v0.3.0...dashboard-v0.4.0) (2026-12-20)


### Features

* **ci:** tag every image with the stack version ([#632](https://github.com/kubeet-labs/ambitwin-backend/issues/632)) ([36ccab1](https://github.com/kubeet-labs/ambitwin-backend/commit/36ccab170ba702bf96ff30df624720c65dd77be0))
* **dashboard:** let editors choose a building's cards ([#542](https://github.com/kubeet-labs/ambitwin-backend/issues/542)) ([e35402e](https://github.com/kubeet-labs/ambitwin-backend/commit/e35402ea42927c15524d4a6d9c81f07100dfae0a))
* device UI dashboard tracking ([#465](https://github.com/kubeet-labs/ambitwin-backend/issues/465)) ([acdf9d3](https://github.com/kubeet-labs/ambitwin-backend/commit/acdf9d39cdcb1fadc99aa99d35c27e5279ca8203))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* live WiFi device positions in the dashboard ([#494](https://github.com/kubeet-labs/ambitwin-backend/issues/494)) ([ef0f775](https://github.com/kubeet-labs/ambitwin-backend/commit/ef0f7754cd7951c5df19d9656ed669d2a9ef6918))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* **ci:** tear down integration stacks when tests fail ([#466](https://github.com/kubeet-labs/ambitwin-backend/issues/466)) ([83f4264](https://github.com/kubeet-labs/ambitwin-backend/commit/83f42645547ba901109d11077e8c17025cb28878))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **dashboard:** check access to building preferences ([#543](https://github.com/kubeet-labs/ambitwin-backend/issues/543)) ([5f1cba1](https://github.com/kubeet-labs/ambitwin-backend/commit/5f1cba1977d56e0536a2c92a1b044b11ff6f5246))
* **deps:** bump serde_json for RUSTSEC-2026-0649 ([#573](https://github.com/kubeet-labs/ambitwin-backend/issues/573)) ([fe66395](https://github.com/kubeet-labs/ambitwin-backend/commit/fe66395edd76e1fe6db8b7494806755ff43dff85))
* **deps:** bump url past RUSTSEC-2026-0592 ([#529](https://github.com/kubeet-labs/ambitwin-backend/issues/529)) ([6fb02dd](https://github.com/kubeet-labs/ambitwin-backend/commit/6fb02dd349a977671b152e25d49d0c20d271a1b4))
* **deps:** update dashboard ([#534](https://github.com/kubeet-labs/ambitwin-backend/issues/534)) ([82e8219](https://github.com/kubeet-labs/ambitwin-backend/commit/82e82193b4fa09865e690b653dec017679176143))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* metrics catalog ([#422](https://github.com/kubeet-labs/ambitwin-backend/issues/422)) ([a5cab7e](https://github.com/kubeet-labs/ambitwin-backend/commit/a5cab7ec455a5919308b1d98b598be5ef1a2e0b5))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))


### Performance Improvements

* **ci:** faster and smaller CI pipeline ([#586](https://github.com/kubeet-labs/ambitwin-backend/issues/586)) ([675f74c](https://github.com/kubeet-labs/ambitwin-backend/commit/675f74cdabb79210c48ca570f9eec4e869c55432))

## [0.3.0](https://github.com/kubeet-labs/ambitwin-backend/compare/dashboard-v0.2.0...dashboard-v0.3.0) (2026-12-20)


### Features

* **dashboard:** let editors choose a building's cards ([#542](https://github.com/kubeet-labs/ambitwin-backend/issues/542)) ([e35402e](https://github.com/kubeet-labs/ambitwin-backend/commit/e35402ea42927c15524d4a6d9c81f07100dfae0a))
* device UI dashboard tracking ([#465](https://github.com/kubeet-labs/ambitwin-backend/issues/465)) ([acdf9d3](https://github.com/kubeet-labs/ambitwin-backend/commit/acdf9d39cdcb1fadc99aa99d35c27e5279ca8203))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* live WiFi device positions in the dashboard ([#494](https://github.com/kubeet-labs/ambitwin-backend/issues/494)) ([ef0f775](https://github.com/kubeet-labs/ambitwin-backend/commit/ef0f7754cd7951c5df19d9656ed669d2a9ef6918))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* **ci:** tear down integration stacks when tests fail ([#466](https://github.com/kubeet-labs/ambitwin-backend/issues/466)) ([83f4264](https://github.com/kubeet-labs/ambitwin-backend/commit/83f42645547ba901109d11077e8c17025cb28878))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **dashboard:** check access to building preferences ([#543](https://github.com/kubeet-labs/ambitwin-backend/issues/543)) ([5f1cba1](https://github.com/kubeet-labs/ambitwin-backend/commit/5f1cba1977d56e0536a2c92a1b044b11ff6f5246))
* **deps:** bump serde_json for RUSTSEC-2026-0649 ([#573](https://github.com/kubeet-labs/ambitwin-backend/issues/573)) ([fe66395](https://github.com/kubeet-labs/ambitwin-backend/commit/fe66395edd76e1fe6db8b7494806755ff43dff85))
* **deps:** bump url past RUSTSEC-2026-0592 ([#529](https://github.com/kubeet-labs/ambitwin-backend/issues/529)) ([6fb02dd](https://github.com/kubeet-labs/ambitwin-backend/commit/6fb02dd349a977671b152e25d49d0c20d271a1b4))
* **deps:** update dashboard ([#534](https://github.com/kubeet-labs/ambitwin-backend/issues/534)) ([82e8219](https://github.com/kubeet-labs/ambitwin-backend/commit/82e82193b4fa09865e690b653dec017679176143))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* metrics catalog ([#422](https://github.com/kubeet-labs/ambitwin-backend/issues/422)) ([a5cab7e](https://github.com/kubeet-labs/ambitwin-backend/commit/a5cab7ec455a5919308b1d98b598be5ef1a2e0b5))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))


### Performance Improvements

* **ci:** faster and smaller CI pipeline ([#586](https://github.com/kubeet-labs/ambitwin-backend/issues/586)) ([675f74c](https://github.com/kubeet-labs/ambitwin-backend/commit/675f74cdabb79210c48ca570f9eec4e869c55432))

## [0.2.0](https://github.com/kubeet-labs/ambitwin-backend/compare/dashboard-v0.1.0...dashboard-v0.2.0) (2026-12-19)


### Features

* **dashboard:** let editors choose a building's cards ([#542](https://github.com/kubeet-labs/ambitwin-backend/issues/542)) ([e35402e](https://github.com/kubeet-labs/ambitwin-backend/commit/e35402ea42927c15524d4a6d9c81f07100dfae0a))
* device UI dashboard tracking ([#465](https://github.com/kubeet-labs/ambitwin-backend/issues/465)) ([acdf9d3](https://github.com/kubeet-labs/ambitwin-backend/commit/acdf9d39cdcb1fadc99aa99d35c27e5279ca8203))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* live WiFi device positions in the dashboard ([#494](https://github.com/kubeet-labs/ambitwin-backend/issues/494)) ([ef0f775](https://github.com/kubeet-labs/ambitwin-backend/commit/ef0f7754cd7951c5df19d9656ed669d2a9ef6918))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* **ci:** tear down integration stacks when tests fail ([#466](https://github.com/kubeet-labs/ambitwin-backend/issues/466)) ([83f4264](https://github.com/kubeet-labs/ambitwin-backend/commit/83f42645547ba901109d11077e8c17025cb28878))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **dashboard:** check access to building preferences ([#543](https://github.com/kubeet-labs/ambitwin-backend/issues/543)) ([5f1cba1](https://github.com/kubeet-labs/ambitwin-backend/commit/5f1cba1977d56e0536a2c92a1b044b11ff6f5246))
* **deps:** bump serde_json for RUSTSEC-2026-0649 ([#573](https://github.com/kubeet-labs/ambitwin-backend/issues/573)) ([fe66395](https://github.com/kubeet-labs/ambitwin-backend/commit/fe66395edd76e1fe6db8b7494806755ff43dff85))
* **deps:** bump url past RUSTSEC-2026-0592 ([#529](https://github.com/kubeet-labs/ambitwin-backend/issues/529)) ([6fb02dd](https://github.com/kubeet-labs/ambitwin-backend/commit/6fb02dd349a977671b152e25d49d0c20d271a1b4))
* **deps:** update dashboard ([#534](https://github.com/kubeet-labs/ambitwin-backend/issues/534)) ([82e8219](https://github.com/kubeet-labs/ambitwin-backend/commit/82e82193b4fa09865e690b653dec017679176143))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* metrics catalog ([#422](https://github.com/kubeet-labs/ambitwin-backend/issues/422)) ([a5cab7e](https://github.com/kubeet-labs/ambitwin-backend/commit/a5cab7ec455a5919308b1d98b598be5ef1a2e0b5))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))


### Performance Improvements

* **ci:** faster and smaller CI pipeline ([#586](https://github.com/kubeet-labs/ambitwin-backend/issues/586)) ([675f74c](https://github.com/kubeet-labs/ambitwin-backend/commit/675f74cdabb79210c48ca570f9eec4e869c55432))
