# Changelog

## [0.6.2-alpha](https://github.com/kubeet-labs/ambitwin-backend/compare/registry-v0.6.1-alpha...registry-v0.6.2-alpha) (2026-12-23)


### Bug Fixes

* start the stack and register users on a clean clone ([#672](https://github.com/kubeet-labs/ambitwin-backend/issues/672)) ([daa34ea](https://github.com/kubeet-labs/ambitwin-backend/commit/daa34ea113cfad7beb3afdb5fe3e32cedab29ab1))

## [0.6.1-alpha](https://github.com/kubeet-labs/ambitwin-backend/compare/registry-v0.6.0-alpha...registry-v0.6.1-alpha) (2026-12-22)


### Features

* **ci:** tag every image with the stack version ([#632](https://github.com/kubeet-labs/ambitwin-backend/issues/632)) ([36ccab1](https://github.com/kubeet-labs/ambitwin-backend/commit/36ccab170ba702bf96ff30df624720c65dd77be0))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **deps:** update module github.com/go-chi/chi/v5 to v5.3.2 ([#392](https://github.com/kubeet-labs/ambitwin-backend/issues/392)) ([38b921d](https://github.com/kubeet-labs/ambitwin-backend/commit/38b921d170ed24e67f8d7e302f54e85d004d921e))
* **deps:** update module github.com/go-chi/chi/v5 to v5.5.0 ([#625](https://github.com/kubeet-labs/ambitwin-backend/issues/625)) ([781a997](https://github.com/kubeet-labs/ambitwin-backend/commit/781a99718e486ef282e58f78847dfa6bf16dd9a9))
* **deps:** update module github.com/golang-migrate/migrate/v4 to v4.20.1 ([#627](https://github.com/kubeet-labs/ambitwin-backend/issues/627)) ([138aa3f](https://github.com/kubeet-labs/ambitwin-backend/commit/138aa3fc744c0c03de5439720799c33e0f1bd58a))
* **deps:** update module github.com/jackc/pgx/v5 to v5.13.0 ([#646](https://github.com/kubeet-labs/ambitwin-backend/issues/646)) ([4ad61d2](https://github.com/kubeet-labs/ambitwin-backend/commit/4ad61d2ee43b321c45fd895b214cf42602813991))
* **deps:** update module github.com/testcontainers/testcontainers-go/modules/postgres to v0.45.0 ([#648](https://github.com/kubeet-labs/ambitwin-backend/issues/648)) ([f3e84a3](https://github.com/kubeet-labs/ambitwin-backend/commit/f3e84a3cfa4d00a8ca62496b9409101d0f026ee0))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* make the telemetry and registry dev healthchecks pass ([#432](https://github.com/kubeet-labs/ambitwin-backend/issues/432)) ([970283b](https://github.com/kubeet-labs/ambitwin-backend/commit/970283bfd49fd555566c7b8124a16f241fcc2684))

## [0.6.0](https://github.com/kubeet-labs/ambitwin-backend/compare/registry-v0.5.0...registry-v0.6.0) (2026-12-22)


### Features

* **ci:** tag every image with the stack version ([#632](https://github.com/kubeet-labs/ambitwin-backend/issues/632)) ([36ccab1](https://github.com/kubeet-labs/ambitwin-backend/commit/36ccab170ba702bf96ff30df624720c65dd77be0))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **deps:** update module github.com/go-chi/chi/v5 to v5.3.2 ([#392](https://github.com/kubeet-labs/ambitwin-backend/issues/392)) ([38b921d](https://github.com/kubeet-labs/ambitwin-backend/commit/38b921d170ed24e67f8d7e302f54e85d004d921e))
* **deps:** update module github.com/go-chi/chi/v5 to v5.5.0 ([#625](https://github.com/kubeet-labs/ambitwin-backend/issues/625)) ([781a997](https://github.com/kubeet-labs/ambitwin-backend/commit/781a99718e486ef282e58f78847dfa6bf16dd9a9))
* **deps:** update module github.com/golang-migrate/migrate/v4 to v4.20.1 ([#627](https://github.com/kubeet-labs/ambitwin-backend/issues/627)) ([138aa3f](https://github.com/kubeet-labs/ambitwin-backend/commit/138aa3fc744c0c03de5439720799c33e0f1bd58a))
* **deps:** update module github.com/jackc/pgx/v5 to v5.13.0 ([#646](https://github.com/kubeet-labs/ambitwin-backend/issues/646)) ([4ad61d2](https://github.com/kubeet-labs/ambitwin-backend/commit/4ad61d2ee43b321c45fd895b214cf42602813991))
* **deps:** update module github.com/testcontainers/testcontainers-go/modules/postgres to v0.45.0 ([#648](https://github.com/kubeet-labs/ambitwin-backend/issues/648)) ([f3e84a3](https://github.com/kubeet-labs/ambitwin-backend/commit/f3e84a3cfa4d00a8ca62496b9409101d0f026ee0))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* make the telemetry and registry dev healthchecks pass ([#432](https://github.com/kubeet-labs/ambitwin-backend/issues/432)) ([970283b](https://github.com/kubeet-labs/ambitwin-backend/commit/970283bfd49fd555566c7b8124a16f241fcc2684))

## [0.5.0](https://github.com/kubeet-labs/ambitwin-backend/compare/registry-v0.4.0...registry-v0.5.0) (2026-12-22)


### Features

* **ci:** tag every image with the stack version ([#632](https://github.com/kubeet-labs/ambitwin-backend/issues/632)) ([36ccab1](https://github.com/kubeet-labs/ambitwin-backend/commit/36ccab170ba702bf96ff30df624720c65dd77be0))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **deps:** update module github.com/go-chi/chi/v5 to v5.3.2 ([#392](https://github.com/kubeet-labs/ambitwin-backend/issues/392)) ([38b921d](https://github.com/kubeet-labs/ambitwin-backend/commit/38b921d170ed24e67f8d7e302f54e85d004d921e))
* **deps:** update module github.com/go-chi/chi/v5 to v5.5.0 ([#625](https://github.com/kubeet-labs/ambitwin-backend/issues/625)) ([781a997](https://github.com/kubeet-labs/ambitwin-backend/commit/781a99718e486ef282e58f78847dfa6bf16dd9a9))
* **deps:** update module github.com/golang-migrate/migrate/v4 to v4.20.1 ([#627](https://github.com/kubeet-labs/ambitwin-backend/issues/627)) ([138aa3f](https://github.com/kubeet-labs/ambitwin-backend/commit/138aa3fc744c0c03de5439720799c33e0f1bd58a))
* **deps:** update module github.com/jackc/pgx/v5 to v5.13.0 ([#646](https://github.com/kubeet-labs/ambitwin-backend/issues/646)) ([4ad61d2](https://github.com/kubeet-labs/ambitwin-backend/commit/4ad61d2ee43b321c45fd895b214cf42602813991))
* **deps:** update module github.com/testcontainers/testcontainers-go/modules/postgres to v0.45.0 ([#648](https://github.com/kubeet-labs/ambitwin-backend/issues/648)) ([f3e84a3](https://github.com/kubeet-labs/ambitwin-backend/commit/f3e84a3cfa4d00a8ca62496b9409101d0f026ee0))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* make the telemetry and registry dev healthchecks pass ([#432](https://github.com/kubeet-labs/ambitwin-backend/issues/432)) ([970283b](https://github.com/kubeet-labs/ambitwin-backend/commit/970283bfd49fd555566c7b8124a16f241fcc2684))

## [0.4.0](https://github.com/kubeet-labs/ambitwin-backend/compare/registry-v0.3.0...registry-v0.4.0) (2026-12-20)


### Features

* **ci:** tag every image with the stack version ([#632](https://github.com/kubeet-labs/ambitwin-backend/issues/632)) ([36ccab1](https://github.com/kubeet-labs/ambitwin-backend/commit/36ccab170ba702bf96ff30df624720c65dd77be0))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **deps:** update module github.com/go-chi/chi/v5 to v5.3.2 ([#392](https://github.com/kubeet-labs/ambitwin-backend/issues/392)) ([38b921d](https://github.com/kubeet-labs/ambitwin-backend/commit/38b921d170ed24e67f8d7e302f54e85d004d921e))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* make the telemetry and registry dev healthchecks pass ([#432](https://github.com/kubeet-labs/ambitwin-backend/issues/432)) ([970283b](https://github.com/kubeet-labs/ambitwin-backend/commit/970283bfd49fd555566c7b8124a16f241fcc2684))

## [0.3.0](https://github.com/kubeet-labs/ambitwin-backend/compare/registry-v0.2.0...registry-v0.3.0) (2026-12-20)


### Features

* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **deps:** update module github.com/go-chi/chi/v5 to v5.3.2 ([#392](https://github.com/kubeet-labs/ambitwin-backend/issues/392)) ([38b921d](https://github.com/kubeet-labs/ambitwin-backend/commit/38b921d170ed24e67f8d7e302f54e85d004d921e))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* make the telemetry and registry dev healthchecks pass ([#432](https://github.com/kubeet-labs/ambitwin-backend/issues/432)) ([970283b](https://github.com/kubeet-labs/ambitwin-backend/commit/970283bfd49fd555566c7b8124a16f241fcc2684))

## [0.2.0](https://github.com/kubeet-labs/ambitwin-backend/compare/registry-v0.1.0...registry-v0.2.0) (2026-12-19)


### Features

* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **deps:** update module github.com/go-chi/chi/v5 to v5.3.2 ([#392](https://github.com/kubeet-labs/ambitwin-backend/issues/392)) ([38b921d](https://github.com/kubeet-labs/ambitwin-backend/commit/38b921d170ed24e67f8d7e302f54e85d004d921e))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* make the telemetry and registry dev healthchecks pass ([#432](https://github.com/kubeet-labs/ambitwin-backend/issues/432)) ([970283b](https://github.com/kubeet-labs/ambitwin-backend/commit/970283bfd49fd555566c7b8124a16f241fcc2684))
