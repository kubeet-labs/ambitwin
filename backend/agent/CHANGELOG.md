# Changelog

## [0.6.1-alpha](https://github.com/kubeet-labs/ambitwin-backend/compare/agent-v0.6.0-alpha...agent-v0.6.1-alpha) (2026-12-22)


### Features

* **agent:** ingest the docs from the private docs repo ([#636](https://github.com/kubeet-labs/ambitwin-backend/issues/636)) ([9fa9b77](https://github.com/kubeet-labs/ambitwin-backend/commit/9fa9b77c0520e89928193e1f93550fe861892ae5))
* **ci:** tag every image with the stack version ([#632](https://github.com/kubeet-labs/ambitwin-backend/issues/632)) ([36ccab1](https://github.com/kubeet-labs/ambitwin-backend/commit/36ccab170ba702bf96ff30df624720c65dd77be0))
* frontend restyling + sensors ([#429](https://github.com/kubeet-labs/ambitwin-backend/issues/429)) ([69330ce](https://github.com/kubeet-labs/ambitwin-backend/commit/69330cebc6ed857c5ec570ead7ba217d2c2c0352))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* router simulator ([#440](https://github.com/kubeet-labs/ambitwin-backend/issues/440)) ([877bfe0](https://github.com/kubeet-labs/ambitwin-backend/commit/877bfe04a6581d29048ab02c812f2ae4fd375e7b))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* **agent:** publish agent-db on 5435 so the dev stack can start ([#416](https://github.com/kubeet-labs/ambitwin-backend/issues/416)) ([e3b353c](https://github.com/kubeet-labs/ambitwin-backend/commit/e3b353c24efac882bbe0190da3685b1b29b602e2))
* **agent:** run the docs ingester on Python ([#467](https://github.com/kubeet-labs/ambitwin-backend/issues/467)) ([cb03d38](https://github.com/kubeet-labs/ambitwin-backend/commit/cb03d381d3957032ee88335352a05b5b34d88ae3))
* **ci:** pin Python 3.14 in one file, hold minor bumps ([#483](https://github.com/kubeet-labs/ambitwin-backend/issues/483)) ([527f833](https://github.com/kubeet-labs/ambitwin-backend/commit/527f8332c3d6ed106a4c92ef0fdbba9b066c98be))
* **ci:** re-run contract tests when a shared fixture changes ([#412](https://github.com/kubeet-labs/ambitwin-backend/issues/412)) ([3468681](https://github.com/kubeet-labs/ambitwin-backend/commit/34686816ec9d2a801284ea0e4e3989a9af64fb03))
* claims check ([#487](https://github.com/kubeet-labs/ambitwin-backend/issues/487)) ([cfde65d](https://github.com/kubeet-labs/ambitwin-backend/commit/cfde65dfbcdc2597544c1ba6be45c5491475c527))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))

## [0.6.0](https://github.com/kubeet-labs/ambitwin-backend/compare/agent-v0.5.0...agent-v0.6.0) (2026-12-22)


### Features

* **agent:** ingest the docs from the private docs repo ([#636](https://github.com/kubeet-labs/ambitwin-backend/issues/636)) ([9fa9b77](https://github.com/kubeet-labs/ambitwin-backend/commit/9fa9b77c0520e89928193e1f93550fe861892ae5))
* **ci:** tag every image with the stack version ([#632](https://github.com/kubeet-labs/ambitwin-backend/issues/632)) ([36ccab1](https://github.com/kubeet-labs/ambitwin-backend/commit/36ccab170ba702bf96ff30df624720c65dd77be0))
* frontend restyling + sensors ([#429](https://github.com/kubeet-labs/ambitwin-backend/issues/429)) ([69330ce](https://github.com/kubeet-labs/ambitwin-backend/commit/69330cebc6ed857c5ec570ead7ba217d2c2c0352))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* router simulator ([#440](https://github.com/kubeet-labs/ambitwin-backend/issues/440)) ([877bfe0](https://github.com/kubeet-labs/ambitwin-backend/commit/877bfe04a6581d29048ab02c812f2ae4fd375e7b))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* **agent:** publish agent-db on 5435 so the dev stack can start ([#416](https://github.com/kubeet-labs/ambitwin-backend/issues/416)) ([e3b353c](https://github.com/kubeet-labs/ambitwin-backend/commit/e3b353c24efac882bbe0190da3685b1b29b602e2))
* **agent:** run the docs ingester on Python ([#467](https://github.com/kubeet-labs/ambitwin-backend/issues/467)) ([cb03d38](https://github.com/kubeet-labs/ambitwin-backend/commit/cb03d381d3957032ee88335352a05b5b34d88ae3))
* **ci:** pin Python 3.14 in one file, hold minor bumps ([#483](https://github.com/kubeet-labs/ambitwin-backend/issues/483)) ([527f833](https://github.com/kubeet-labs/ambitwin-backend/commit/527f8332c3d6ed106a4c92ef0fdbba9b066c98be))
* **ci:** re-run contract tests when a shared fixture changes ([#412](https://github.com/kubeet-labs/ambitwin-backend/issues/412)) ([3468681](https://github.com/kubeet-labs/ambitwin-backend/commit/34686816ec9d2a801284ea0e4e3989a9af64fb03))
* claims check ([#487](https://github.com/kubeet-labs/ambitwin-backend/issues/487)) ([cfde65d](https://github.com/kubeet-labs/ambitwin-backend/commit/cfde65dfbcdc2597544c1ba6be45c5491475c527))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))


### Documentation

* fix paths and facts that drifted from the code ([#471](https://github.com/kubeet-labs/ambitwin-backend/issues/471)) ([ea83c81](https://github.com/kubeet-labs/ambitwin-backend/commit/ea83c81ad5455a69621154c902e5700037f71977))
* reshape the guide, add api specs and per-file coverage ([#500](https://github.com/kubeet-labs/ambitwin-backend/issues/500)) ([d8ab55f](https://github.com/kubeet-labs/ambitwin-backend/commit/d8ab55ffcc1e4b43b82fcba42d8e12502c3e10ad))
* style and refactor ([#385](https://github.com/kubeet-labs/ambitwin-backend/issues/385)) ([0fce952](https://github.com/kubeet-labs/ambitwin-backend/commit/0fce952d5f86ec5ed9f8d097a82712b0ba5230c3))

## [0.5.0](https://github.com/kubeet-labs/ambitwin-backend/compare/agent-v0.4.0...agent-v0.5.0) (2026-12-22)


### Features

* **agent:** ingest the docs from the private docs repo ([#636](https://github.com/kubeet-labs/ambitwin-backend/issues/636)) ([9fa9b77](https://github.com/kubeet-labs/ambitwin-backend/commit/9fa9b77c0520e89928193e1f93550fe861892ae5))
* **ci:** tag every image with the stack version ([#632](https://github.com/kubeet-labs/ambitwin-backend/issues/632)) ([36ccab1](https://github.com/kubeet-labs/ambitwin-backend/commit/36ccab170ba702bf96ff30df624720c65dd77be0))
* frontend restyling + sensors ([#429](https://github.com/kubeet-labs/ambitwin-backend/issues/429)) ([69330ce](https://github.com/kubeet-labs/ambitwin-backend/commit/69330cebc6ed857c5ec570ead7ba217d2c2c0352))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* router simulator ([#440](https://github.com/kubeet-labs/ambitwin-backend/issues/440)) ([877bfe0](https://github.com/kubeet-labs/ambitwin-backend/commit/877bfe04a6581d29048ab02c812f2ae4fd375e7b))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* **agent:** publish agent-db on 5435 so the dev stack can start ([#416](https://github.com/kubeet-labs/ambitwin-backend/issues/416)) ([e3b353c](https://github.com/kubeet-labs/ambitwin-backend/commit/e3b353c24efac882bbe0190da3685b1b29b602e2))
* **agent:** run the docs ingester on Python ([#467](https://github.com/kubeet-labs/ambitwin-backend/issues/467)) ([cb03d38](https://github.com/kubeet-labs/ambitwin-backend/commit/cb03d381d3957032ee88335352a05b5b34d88ae3))
* **ci:** pin Python 3.14 in one file, hold minor bumps ([#483](https://github.com/kubeet-labs/ambitwin-backend/issues/483)) ([527f833](https://github.com/kubeet-labs/ambitwin-backend/commit/527f8332c3d6ed106a4c92ef0fdbba9b066c98be))
* **ci:** re-run contract tests when a shared fixture changes ([#412](https://github.com/kubeet-labs/ambitwin-backend/issues/412)) ([3468681](https://github.com/kubeet-labs/ambitwin-backend/commit/34686816ec9d2a801284ea0e4e3989a9af64fb03))
* claims check ([#487](https://github.com/kubeet-labs/ambitwin-backend/issues/487)) ([cfde65d](https://github.com/kubeet-labs/ambitwin-backend/commit/cfde65dfbcdc2597544c1ba6be45c5491475c527))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))


### Documentation

* fix paths and facts that drifted from the code ([#471](https://github.com/kubeet-labs/ambitwin-backend/issues/471)) ([ea83c81](https://github.com/kubeet-labs/ambitwin-backend/commit/ea83c81ad5455a69621154c902e5700037f71977))
* reshape the guide, add api specs and per-file coverage ([#500](https://github.com/kubeet-labs/ambitwin-backend/issues/500)) ([d8ab55f](https://github.com/kubeet-labs/ambitwin-backend/commit/d8ab55ffcc1e4b43b82fcba42d8e12502c3e10ad))
* style and refactor ([#385](https://github.com/kubeet-labs/ambitwin-backend/issues/385)) ([0fce952](https://github.com/kubeet-labs/ambitwin-backend/commit/0fce952d5f86ec5ed9f8d097a82712b0ba5230c3))

## [0.4.0](https://github.com/kubeet-labs/ambitwin-backend/compare/agent-v0.3.0...agent-v0.4.0) (2026-12-20)


### Features

* **ci:** tag every image with the stack version ([#632](https://github.com/kubeet-labs/ambitwin-backend/issues/632)) ([36ccab1](https://github.com/kubeet-labs/ambitwin-backend/commit/36ccab170ba702bf96ff30df624720c65dd77be0))
* frontend restyling + sensors ([#429](https://github.com/kubeet-labs/ambitwin-backend/issues/429)) ([69330ce](https://github.com/kubeet-labs/ambitwin-backend/commit/69330cebc6ed857c5ec570ead7ba217d2c2c0352))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* router simulator ([#440](https://github.com/kubeet-labs/ambitwin-backend/issues/440)) ([877bfe0](https://github.com/kubeet-labs/ambitwin-backend/commit/877bfe04a6581d29048ab02c812f2ae4fd375e7b))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* **agent:** publish agent-db on 5435 so the dev stack can start ([#416](https://github.com/kubeet-labs/ambitwin-backend/issues/416)) ([e3b353c](https://github.com/kubeet-labs/ambitwin-backend/commit/e3b353c24efac882bbe0190da3685b1b29b602e2))
* **agent:** run the docs ingester on Python ([#467](https://github.com/kubeet-labs/ambitwin-backend/issues/467)) ([cb03d38](https://github.com/kubeet-labs/ambitwin-backend/commit/cb03d381d3957032ee88335352a05b5b34d88ae3))
* **ci:** pin Python 3.14 in one file, hold minor bumps ([#483](https://github.com/kubeet-labs/ambitwin-backend/issues/483)) ([527f833](https://github.com/kubeet-labs/ambitwin-backend/commit/527f8332c3d6ed106a4c92ef0fdbba9b066c98be))
* **ci:** re-run contract tests when a shared fixture changes ([#412](https://github.com/kubeet-labs/ambitwin-backend/issues/412)) ([3468681](https://github.com/kubeet-labs/ambitwin-backend/commit/34686816ec9d2a801284ea0e4e3989a9af64fb03))
* claims check ([#487](https://github.com/kubeet-labs/ambitwin-backend/issues/487)) ([cfde65d](https://github.com/kubeet-labs/ambitwin-backend/commit/cfde65dfbcdc2597544c1ba6be45c5491475c527))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))


### Documentation

* fix paths and facts that drifted from the code ([#471](https://github.com/kubeet-labs/ambitwin-backend/issues/471)) ([ea83c81](https://github.com/kubeet-labs/ambitwin-backend/commit/ea83c81ad5455a69621154c902e5700037f71977))
* reshape the guide, add api specs and per-file coverage ([#500](https://github.com/kubeet-labs/ambitwin-backend/issues/500)) ([d8ab55f](https://github.com/kubeet-labs/ambitwin-backend/commit/d8ab55ffcc1e4b43b82fcba42d8e12502c3e10ad))
* style and refactor ([#385](https://github.com/kubeet-labs/ambitwin-backend/issues/385)) ([0fce952](https://github.com/kubeet-labs/ambitwin-backend/commit/0fce952d5f86ec5ed9f8d097a82712b0ba5230c3))

## [0.3.0](https://github.com/kubeet-labs/ambitwin-backend/compare/agent-v0.2.0...agent-v0.3.0) (2026-12-20)


### Features

* frontend restyling + sensors ([#429](https://github.com/kubeet-labs/ambitwin-backend/issues/429)) ([69330ce](https://github.com/kubeet-labs/ambitwin-backend/commit/69330cebc6ed857c5ec570ead7ba217d2c2c0352))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* router simulator ([#440](https://github.com/kubeet-labs/ambitwin-backend/issues/440)) ([877bfe0](https://github.com/kubeet-labs/ambitwin-backend/commit/877bfe04a6581d29048ab02c812f2ae4fd375e7b))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* **agent:** publish agent-db on 5435 so the dev stack can start ([#416](https://github.com/kubeet-labs/ambitwin-backend/issues/416)) ([e3b353c](https://github.com/kubeet-labs/ambitwin-backend/commit/e3b353c24efac882bbe0190da3685b1b29b602e2))
* **agent:** run the docs ingester on Python ([#467](https://github.com/kubeet-labs/ambitwin-backend/issues/467)) ([cb03d38](https://github.com/kubeet-labs/ambitwin-backend/commit/cb03d381d3957032ee88335352a05b5b34d88ae3))
* **ci:** pin Python 3.14 in one file, hold minor bumps ([#483](https://github.com/kubeet-labs/ambitwin-backend/issues/483)) ([527f833](https://github.com/kubeet-labs/ambitwin-backend/commit/527f8332c3d6ed106a4c92ef0fdbba9b066c98be))
* **ci:** re-run contract tests when a shared fixture changes ([#412](https://github.com/kubeet-labs/ambitwin-backend/issues/412)) ([3468681](https://github.com/kubeet-labs/ambitwin-backend/commit/34686816ec9d2a801284ea0e4e3989a9af64fb03))
* claims check ([#487](https://github.com/kubeet-labs/ambitwin-backend/issues/487)) ([cfde65d](https://github.com/kubeet-labs/ambitwin-backend/commit/cfde65dfbcdc2597544c1ba6be45c5491475c527))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))


### Documentation

* fix paths and facts that drifted from the code ([#471](https://github.com/kubeet-labs/ambitwin-backend/issues/471)) ([ea83c81](https://github.com/kubeet-labs/ambitwin-backend/commit/ea83c81ad5455a69621154c902e5700037f71977))
* reshape the guide, add api specs and per-file coverage ([#500](https://github.com/kubeet-labs/ambitwin-backend/issues/500)) ([d8ab55f](https://github.com/kubeet-labs/ambitwin-backend/commit/d8ab55ffcc1e4b43b82fcba42d8e12502c3e10ad))
* style and refactor ([#385](https://github.com/kubeet-labs/ambitwin-backend/issues/385)) ([0fce952](https://github.com/kubeet-labs/ambitwin-backend/commit/0fce952d5f86ec5ed9f8d097a82712b0ba5230c3))

## [0.2.0](https://github.com/kubeet-labs/ambitwin-backend/compare/agent-v0.1.0...agent-v0.2.0) (2026-12-19)


### Features

* frontend restyling + sensors ([#429](https://github.com/kubeet-labs/ambitwin-backend/issues/429)) ([69330ce](https://github.com/kubeet-labs/ambitwin-backend/commit/69330cebc6ed857c5ec570ead7ba217d2c2c0352))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* router simulator ([#440](https://github.com/kubeet-labs/ambitwin-backend/issues/440)) ([877bfe0](https://github.com/kubeet-labs/ambitwin-backend/commit/877bfe04a6581d29048ab02c812f2ae4fd375e7b))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* **agent:** publish agent-db on 5435 so the dev stack can start ([#416](https://github.com/kubeet-labs/ambitwin-backend/issues/416)) ([e3b353c](https://github.com/kubeet-labs/ambitwin-backend/commit/e3b353c24efac882bbe0190da3685b1b29b602e2))
* **agent:** run the docs ingester on Python ([#467](https://github.com/kubeet-labs/ambitwin-backend/issues/467)) ([cb03d38](https://github.com/kubeet-labs/ambitwin-backend/commit/cb03d381d3957032ee88335352a05b5b34d88ae3))
* **ci:** pin Python 3.14 in one file, hold minor bumps ([#483](https://github.com/kubeet-labs/ambitwin-backend/issues/483)) ([527f833](https://github.com/kubeet-labs/ambitwin-backend/commit/527f8332c3d6ed106a4c92ef0fdbba9b066c98be))
* **ci:** re-run contract tests when a shared fixture changes ([#412](https://github.com/kubeet-labs/ambitwin-backend/issues/412)) ([3468681](https://github.com/kubeet-labs/ambitwin-backend/commit/34686816ec9d2a801284ea0e4e3989a9af64fb03))
* claims check ([#487](https://github.com/kubeet-labs/ambitwin-backend/issues/487)) ([cfde65d](https://github.com/kubeet-labs/ambitwin-backend/commit/cfde65dfbcdc2597544c1ba6be45c5491475c527))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))


### Documentation

* fix paths and facts that drifted from the code ([#471](https://github.com/kubeet-labs/ambitwin-backend/issues/471)) ([ea83c81](https://github.com/kubeet-labs/ambitwin-backend/commit/ea83c81ad5455a69621154c902e5700037f71977))
* reshape the guide, add api specs and per-file coverage ([#500](https://github.com/kubeet-labs/ambitwin-backend/issues/500)) ([d8ab55f](https://github.com/kubeet-labs/ambitwin-backend/commit/d8ab55ffcc1e4b43b82fcba42d8e12502c3e10ad))
* style and refactor ([#385](https://github.com/kubeet-labs/ambitwin-backend/issues/385)) ([0fce952](https://github.com/kubeet-labs/ambitwin-backend/commit/0fce952d5f86ec5ed9f8d097a82712b0ba5230c3))
