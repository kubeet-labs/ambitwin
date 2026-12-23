# Changelog

## [0.10.0-alpha](https://github.com/kubeet-labs/ambitwin-backend/compare/digital-twin-v0.9.1-alpha...digital-twin-v0.10.0-alpha) (2026-12-23)


### ⚠ BREAKING CHANGES

* **telemetry:** count Wi-Fi phones per router and area ([#669](https://github.com/kubeet-labs/ambitwin-backend/issues/669))
* remove per-phone Wi-Fi tracking ([#668](https://github.com/kubeet-labs/ambitwin-backend/issues/668))

### Features

* **telemetry:** count Wi-Fi phones per router and area ([#669](https://github.com/kubeet-labs/ambitwin-backend/issues/669)) ([6cf240e](https://github.com/kubeet-labs/ambitwin-backend/commit/6cf240e9cf21e2519ef2fd356a831bb20ef4c4c6))


### Code Refactoring

* remove per-phone Wi-Fi tracking ([#668](https://github.com/kubeet-labs/ambitwin-backend/issues/668)) ([b48e031](https://github.com/kubeet-labs/ambitwin-backend/commit/b48e031ec04a90df27c519bc321cb574d5294ad3))

## [0.9.1-alpha](https://github.com/kubeet-labs/ambitwin-backend/compare/digital-twin-v0.9.0-alpha...digital-twin-v0.9.1-alpha) (2026-12-22)


### Features

* **ci:** tag every image with the stack version ([#632](https://github.com/kubeet-labs/ambitwin-backend/issues/632)) ([36ccab1](https://github.com/kubeet-labs/ambitwin-backend/commit/36ccab170ba702bf96ff30df624720c65dd77be0))
* **dashboard:** let editors choose a building's cards ([#542](https://github.com/kubeet-labs/ambitwin-backend/issues/542)) ([e35402e](https://github.com/kubeet-labs/ambitwin-backend/commit/e35402ea42927c15524d4a6d9c81f07100dfae0a))
* device UI dashboard tracking ([#465](https://github.com/kubeet-labs/ambitwin-backend/issues/465)) ([acdf9d3](https://github.com/kubeet-labs/ambitwin-backend/commit/acdf9d39cdcb1fadc99aa99d35c27e5279ca8203))
* frontend restyling + sensors ([#429](https://github.com/kubeet-labs/ambitwin-backend/issues/429)) ([69330ce](https://github.com/kubeet-labs/ambitwin-backend/commit/69330cebc6ed857c5ec570ead7ba217d2c2c0352))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* live WiFi device positions in the dashboard ([#494](https://github.com/kubeet-labs/ambitwin-backend/issues/494)) ([ef0f775](https://github.com/kubeet-labs/ambitwin-backend/commit/ef0f7754cd7951c5df19d9656ed669d2a9ef6918))
* remove building edit feature ([#384](https://github.com/kubeet-labs/ambitwin-backend/issues/384)) ([2433d71](https://github.com/kubeet-labs/ambitwin-backend/commit/2433d7114c9dee8c4b6a21d626bb6abbd729a926))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* **ci:** tear down integration stacks when tests fail ([#466](https://github.com/kubeet-labs/ambitwin-backend/issues/466)) ([83f4264](https://github.com/kubeet-labs/ambitwin-backend/commit/83f42645547ba901109d11077e8c17025cb28878))
* claims check ([#487](https://github.com/kubeet-labs/ambitwin-backend/issues/487)) ([cfde65d](https://github.com/kubeet-labs/ambitwin-backend/commit/cfde65dfbcdc2597544c1ba6be45c5491475c527))
* commit registration offsets only after the work is done ([#478](https://github.com/kubeet-labs/ambitwin-backend/issues/478)) ([2328cce](https://github.com/kubeet-labs/ambitwin-backend/commit/2328cce6ede26c65de83b6a827e8e205a5d5375e))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **dashboard:** check access to building preferences ([#543](https://github.com/kubeet-labs/ambitwin-backend/issues/543)) ([5f1cba1](https://github.com/kubeet-labs/ambitwin-backend/commit/5f1cba1977d56e0536a2c92a1b044b11ff6f5246))
* **deps:** bump serde_json for RUSTSEC-2026-0649 ([#573](https://github.com/kubeet-labs/ambitwin-backend/issues/573)) ([fe66395](https://github.com/kubeet-labs/ambitwin-backend/commit/fe66395edd76e1fe6db8b7494806755ff43dff85))
* **deps:** bump url past RUSTSEC-2026-0592 ([#529](https://github.com/kubeet-labs/ambitwin-backend/issues/529)) ([6fb02dd](https://github.com/kubeet-labs/ambitwin-backend/commit/6fb02dd349a977671b152e25d49d0c20d271a1b4))
* **deps:** update digital-twin ([#388](https://github.com/kubeet-labs/ambitwin-backend/issues/388)) ([c045156](https://github.com/kubeet-labs/ambitwin-backend/commit/c04515612db7410b18de0addf332ef1cd42ffecc))
* **deps:** update digital-twin ([#556](https://github.com/kubeet-labs/ambitwin-backend/issues/556)) ([7847c17](https://github.com/kubeet-labs/ambitwin-backend/commit/7847c1785fdcf180266dc31c4ec40887a0ddb76b))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* **k8s:** rate limit on istio ([#572](https://github.com/kubeet-labs/ambitwin-backend/issues/572)) ([89390e3](https://github.com/kubeet-labs/ambitwin-backend/commit/89390e380b1c66e0ec35858c8217bbe7314ddc90))
* key rate limits on the edge's address, drop idle clients ([#472](https://github.com/kubeet-labs/ambitwin-backend/issues/472)) ([b894459](https://github.com/kubeet-labs/ambitwin-backend/commit/b8944590b5c60a5599a7713382dc6e6f3aa47a69))
* metrics catalog ([#422](https://github.com/kubeet-labs/ambitwin-backend/issues/422)) ([a5cab7e](https://github.com/kubeet-labs/ambitwin-backend/commit/a5cab7ec455a5919308b1d98b598be5ef1a2e0b5))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))


### Performance Improvements

* **ci:** faster and smaller CI pipeline ([#586](https://github.com/kubeet-labs/ambitwin-backend/issues/586)) ([675f74c](https://github.com/kubeet-labs/ambitwin-backend/commit/675f74cdabb79210c48ca570f9eec4e869c55432))

## [0.9.0](https://github.com/kubeet-labs/ambitwin-backend/compare/digital-twin-v0.8.0...digital-twin-v0.9.0) (2026-12-22)


### Features

* **ci:** tag every image with the stack version ([#632](https://github.com/kubeet-labs/ambitwin-backend/issues/632)) ([36ccab1](https://github.com/kubeet-labs/ambitwin-backend/commit/36ccab170ba702bf96ff30df624720c65dd77be0))
* **dashboard:** let editors choose a building's cards ([#542](https://github.com/kubeet-labs/ambitwin-backend/issues/542)) ([e35402e](https://github.com/kubeet-labs/ambitwin-backend/commit/e35402ea42927c15524d4a6d9c81f07100dfae0a))
* device UI dashboard tracking ([#465](https://github.com/kubeet-labs/ambitwin-backend/issues/465)) ([acdf9d3](https://github.com/kubeet-labs/ambitwin-backend/commit/acdf9d39cdcb1fadc99aa99d35c27e5279ca8203))
* frontend restyling + sensors ([#429](https://github.com/kubeet-labs/ambitwin-backend/issues/429)) ([69330ce](https://github.com/kubeet-labs/ambitwin-backend/commit/69330cebc6ed857c5ec570ead7ba217d2c2c0352))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* live WiFi device positions in the dashboard ([#494](https://github.com/kubeet-labs/ambitwin-backend/issues/494)) ([ef0f775](https://github.com/kubeet-labs/ambitwin-backend/commit/ef0f7754cd7951c5df19d9656ed669d2a9ef6918))
* remove building edit feature ([#384](https://github.com/kubeet-labs/ambitwin-backend/issues/384)) ([2433d71](https://github.com/kubeet-labs/ambitwin-backend/commit/2433d7114c9dee8c4b6a21d626bb6abbd729a926))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* **ci:** tear down integration stacks when tests fail ([#466](https://github.com/kubeet-labs/ambitwin-backend/issues/466)) ([83f4264](https://github.com/kubeet-labs/ambitwin-backend/commit/83f42645547ba901109d11077e8c17025cb28878))
* claims check ([#487](https://github.com/kubeet-labs/ambitwin-backend/issues/487)) ([cfde65d](https://github.com/kubeet-labs/ambitwin-backend/commit/cfde65dfbcdc2597544c1ba6be45c5491475c527))
* commit registration offsets only after the work is done ([#478](https://github.com/kubeet-labs/ambitwin-backend/issues/478)) ([2328cce](https://github.com/kubeet-labs/ambitwin-backend/commit/2328cce6ede26c65de83b6a827e8e205a5d5375e))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **dashboard:** check access to building preferences ([#543](https://github.com/kubeet-labs/ambitwin-backend/issues/543)) ([5f1cba1](https://github.com/kubeet-labs/ambitwin-backend/commit/5f1cba1977d56e0536a2c92a1b044b11ff6f5246))
* **deps:** bump serde_json for RUSTSEC-2026-0649 ([#573](https://github.com/kubeet-labs/ambitwin-backend/issues/573)) ([fe66395](https://github.com/kubeet-labs/ambitwin-backend/commit/fe66395edd76e1fe6db8b7494806755ff43dff85))
* **deps:** bump url past RUSTSEC-2026-0592 ([#529](https://github.com/kubeet-labs/ambitwin-backend/issues/529)) ([6fb02dd](https://github.com/kubeet-labs/ambitwin-backend/commit/6fb02dd349a977671b152e25d49d0c20d271a1b4))
* **deps:** update digital-twin ([#388](https://github.com/kubeet-labs/ambitwin-backend/issues/388)) ([c045156](https://github.com/kubeet-labs/ambitwin-backend/commit/c04515612db7410b18de0addf332ef1cd42ffecc))
* **deps:** update digital-twin ([#556](https://github.com/kubeet-labs/ambitwin-backend/issues/556)) ([7847c17](https://github.com/kubeet-labs/ambitwin-backend/commit/7847c1785fdcf180266dc31c4ec40887a0ddb76b))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* **k8s:** rate limit on istio ([#572](https://github.com/kubeet-labs/ambitwin-backend/issues/572)) ([89390e3](https://github.com/kubeet-labs/ambitwin-backend/commit/89390e380b1c66e0ec35858c8217bbe7314ddc90))
* key rate limits on the edge's address, drop idle clients ([#472](https://github.com/kubeet-labs/ambitwin-backend/issues/472)) ([b894459](https://github.com/kubeet-labs/ambitwin-backend/commit/b8944590b5c60a5599a7713382dc6e6f3aa47a69))
* metrics catalog ([#422](https://github.com/kubeet-labs/ambitwin-backend/issues/422)) ([a5cab7e](https://github.com/kubeet-labs/ambitwin-backend/commit/a5cab7ec455a5919308b1d98b598be5ef1a2e0b5))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))


### Performance Improvements

* **ci:** faster and smaller CI pipeline ([#586](https://github.com/kubeet-labs/ambitwin-backend/issues/586)) ([675f74c](https://github.com/kubeet-labs/ambitwin-backend/commit/675f74cdabb79210c48ca570f9eec4e869c55432))

## [0.8.0](https://github.com/kubeet-labs/ambitwin-backend/compare/digital-twin-v0.7.0...digital-twin-v0.8.0) (2026-12-22)


### Features

* **ci:** tag every image with the stack version ([#632](https://github.com/kubeet-labs/ambitwin-backend/issues/632)) ([36ccab1](https://github.com/kubeet-labs/ambitwin-backend/commit/36ccab170ba702bf96ff30df624720c65dd77be0))
* **dashboard:** let editors choose a building's cards ([#542](https://github.com/kubeet-labs/ambitwin-backend/issues/542)) ([e35402e](https://github.com/kubeet-labs/ambitwin-backend/commit/e35402ea42927c15524d4a6d9c81f07100dfae0a))
* device UI dashboard tracking ([#465](https://github.com/kubeet-labs/ambitwin-backend/issues/465)) ([acdf9d3](https://github.com/kubeet-labs/ambitwin-backend/commit/acdf9d39cdcb1fadc99aa99d35c27e5279ca8203))
* frontend restyling + sensors ([#429](https://github.com/kubeet-labs/ambitwin-backend/issues/429)) ([69330ce](https://github.com/kubeet-labs/ambitwin-backend/commit/69330cebc6ed857c5ec570ead7ba217d2c2c0352))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* live WiFi device positions in the dashboard ([#494](https://github.com/kubeet-labs/ambitwin-backend/issues/494)) ([ef0f775](https://github.com/kubeet-labs/ambitwin-backend/commit/ef0f7754cd7951c5df19d9656ed669d2a9ef6918))
* remove building edit feature ([#384](https://github.com/kubeet-labs/ambitwin-backend/issues/384)) ([2433d71](https://github.com/kubeet-labs/ambitwin-backend/commit/2433d7114c9dee8c4b6a21d626bb6abbd729a926))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* **ci:** tear down integration stacks when tests fail ([#466](https://github.com/kubeet-labs/ambitwin-backend/issues/466)) ([83f4264](https://github.com/kubeet-labs/ambitwin-backend/commit/83f42645547ba901109d11077e8c17025cb28878))
* claims check ([#487](https://github.com/kubeet-labs/ambitwin-backend/issues/487)) ([cfde65d](https://github.com/kubeet-labs/ambitwin-backend/commit/cfde65dfbcdc2597544c1ba6be45c5491475c527))
* commit registration offsets only after the work is done ([#478](https://github.com/kubeet-labs/ambitwin-backend/issues/478)) ([2328cce](https://github.com/kubeet-labs/ambitwin-backend/commit/2328cce6ede26c65de83b6a827e8e205a5d5375e))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **dashboard:** check access to building preferences ([#543](https://github.com/kubeet-labs/ambitwin-backend/issues/543)) ([5f1cba1](https://github.com/kubeet-labs/ambitwin-backend/commit/5f1cba1977d56e0536a2c92a1b044b11ff6f5246))
* **deps:** bump serde_json for RUSTSEC-2026-0649 ([#573](https://github.com/kubeet-labs/ambitwin-backend/issues/573)) ([fe66395](https://github.com/kubeet-labs/ambitwin-backend/commit/fe66395edd76e1fe6db8b7494806755ff43dff85))
* **deps:** bump url past RUSTSEC-2026-0592 ([#529](https://github.com/kubeet-labs/ambitwin-backend/issues/529)) ([6fb02dd](https://github.com/kubeet-labs/ambitwin-backend/commit/6fb02dd349a977671b152e25d49d0c20d271a1b4))
* **deps:** update digital-twin ([#388](https://github.com/kubeet-labs/ambitwin-backend/issues/388)) ([c045156](https://github.com/kubeet-labs/ambitwin-backend/commit/c04515612db7410b18de0addf332ef1cd42ffecc))
* **deps:** update digital-twin ([#556](https://github.com/kubeet-labs/ambitwin-backend/issues/556)) ([7847c17](https://github.com/kubeet-labs/ambitwin-backend/commit/7847c1785fdcf180266dc31c4ec40887a0ddb76b))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* **k8s:** rate limit on istio ([#572](https://github.com/kubeet-labs/ambitwin-backend/issues/572)) ([89390e3](https://github.com/kubeet-labs/ambitwin-backend/commit/89390e380b1c66e0ec35858c8217bbe7314ddc90))
* key rate limits on the edge's address, drop idle clients ([#472](https://github.com/kubeet-labs/ambitwin-backend/issues/472)) ([b894459](https://github.com/kubeet-labs/ambitwin-backend/commit/b8944590b5c60a5599a7713382dc6e6f3aa47a69))
* metrics catalog ([#422](https://github.com/kubeet-labs/ambitwin-backend/issues/422)) ([a5cab7e](https://github.com/kubeet-labs/ambitwin-backend/commit/a5cab7ec455a5919308b1d98b598be5ef1a2e0b5))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))


### Performance Improvements

* **ci:** faster and smaller CI pipeline ([#586](https://github.com/kubeet-labs/ambitwin-backend/issues/586)) ([675f74c](https://github.com/kubeet-labs/ambitwin-backend/commit/675f74cdabb79210c48ca570f9eec4e869c55432))

## [0.7.0](https://github.com/kubeet-labs/ambitwin-backend/compare/digital-twin-v0.6.0...digital-twin-v0.7.0) (2026-12-20)


### Features

* **ci:** tag every image with the stack version ([#632](https://github.com/kubeet-labs/ambitwin-backend/issues/632)) ([36ccab1](https://github.com/kubeet-labs/ambitwin-backend/commit/36ccab170ba702bf96ff30df624720c65dd77be0))
* **dashboard:** let editors choose a building's cards ([#542](https://github.com/kubeet-labs/ambitwin-backend/issues/542)) ([e35402e](https://github.com/kubeet-labs/ambitwin-backend/commit/e35402ea42927c15524d4a6d9c81f07100dfae0a))
* device UI dashboard tracking ([#465](https://github.com/kubeet-labs/ambitwin-backend/issues/465)) ([acdf9d3](https://github.com/kubeet-labs/ambitwin-backend/commit/acdf9d39cdcb1fadc99aa99d35c27e5279ca8203))
* frontend restyling + sensors ([#429](https://github.com/kubeet-labs/ambitwin-backend/issues/429)) ([69330ce](https://github.com/kubeet-labs/ambitwin-backend/commit/69330cebc6ed857c5ec570ead7ba217d2c2c0352))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* live WiFi device positions in the dashboard ([#494](https://github.com/kubeet-labs/ambitwin-backend/issues/494)) ([ef0f775](https://github.com/kubeet-labs/ambitwin-backend/commit/ef0f7754cd7951c5df19d9656ed669d2a9ef6918))
* remove building edit feature ([#384](https://github.com/kubeet-labs/ambitwin-backend/issues/384)) ([2433d71](https://github.com/kubeet-labs/ambitwin-backend/commit/2433d7114c9dee8c4b6a21d626bb6abbd729a926))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* **ci:** tear down integration stacks when tests fail ([#466](https://github.com/kubeet-labs/ambitwin-backend/issues/466)) ([83f4264](https://github.com/kubeet-labs/ambitwin-backend/commit/83f42645547ba901109d11077e8c17025cb28878))
* claims check ([#487](https://github.com/kubeet-labs/ambitwin-backend/issues/487)) ([cfde65d](https://github.com/kubeet-labs/ambitwin-backend/commit/cfde65dfbcdc2597544c1ba6be45c5491475c527))
* commit registration offsets only after the work is done ([#478](https://github.com/kubeet-labs/ambitwin-backend/issues/478)) ([2328cce](https://github.com/kubeet-labs/ambitwin-backend/commit/2328cce6ede26c65de83b6a827e8e205a5d5375e))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **dashboard:** check access to building preferences ([#543](https://github.com/kubeet-labs/ambitwin-backend/issues/543)) ([5f1cba1](https://github.com/kubeet-labs/ambitwin-backend/commit/5f1cba1977d56e0536a2c92a1b044b11ff6f5246))
* **deps:** bump serde_json for RUSTSEC-2026-0649 ([#573](https://github.com/kubeet-labs/ambitwin-backend/issues/573)) ([fe66395](https://github.com/kubeet-labs/ambitwin-backend/commit/fe66395edd76e1fe6db8b7494806755ff43dff85))
* **deps:** bump url past RUSTSEC-2026-0592 ([#529](https://github.com/kubeet-labs/ambitwin-backend/issues/529)) ([6fb02dd](https://github.com/kubeet-labs/ambitwin-backend/commit/6fb02dd349a977671b152e25d49d0c20d271a1b4))
* **deps:** update digital-twin ([#388](https://github.com/kubeet-labs/ambitwin-backend/issues/388)) ([c045156](https://github.com/kubeet-labs/ambitwin-backend/commit/c04515612db7410b18de0addf332ef1cd42ffecc))
* **deps:** update digital-twin ([#556](https://github.com/kubeet-labs/ambitwin-backend/issues/556)) ([7847c17](https://github.com/kubeet-labs/ambitwin-backend/commit/7847c1785fdcf180266dc31c4ec40887a0ddb76b))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* **k8s:** rate limit on istio ([#572](https://github.com/kubeet-labs/ambitwin-backend/issues/572)) ([89390e3](https://github.com/kubeet-labs/ambitwin-backend/commit/89390e380b1c66e0ec35858c8217bbe7314ddc90))
* key rate limits on the edge's address, drop idle clients ([#472](https://github.com/kubeet-labs/ambitwin-backend/issues/472)) ([b894459](https://github.com/kubeet-labs/ambitwin-backend/commit/b8944590b5c60a5599a7713382dc6e6f3aa47a69))
* metrics catalog ([#422](https://github.com/kubeet-labs/ambitwin-backend/issues/422)) ([a5cab7e](https://github.com/kubeet-labs/ambitwin-backend/commit/a5cab7ec455a5919308b1d98b598be5ef1a2e0b5))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))


### Performance Improvements

* **ci:** faster and smaller CI pipeline ([#586](https://github.com/kubeet-labs/ambitwin-backend/issues/586)) ([675f74c](https://github.com/kubeet-labs/ambitwin-backend/commit/675f74cdabb79210c48ca570f9eec4e869c55432))

## [0.6.0](https://github.com/kubeet-labs/ambitwin-backend/compare/digital-twin-v0.5.0...digital-twin-v0.6.0) (2026-12-20)


### Features

* **dashboard:** let editors choose a building's cards ([#542](https://github.com/kubeet-labs/ambitwin-backend/issues/542)) ([e35402e](https://github.com/kubeet-labs/ambitwin-backend/commit/e35402ea42927c15524d4a6d9c81f07100dfae0a))
* device UI dashboard tracking ([#465](https://github.com/kubeet-labs/ambitwin-backend/issues/465)) ([acdf9d3](https://github.com/kubeet-labs/ambitwin-backend/commit/acdf9d39cdcb1fadc99aa99d35c27e5279ca8203))
* frontend restyling + sensors ([#429](https://github.com/kubeet-labs/ambitwin-backend/issues/429)) ([69330ce](https://github.com/kubeet-labs/ambitwin-backend/commit/69330cebc6ed857c5ec570ead7ba217d2c2c0352))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* live WiFi device positions in the dashboard ([#494](https://github.com/kubeet-labs/ambitwin-backend/issues/494)) ([ef0f775](https://github.com/kubeet-labs/ambitwin-backend/commit/ef0f7754cd7951c5df19d9656ed669d2a9ef6918))
* remove building edit feature ([#384](https://github.com/kubeet-labs/ambitwin-backend/issues/384)) ([2433d71](https://github.com/kubeet-labs/ambitwin-backend/commit/2433d7114c9dee8c4b6a21d626bb6abbd729a926))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* **ci:** tear down integration stacks when tests fail ([#466](https://github.com/kubeet-labs/ambitwin-backend/issues/466)) ([83f4264](https://github.com/kubeet-labs/ambitwin-backend/commit/83f42645547ba901109d11077e8c17025cb28878))
* claims check ([#487](https://github.com/kubeet-labs/ambitwin-backend/issues/487)) ([cfde65d](https://github.com/kubeet-labs/ambitwin-backend/commit/cfde65dfbcdc2597544c1ba6be45c5491475c527))
* commit registration offsets only after the work is done ([#478](https://github.com/kubeet-labs/ambitwin-backend/issues/478)) ([2328cce](https://github.com/kubeet-labs/ambitwin-backend/commit/2328cce6ede26c65de83b6a827e8e205a5d5375e))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **dashboard:** check access to building preferences ([#543](https://github.com/kubeet-labs/ambitwin-backend/issues/543)) ([5f1cba1](https://github.com/kubeet-labs/ambitwin-backend/commit/5f1cba1977d56e0536a2c92a1b044b11ff6f5246))
* **deps:** bump serde_json for RUSTSEC-2026-0649 ([#573](https://github.com/kubeet-labs/ambitwin-backend/issues/573)) ([fe66395](https://github.com/kubeet-labs/ambitwin-backend/commit/fe66395edd76e1fe6db8b7494806755ff43dff85))
* **deps:** bump url past RUSTSEC-2026-0592 ([#529](https://github.com/kubeet-labs/ambitwin-backend/issues/529)) ([6fb02dd](https://github.com/kubeet-labs/ambitwin-backend/commit/6fb02dd349a977671b152e25d49d0c20d271a1b4))
* **deps:** update digital-twin ([#388](https://github.com/kubeet-labs/ambitwin-backend/issues/388)) ([c045156](https://github.com/kubeet-labs/ambitwin-backend/commit/c04515612db7410b18de0addf332ef1cd42ffecc))
* **deps:** update digital-twin ([#556](https://github.com/kubeet-labs/ambitwin-backend/issues/556)) ([7847c17](https://github.com/kubeet-labs/ambitwin-backend/commit/7847c1785fdcf180266dc31c4ec40887a0ddb76b))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* **k8s:** rate limit on istio ([#572](https://github.com/kubeet-labs/ambitwin-backend/issues/572)) ([89390e3](https://github.com/kubeet-labs/ambitwin-backend/commit/89390e380b1c66e0ec35858c8217bbe7314ddc90))
* key rate limits on the edge's address, drop idle clients ([#472](https://github.com/kubeet-labs/ambitwin-backend/issues/472)) ([b894459](https://github.com/kubeet-labs/ambitwin-backend/commit/b8944590b5c60a5599a7713382dc6e6f3aa47a69))
* metrics catalog ([#422](https://github.com/kubeet-labs/ambitwin-backend/issues/422)) ([a5cab7e](https://github.com/kubeet-labs/ambitwin-backend/commit/a5cab7ec455a5919308b1d98b598be5ef1a2e0b5))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))


### Performance Improvements

* **ci:** faster and smaller CI pipeline ([#586](https://github.com/kubeet-labs/ambitwin-backend/issues/586)) ([675f74c](https://github.com/kubeet-labs/ambitwin-backend/commit/675f74cdabb79210c48ca570f9eec4e869c55432))

## [0.5.0](https://github.com/kubeet-labs/ambitwin-backend/compare/digital-twin-v0.4.0...digital-twin-v0.5.0) (2026-12-19)


### Features

* **dashboard:** let editors choose a building's cards ([#542](https://github.com/kubeet-labs/ambitwin-backend/issues/542)) ([e35402e](https://github.com/kubeet-labs/ambitwin-backend/commit/e35402ea42927c15524d4a6d9c81f07100dfae0a))
* device UI dashboard tracking ([#465](https://github.com/kubeet-labs/ambitwin-backend/issues/465)) ([acdf9d3](https://github.com/kubeet-labs/ambitwin-backend/commit/acdf9d39cdcb1fadc99aa99d35c27e5279ca8203))
* frontend restyling + sensors ([#429](https://github.com/kubeet-labs/ambitwin-backend/issues/429)) ([69330ce](https://github.com/kubeet-labs/ambitwin-backend/commit/69330cebc6ed857c5ec570ead7ba217d2c2c0352))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* live WiFi device positions in the dashboard ([#494](https://github.com/kubeet-labs/ambitwin-backend/issues/494)) ([ef0f775](https://github.com/kubeet-labs/ambitwin-backend/commit/ef0f7754cd7951c5df19d9656ed669d2a9ef6918))
* remove building edit feature ([#384](https://github.com/kubeet-labs/ambitwin-backend/issues/384)) ([2433d71](https://github.com/kubeet-labs/ambitwin-backend/commit/2433d7114c9dee8c4b6a21d626bb6abbd729a926))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* **ci:** tear down integration stacks when tests fail ([#466](https://github.com/kubeet-labs/ambitwin-backend/issues/466)) ([83f4264](https://github.com/kubeet-labs/ambitwin-backend/commit/83f42645547ba901109d11077e8c17025cb28878))
* claims check ([#487](https://github.com/kubeet-labs/ambitwin-backend/issues/487)) ([cfde65d](https://github.com/kubeet-labs/ambitwin-backend/commit/cfde65dfbcdc2597544c1ba6be45c5491475c527))
* commit registration offsets only after the work is done ([#478](https://github.com/kubeet-labs/ambitwin-backend/issues/478)) ([2328cce](https://github.com/kubeet-labs/ambitwin-backend/commit/2328cce6ede26c65de83b6a827e8e205a5d5375e))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **dashboard:** check access to building preferences ([#543](https://github.com/kubeet-labs/ambitwin-backend/issues/543)) ([5f1cba1](https://github.com/kubeet-labs/ambitwin-backend/commit/5f1cba1977d56e0536a2c92a1b044b11ff6f5246))
* **deps:** bump serde_json for RUSTSEC-2026-0649 ([#573](https://github.com/kubeet-labs/ambitwin-backend/issues/573)) ([fe66395](https://github.com/kubeet-labs/ambitwin-backend/commit/fe66395edd76e1fe6db8b7494806755ff43dff85))
* **deps:** bump url past RUSTSEC-2026-0592 ([#529](https://github.com/kubeet-labs/ambitwin-backend/issues/529)) ([6fb02dd](https://github.com/kubeet-labs/ambitwin-backend/commit/6fb02dd349a977671b152e25d49d0c20d271a1b4))
* **deps:** update digital-twin ([#388](https://github.com/kubeet-labs/ambitwin-backend/issues/388)) ([c045156](https://github.com/kubeet-labs/ambitwin-backend/commit/c04515612db7410b18de0addf332ef1cd42ffecc))
* **deps:** update digital-twin ([#556](https://github.com/kubeet-labs/ambitwin-backend/issues/556)) ([7847c17](https://github.com/kubeet-labs/ambitwin-backend/commit/7847c1785fdcf180266dc31c4ec40887a0ddb76b))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* **k8s:** rate limit on istio ([#572](https://github.com/kubeet-labs/ambitwin-backend/issues/572)) ([89390e3](https://github.com/kubeet-labs/ambitwin-backend/commit/89390e380b1c66e0ec35858c8217bbe7314ddc90))
* key rate limits on the edge's address, drop idle clients ([#472](https://github.com/kubeet-labs/ambitwin-backend/issues/472)) ([b894459](https://github.com/kubeet-labs/ambitwin-backend/commit/b8944590b5c60a5599a7713382dc6e6f3aa47a69))
* metrics catalog ([#422](https://github.com/kubeet-labs/ambitwin-backend/issues/422)) ([a5cab7e](https://github.com/kubeet-labs/ambitwin-backend/commit/a5cab7ec455a5919308b1d98b598be5ef1a2e0b5))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))


### Performance Improvements

* **ci:** faster and smaller CI pipeline ([#586](https://github.com/kubeet-labs/ambitwin-backend/issues/586)) ([675f74c](https://github.com/kubeet-labs/ambitwin-backend/commit/675f74cdabb79210c48ca570f9eec4e869c55432))

## [0.4.0](https://github.com/NickGhignatti/crowd-vision/compare/digital-twin-v0.3.0...digital-twin-v0.4.0) (2026-08-03)


### Features

* building upload notification ([#335](https://github.com/NickGhignatti/crowd-vision/issues/335)) ([f8027ad](https://github.com/NickGhignatti/crowd-vision/commit/f8027ad3a83a774f921335a4979ca3b2a5f9dcfb))
* **digital-twin:** add supports for SLOs and SLIs ([#327](https://github.com/NickGhignatti/crowd-vision/issues/327)) ([d67c21e](https://github.com/NickGhignatti/crowd-vision/commit/d67c21ea400b977a9679561b597c84a1a33abb6c))

## [0.3.0](https://github.com/NickGhignatti/crowd-vision/compare/digital-twin-v0.2.0...digital-twin-v0.3.0) (2026-08-03)


### Features

* building upload notification ([#335](https://github.com/NickGhignatti/crowd-vision/issues/335)) ([f8027ad](https://github.com/NickGhignatti/crowd-vision/commit/f8027ad3a83a774f921335a4979ca3b2a5f9dcfb))

## [0.2.0](https://github.com/NickGhignatti/crowd-vision/compare/digital-twin-v0.1.0...digital-twin-v0.2.0) (2026-08-02)


### Features

* **digital-twin:** add supports for SLOs and SLIs ([#327](https://github.com/NickGhignatti/crowd-vision/issues/327)) ([d67c21e](https://github.com/NickGhignatti/crowd-vision/commit/d67c21ea400b977a9679561b597c84a1a33abb6c))
