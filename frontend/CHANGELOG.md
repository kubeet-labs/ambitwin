# Changelog

## [0.4.0](https://github.com/kubeet-labs/ambitwin-backend/compare/frontend-v0.3.0...frontend-v0.4.0) (2026-12-20)


### Features

* **chat:** pin the REST conversation shapes in a shared fixture ([#413](https://github.com/kubeet-labs/ambitwin-backend/issues/413)) ([d2b3460](https://github.com/kubeet-labs/ambitwin-backend/commit/d2b3460a40971de9ff8ca897108a51a1c96c7fa9))
* **dashboard:** let editors choose a building's cards ([#542](https://github.com/kubeet-labs/ambitwin-backend/issues/542)) ([e35402e](https://github.com/kubeet-labs/ambitwin-backend/commit/e35402ea42927c15524d4a6d9c81f07100dfae0a))
* floor plans building creation ([#390](https://github.com/kubeet-labs/ambitwin-backend/issues/390)) ([7166581](https://github.com/kubeet-labs/ambitwin-backend/commit/716658189acfc78975d7e8f6243edc9311b7f0c7))
* frontend restyling + sensors ([#429](https://github.com/kubeet-labs/ambitwin-backend/issues/429)) ([69330ce](https://github.com/kubeet-labs/ambitwin-backend/commit/69330cebc6ed857c5ec570ead7ba217d2c2c0352))
* **frontend:** show live devices on the digital twin ([#496](https://github.com/kubeet-labs/ambitwin-backend/issues/496)) ([84dbe42](https://github.com/kubeet-labs/ambitwin-backend/commit/84dbe4279ce4f0e1a0774d346cdff5a5fe1db7a5))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* live WiFi device positions in the dashboard ([#494](https://github.com/kubeet-labs/ambitwin-backend/issues/494)) ([ef0f775](https://github.com/kubeet-labs/ambitwin-backend/commit/ef0f7754cd7951c5df19d9656ed669d2a9ef6918))
* remove building edit feature ([#384](https://github.com/kubeet-labs/ambitwin-backend/issues/384)) ([2433d71](https://github.com/kubeet-labs/ambitwin-backend/commit/2433d7114c9dee8c4b6a21d626bb6abbd729a926))
* router simulator ([#440](https://github.com/kubeet-labs/ambitwin-backend/issues/440)) ([877bfe0](https://github.com/kubeet-labs/ambitwin-backend/commit/877bfe04a6581d29048ab02c812f2ae4fd375e7b))
* **telemetry:** batch ingestion per building tick, signed and validated ([#380](https://github.com/kubeet-labs/ambitwin-backend/issues/380)) ([8aa90fd](https://github.com/kubeet-labs/ambitwin-backend/commit/8aa90fdafda514e7993f614791a1ab8ef2a04d72))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* alert preferences ([#415](https://github.com/kubeet-labs/ambitwin-backend/issues/415)) ([f0bcec9](https://github.com/kubeet-labs/ambitwin-backend/commit/f0bcec9d69079613b63b8f94732bc7626a2e60c1))
* building subscription path ([#364](https://github.com/kubeet-labs/ambitwin-backend/issues/364)) ([6c83e71](https://github.com/kubeet-labs/ambitwin-backend/commit/6c83e715fcd7b38f54de9d701b48f632e5308f79))
* **ci:** re-run contract tests when a shared fixture changes ([#412](https://github.com/kubeet-labs/ambitwin-backend/issues/412)) ([3468681](https://github.com/kubeet-labs/ambitwin-backend/commit/34686816ec9d2a801284ea0e4e3989a9af64fb03))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **dashboard:** check access to building preferences ([#543](https://github.com/kubeet-labs/ambitwin-backend/issues/543)) ([5f1cba1](https://github.com/kubeet-labs/ambitwin-backend/commit/5f1cba1977d56e0536a2c92a1b044b11ff6f5246))
* **frontend:** bump vite past dev server RCE advisory ([#612](https://github.com/kubeet-labs/ambitwin-backend/issues/612)) ([b3d677d](https://github.com/kubeet-labs/ambitwin-backend/commit/b3d677d2b000bda4a1b2fc68b109b07fbee677a8))
* **frontend:** end the session when a call returns 401 ([#514](https://github.com/kubeet-labs/ambitwin-backend/issues/514)) ([d411ca4](https://github.com/kubeet-labs/ambitwin-backend/commit/d411ca42de0d93f120fd4370676642060a331f7d))
* **frontend:** patch ws, dompurify, happy-dom advisories ([#567](https://github.com/kubeet-labs/ambitwin-backend/issues/567)) ([5b90b7f](https://github.com/kubeet-labs/ambitwin-backend/commit/5b90b7f54d71b48179bba7251c32cdbb4bc61a0b))
* **frontend:** update packages with known security issues ([#477](https://github.com/kubeet-labs/ambitwin-backend/issues/477)) ([3993c36](https://github.com/kubeet-labs/ambitwin-backend/commit/3993c363e32c130696c1b1852ad689097eb3c503))
* metrics catalog ([#422](https://github.com/kubeet-labs/ambitwin-backend/issues/422)) ([a5cab7e](https://github.com/kubeet-labs/ambitwin-backend/commit/a5cab7ec455a5919308b1d98b598be5ef1a2e0b5))
* **notification:** never send an alert to every tenant ([#476](https://github.com/kubeet-labs/ambitwin-backend/issues/476)) ([fbfab31](https://github.com/kubeet-labs/ambitwin-backend/commit/fbfab31bcf68858ce8191f8ed9eb1a81a74aaea0))
* sensor to simulator entanglement ([#431](https://github.com/kubeet-labs/ambitwin-backend/issues/431)) ([a59814c](https://github.com/kubeet-labs/ambitwin-backend/commit/a59814c92195d0528259d123909aaf9e47e33209))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))

## [0.3.0](https://github.com/kubeet-labs/ambitwin-backend/compare/frontend-v0.2.0...frontend-v0.3.0) (2026-12-20)


### Features

* **chat:** pin the REST conversation shapes in a shared fixture ([#413](https://github.com/kubeet-labs/ambitwin-backend/issues/413)) ([d2b3460](https://github.com/kubeet-labs/ambitwin-backend/commit/d2b3460a40971de9ff8ca897108a51a1c96c7fa9))
* **dashboard:** let editors choose a building's cards ([#542](https://github.com/kubeet-labs/ambitwin-backend/issues/542)) ([e35402e](https://github.com/kubeet-labs/ambitwin-backend/commit/e35402ea42927c15524d4a6d9c81f07100dfae0a))
* floor plans building creation ([#390](https://github.com/kubeet-labs/ambitwin-backend/issues/390)) ([7166581](https://github.com/kubeet-labs/ambitwin-backend/commit/716658189acfc78975d7e8f6243edc9311b7f0c7))
* frontend restyling + sensors ([#429](https://github.com/kubeet-labs/ambitwin-backend/issues/429)) ([69330ce](https://github.com/kubeet-labs/ambitwin-backend/commit/69330cebc6ed857c5ec570ead7ba217d2c2c0352))
* **frontend:** show live devices on the digital twin ([#496](https://github.com/kubeet-labs/ambitwin-backend/issues/496)) ([84dbe42](https://github.com/kubeet-labs/ambitwin-backend/commit/84dbe4279ce4f0e1a0774d346cdff5a5fe1db7a5))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* live WiFi device positions in the dashboard ([#494](https://github.com/kubeet-labs/ambitwin-backend/issues/494)) ([ef0f775](https://github.com/kubeet-labs/ambitwin-backend/commit/ef0f7754cd7951c5df19d9656ed669d2a9ef6918))
* remove building edit feature ([#384](https://github.com/kubeet-labs/ambitwin-backend/issues/384)) ([2433d71](https://github.com/kubeet-labs/ambitwin-backend/commit/2433d7114c9dee8c4b6a21d626bb6abbd729a926))
* router simulator ([#440](https://github.com/kubeet-labs/ambitwin-backend/issues/440)) ([877bfe0](https://github.com/kubeet-labs/ambitwin-backend/commit/877bfe04a6581d29048ab02c812f2ae4fd375e7b))
* **telemetry:** batch ingestion per building tick, signed and validated ([#380](https://github.com/kubeet-labs/ambitwin-backend/issues/380)) ([8aa90fd](https://github.com/kubeet-labs/ambitwin-backend/commit/8aa90fdafda514e7993f614791a1ab8ef2a04d72))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* alert preferences ([#415](https://github.com/kubeet-labs/ambitwin-backend/issues/415)) ([f0bcec9](https://github.com/kubeet-labs/ambitwin-backend/commit/f0bcec9d69079613b63b8f94732bc7626a2e60c1))
* building subscription path ([#364](https://github.com/kubeet-labs/ambitwin-backend/issues/364)) ([6c83e71](https://github.com/kubeet-labs/ambitwin-backend/commit/6c83e715fcd7b38f54de9d701b48f632e5308f79))
* **ci:** re-run contract tests when a shared fixture changes ([#412](https://github.com/kubeet-labs/ambitwin-backend/issues/412)) ([3468681](https://github.com/kubeet-labs/ambitwin-backend/commit/34686816ec9d2a801284ea0e4e3989a9af64fb03))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **dashboard:** check access to building preferences ([#543](https://github.com/kubeet-labs/ambitwin-backend/issues/543)) ([5f1cba1](https://github.com/kubeet-labs/ambitwin-backend/commit/5f1cba1977d56e0536a2c92a1b044b11ff6f5246))
* **frontend:** bump vite past dev server RCE advisory ([#612](https://github.com/kubeet-labs/ambitwin-backend/issues/612)) ([b3d677d](https://github.com/kubeet-labs/ambitwin-backend/commit/b3d677d2b000bda4a1b2fc68b109b07fbee677a8))
* **frontend:** end the session when a call returns 401 ([#514](https://github.com/kubeet-labs/ambitwin-backend/issues/514)) ([d411ca4](https://github.com/kubeet-labs/ambitwin-backend/commit/d411ca42de0d93f120fd4370676642060a331f7d))
* **frontend:** patch ws, dompurify, happy-dom advisories ([#567](https://github.com/kubeet-labs/ambitwin-backend/issues/567)) ([5b90b7f](https://github.com/kubeet-labs/ambitwin-backend/commit/5b90b7f54d71b48179bba7251c32cdbb4bc61a0b))
* **frontend:** update packages with known security issues ([#477](https://github.com/kubeet-labs/ambitwin-backend/issues/477)) ([3993c36](https://github.com/kubeet-labs/ambitwin-backend/commit/3993c363e32c130696c1b1852ad689097eb3c503))
* metrics catalog ([#422](https://github.com/kubeet-labs/ambitwin-backend/issues/422)) ([a5cab7e](https://github.com/kubeet-labs/ambitwin-backend/commit/a5cab7ec455a5919308b1d98b598be5ef1a2e0b5))
* **notification:** never send an alert to every tenant ([#476](https://github.com/kubeet-labs/ambitwin-backend/issues/476)) ([fbfab31](https://github.com/kubeet-labs/ambitwin-backend/commit/fbfab31bcf68858ce8191f8ed9eb1a81a74aaea0))
* sensor to simulator entanglement ([#431](https://github.com/kubeet-labs/ambitwin-backend/issues/431)) ([a59814c](https://github.com/kubeet-labs/ambitwin-backend/commit/a59814c92195d0528259d123909aaf9e47e33209))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))

## [0.2.0](https://github.com/kubeet-labs/ambitwin-backend/compare/frontend-v0.1.0...frontend-v0.2.0) (2026-12-19)


### Features

* **chat:** pin the REST conversation shapes in a shared fixture ([#413](https://github.com/kubeet-labs/ambitwin-backend/issues/413)) ([d2b3460](https://github.com/kubeet-labs/ambitwin-backend/commit/d2b3460a40971de9ff8ca897108a51a1c96c7fa9))
* **dashboard:** let editors choose a building's cards ([#542](https://github.com/kubeet-labs/ambitwin-backend/issues/542)) ([e35402e](https://github.com/kubeet-labs/ambitwin-backend/commit/e35402ea42927c15524d4a6d9c81f07100dfae0a))
* floor plans building creation ([#390](https://github.com/kubeet-labs/ambitwin-backend/issues/390)) ([7166581](https://github.com/kubeet-labs/ambitwin-backend/commit/716658189acfc78975d7e8f6243edc9311b7f0c7))
* frontend restyling + sensors ([#429](https://github.com/kubeet-labs/ambitwin-backend/issues/429)) ([69330ce](https://github.com/kubeet-labs/ambitwin-backend/commit/69330cebc6ed857c5ec570ead7ba217d2c2c0352))
* **frontend:** show live devices on the digital twin ([#496](https://github.com/kubeet-labs/ambitwin-backend/issues/496)) ([84dbe42](https://github.com/kubeet-labs/ambitwin-backend/commit/84dbe4279ce4f0e1a0774d346cdff5a5fe1db7a5))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* live WiFi device positions in the dashboard ([#494](https://github.com/kubeet-labs/ambitwin-backend/issues/494)) ([ef0f775](https://github.com/kubeet-labs/ambitwin-backend/commit/ef0f7754cd7951c5df19d9656ed669d2a9ef6918))
* remove building edit feature ([#384](https://github.com/kubeet-labs/ambitwin-backend/issues/384)) ([2433d71](https://github.com/kubeet-labs/ambitwin-backend/commit/2433d7114c9dee8c4b6a21d626bb6abbd729a926))
* router simulator ([#440](https://github.com/kubeet-labs/ambitwin-backend/issues/440)) ([877bfe0](https://github.com/kubeet-labs/ambitwin-backend/commit/877bfe04a6581d29048ab02c812f2ae4fd375e7b))
* **telemetry:** batch ingestion per building tick, signed and validated ([#380](https://github.com/kubeet-labs/ambitwin-backend/issues/380)) ([8aa90fd](https://github.com/kubeet-labs/ambitwin-backend/commit/8aa90fdafda514e7993f614791a1ab8ef2a04d72))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* alert preferences ([#415](https://github.com/kubeet-labs/ambitwin-backend/issues/415)) ([f0bcec9](https://github.com/kubeet-labs/ambitwin-backend/commit/f0bcec9d69079613b63b8f94732bc7626a2e60c1))
* building subscription path ([#364](https://github.com/kubeet-labs/ambitwin-backend/issues/364)) ([6c83e71](https://github.com/kubeet-labs/ambitwin-backend/commit/6c83e715fcd7b38f54de9d701b48f632e5308f79))
* **ci:** re-run contract tests when a shared fixture changes ([#412](https://github.com/kubeet-labs/ambitwin-backend/issues/412)) ([3468681](https://github.com/kubeet-labs/ambitwin-backend/commit/34686816ec9d2a801284ea0e4e3989a9af64fb03))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **dashboard:** check access to building preferences ([#543](https://github.com/kubeet-labs/ambitwin-backend/issues/543)) ([5f1cba1](https://github.com/kubeet-labs/ambitwin-backend/commit/5f1cba1977d56e0536a2c92a1b044b11ff6f5246))
* **frontend:** bump vite past dev server RCE advisory ([#612](https://github.com/kubeet-labs/ambitwin-backend/issues/612)) ([b3d677d](https://github.com/kubeet-labs/ambitwin-backend/commit/b3d677d2b000bda4a1b2fc68b109b07fbee677a8))
* **frontend:** end the session when a call returns 401 ([#514](https://github.com/kubeet-labs/ambitwin-backend/issues/514)) ([d411ca4](https://github.com/kubeet-labs/ambitwin-backend/commit/d411ca42de0d93f120fd4370676642060a331f7d))
* **frontend:** patch ws, dompurify, happy-dom advisories ([#567](https://github.com/kubeet-labs/ambitwin-backend/issues/567)) ([5b90b7f](https://github.com/kubeet-labs/ambitwin-backend/commit/5b90b7f54d71b48179bba7251c32cdbb4bc61a0b))
* **frontend:** update packages with known security issues ([#477](https://github.com/kubeet-labs/ambitwin-backend/issues/477)) ([3993c36](https://github.com/kubeet-labs/ambitwin-backend/commit/3993c363e32c130696c1b1852ad689097eb3c503))
* metrics catalog ([#422](https://github.com/kubeet-labs/ambitwin-backend/issues/422)) ([a5cab7e](https://github.com/kubeet-labs/ambitwin-backend/commit/a5cab7ec455a5919308b1d98b598be5ef1a2e0b5))
* **notification:** never send an alert to every tenant ([#476](https://github.com/kubeet-labs/ambitwin-backend/issues/476)) ([fbfab31](https://github.com/kubeet-labs/ambitwin-backend/commit/fbfab31bcf68858ce8191f8ed9eb1a81a74aaea0))
* sensor to simulator entanglement ([#431](https://github.com/kubeet-labs/ambitwin-backend/issues/431)) ([a59814c](https://github.com/kubeet-labs/ambitwin-backend/commit/a59814c92195d0528259d123909aaf9e47e33209))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))
