# Changelog

## [0.4.1-alpha](https://github.com/kubeet-labs/ambitwin-backend/compare/v0.4.0-alpha...v0.4.1-alpha) (2026-12-23)


### Bug Fixes

* start the stack and register users on a clean clone ([#672](https://github.com/kubeet-labs/ambitwin-backend/issues/672)) ([daa34ea](https://github.com/kubeet-labs/ambitwin-backend/commit/daa34ea113cfad7beb3afdb5fe3e32cedab29ab1))

## [0.4.0-alpha](https://github.com/kubeet-labs/ambitwin-backend/compare/v0.3.5-alpha...v0.4.0-alpha) (2026-12-23)


### ⚠ BREAKING CHANGES

* **telemetry:** count Wi-Fi phones per router and area ([#669](https://github.com/kubeet-labs/ambitwin-backend/issues/669))
* remove per-phone Wi-Fi tracking ([#668](https://github.com/kubeet-labs/ambitwin-backend/issues/668))

### Features

* **telemetry:** count Wi-Fi phones per router and area ([#669](https://github.com/kubeet-labs/ambitwin-backend/issues/669)) ([6cf240e](https://github.com/kubeet-labs/ambitwin-backend/commit/6cf240e9cf21e2519ef2fd356a831bb20ef4c4c6))


### Code Refactoring

* remove per-phone Wi-Fi tracking ([#668](https://github.com/kubeet-labs/ambitwin-backend/issues/668)) ([b48e031](https://github.com/kubeet-labs/ambitwin-backend/commit/b48e031ec04a90df27c519bc321cb574d5294ad3))

## [0.3.5-alpha](https://github.com/kubeet-labs/ambitwin-backend/compare/v0.3.4-alpha...v0.3.5-alpha) (2026-12-22)


### Features

* **agent:** ingest the docs from the private docs repo ([#636](https://github.com/kubeet-labs/ambitwin-backend/issues/636)) ([9fa9b77](https://github.com/kubeet-labs/ambitwin-backend/commit/9fa9b77c0520e89928193e1f93550fe861892ae5))
* **frontend:** read contracts from a synced copy ([#634](https://github.com/kubeet-labs/ambitwin-backend/issues/634)) ([7ba310a](https://github.com/kubeet-labs/ambitwin-backend/commit/7ba310ad3dadfe71213258685b7b0c799434d058))


### Bug Fixes

* **deps:** update auth-middleware ([#621](https://github.com/kubeet-labs/ambitwin-backend/issues/621)) ([c80b527](https://github.com/kubeet-labs/ambitwin-backend/commit/c80b5270c62fa57a6a9a7dd3d253edada90ff577))
* **deps:** update dependency dotenv to v18 ([#657](https://github.com/kubeet-labs/ambitwin-backend/issues/657)) ([5fd14f9](https://github.com/kubeet-labs/ambitwin-backend/commit/5fd14f99acf4ad6b0d5b8586d78d32046642d26e))
* **deps:** update module github.com/cedar-policy/cedar-go to v1.9.4 ([#623](https://github.com/kubeet-labs/ambitwin-backend/issues/623)) ([ff22baf](https://github.com/kubeet-labs/ambitwin-backend/commit/ff22baf8e3bc89675df1bf634c22e6af540c536d))
* **deps:** update module github.com/coreos/go-oidc/v3 to v3.22.0 ([#624](https://github.com/kubeet-labs/ambitwin-backend/issues/624)) ([7a62fee](https://github.com/kubeet-labs/ambitwin-backend/commit/7a62fee5061e4552124210e205824d07d19078fd))
* **deps:** update module github.com/go-chi/chi/v5 to v5.5.0 ([#625](https://github.com/kubeet-labs/ambitwin-backend/issues/625)) ([781a997](https://github.com/kubeet-labs/ambitwin-backend/commit/781a99718e486ef282e58f78847dfa6bf16dd9a9))
* **deps:** update module github.com/golang-jwt/jwt/v5 to v5.4.0 ([#626](https://github.com/kubeet-labs/ambitwin-backend/issues/626)) ([da87ca2](https://github.com/kubeet-labs/ambitwin-backend/commit/da87ca2b5790dee2e793b39b18bff2644a5f5aa3))
* **deps:** update module github.com/golang-migrate/migrate/v4 to v4.20.1 ([#627](https://github.com/kubeet-labs/ambitwin-backend/issues/627)) ([138aa3f](https://github.com/kubeet-labs/ambitwin-backend/commit/138aa3fc744c0c03de5439720799c33e0f1bd58a))
* **deps:** update module github.com/jackc/pgx/v5 to v5.13.0 ([#646](https://github.com/kubeet-labs/ambitwin-backend/issues/646)) ([4ad61d2](https://github.com/kubeet-labs/ambitwin-backend/commit/4ad61d2ee43b321c45fd895b214cf42602813991))
* **deps:** update module github.com/micahparks/jwkset to v0.13.0 ([#647](https://github.com/kubeet-labs/ambitwin-backend/issues/647)) ([0f5de02](https://github.com/kubeet-labs/ambitwin-backend/commit/0f5de02187678b5602a4c0cc1ff80cd89e05d472))
* **deps:** update module github.com/testcontainers/testcontainers-go/modules/postgres to v0.45.0 ([#648](https://github.com/kubeet-labs/ambitwin-backend/issues/648)) ([f3e84a3](https://github.com/kubeet-labs/ambitwin-backend/commit/f3e84a3cfa4d00a8ca62496b9409101d0f026ee0))
* **deps:** update rust crate base64 to 0.23 ([#649](https://github.com/kubeet-labs/ambitwin-backend/issues/649)) ([624629f](https://github.com/kubeet-labs/ambitwin-backend/commit/624629f04de8c0b192cd6a55b78cd1335f71e382))
* **deps:** update socket ([#618](https://github.com/kubeet-labs/ambitwin-backend/issues/618)) ([6965552](https://github.com/kubeet-labs/ambitwin-backend/commit/6965552c443b3feb83d707ba96da97d49424f756))
* drop the frontend build output committed by mistake ([#659](https://github.com/kubeet-labs/ambitwin-backend/issues/659)) ([8e80d23](https://github.com/kubeet-labs/ambitwin-backend/commit/8e80d23037d62654cb072fe95251d0e9e68e7426))
* drop the frontend test output committed by mistake ([#660](https://github.com/kubeet-labs/ambitwin-backend/issues/660)) ([d0b21e6](https://github.com/kubeet-labs/ambitwin-backend/commit/d0b21e6bcf097428867b9bf9cd5757d1841b07aa))
* **gateway:** let release images read the dev signing key ([#662](https://github.com/kubeet-labs/ambitwin-backend/issues/662)) ([30ae37e](https://github.com/kubeet-labs/ambitwin-backend/commit/30ae37ecbbe09532a79a091ca7ca7fe8d9b34e57))

## [0.3.4-alpha](https://github.com/kubeet-labs/ambitwin-backend/compare/v0.3.3-alpha...v0.3.4-alpha) (2026-12-20)


### Features

* **ci:** tag every image with the stack version ([#632](https://github.com/kubeet-labs/ambitwin-backend/issues/632)) ([36ccab1](https://github.com/kubeet-labs/ambitwin-backend/commit/36ccab170ba702bf96ff30df624720c65dd77be0))

## [0.3.3-alpha](https://github.com/kubeet-labs/ambitwin-backend/compare/v0.3.2-alpha...v0.3.3-alpha) (2026-12-20)


### Features

* **ci:** release schemas as its own versioned component ([#630](https://github.com/kubeet-labs/ambitwin-backend/issues/630)) ([58ce5eb](https://github.com/kubeet-labs/ambitwin-backend/commit/58ce5ebc3255ff454ce56bdbc7e15c2158c4704e))

## [0.3.2-alpha](https://github.com/kubeet-labs/ambitwin-backend/compare/v0.3.1-alpha...v0.3.2-alpha) (2026-12-19)


### Features

* building lookup cache ([#370](https://github.com/kubeet-labs/ambitwin-backend/issues/370)) ([ec28a6a](https://github.com/kubeet-labs/ambitwin-backend/commit/ec28a6af21da2d27ecd6672efbcee9d63638ec49))
* **chat:** pin the REST conversation shapes in a shared fixture ([#413](https://github.com/kubeet-labs/ambitwin-backend/issues/413)) ([d2b3460](https://github.com/kubeet-labs/ambitwin-backend/commit/d2b3460a40971de9ff8ca897108a51a1c96c7fa9))
* **dashboard:** let editors choose a building's cards ([#542](https://github.com/kubeet-labs/ambitwin-backend/issues/542)) ([e35402e](https://github.com/kubeet-labs/ambitwin-backend/commit/e35402ea42927c15524d4a6d9c81f07100dfae0a))
* device UI dashboard tracking ([#465](https://github.com/kubeet-labs/ambitwin-backend/issues/465)) ([acdf9d3](https://github.com/kubeet-labs/ambitwin-backend/commit/acdf9d39cdcb1fadc99aa99d35c27e5279ca8203))
* floor plans building creation ([#390](https://github.com/kubeet-labs/ambitwin-backend/issues/390)) ([7166581](https://github.com/kubeet-labs/ambitwin-backend/commit/716658189acfc78975d7e8f6243edc9311b7f0c7))
* frontend restyling + sensors ([#429](https://github.com/kubeet-labs/ambitwin-backend/issues/429)) ([69330ce](https://github.com/kubeet-labs/ambitwin-backend/commit/69330cebc6ed857c5ec570ead7ba217d2c2c0352))
* **frontend:** show live devices on the digital twin ([#496](https://github.com/kubeet-labs/ambitwin-backend/issues/496)) ([84dbe42](https://github.com/kubeet-labs/ambitwin-backend/commit/84dbe4279ce4f0e1a0774d346cdff5a5fe1db7a5))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* intra service communication enhance ([#372](https://github.com/kubeet-labs/ambitwin-backend/issues/372)) ([1d23e90](https://github.com/kubeet-labs/ambitwin-backend/commit/1d23e90c218da10d6755256ed468950e1b24b297))
* live WiFi device positions in the dashboard ([#494](https://github.com/kubeet-labs/ambitwin-backend/issues/494)) ([ef0f775](https://github.com/kubeet-labs/ambitwin-backend/commit/ef0f7754cd7951c5df19d9656ed669d2a9ef6918))
* move alerts on kafka ([#367](https://github.com/kubeet-labs/ambitwin-backend/issues/367)) ([6370803](https://github.com/kubeet-labs/ambitwin-backend/commit/637080305ac3d68b6a823690767511329959c9c6))
* remove building edit feature ([#384](https://github.com/kubeet-labs/ambitwin-backend/issues/384)) ([2433d71](https://github.com/kubeet-labs/ambitwin-backend/commit/2433d7114c9dee8c4b6a21d626bb6abbd729a926))
* router simulator ([#440](https://github.com/kubeet-labs/ambitwin-backend/issues/440)) ([877bfe0](https://github.com/kubeet-labs/ambitwin-backend/commit/877bfe04a6581d29048ab02c812f2ae4fd375e7b))
* **telemetry:** batch ingestion per building tick, signed and validated ([#380](https://github.com/kubeet-labs/ambitwin-backend/issues/380)) ([8aa90fd](https://github.com/kubeet-labs/ambitwin-backend/commit/8aa90fdafda514e7993f614791a1ab8ef2a04d72))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* add redis need in the telemetry CI ([#363](https://github.com/kubeet-labs/ambitwin-backend/issues/363)) ([bba9500](https://github.com/kubeet-labs/ambitwin-backend/commit/bba95009e15c664caa3c2012bf7379efa2d7e4c9))
* **agent:** publish agent-db on 5435 so the dev stack can start ([#416](https://github.com/kubeet-labs/ambitwin-backend/issues/416)) ([e3b353c](https://github.com/kubeet-labs/ambitwin-backend/commit/e3b353c24efac882bbe0190da3685b1b29b602e2))
* **agent:** run the docs ingester on Python ([#467](https://github.com/kubeet-labs/ambitwin-backend/issues/467)) ([cb03d38](https://github.com/kubeet-labs/ambitwin-backend/commit/cb03d381d3957032ee88335352a05b5b34d88ae3))
* alert preferences ([#415](https://github.com/kubeet-labs/ambitwin-backend/issues/415)) ([f0bcec9](https://github.com/kubeet-labs/ambitwin-backend/commit/f0bcec9d69079613b63b8f94732bc7626a2e60c1))
* building subscription path ([#364](https://github.com/kubeet-labs/ambitwin-backend/issues/364)) ([6c83e71](https://github.com/kubeet-labs/ambitwin-backend/commit/6c83e715fcd7b38f54de9d701b48f632e5308f79))
* ci concurrency and version mismatch ([#373](https://github.com/kubeet-labs/ambitwin-backend/issues/373)) ([2bf9a5f](https://github.com/kubeet-labs/ambitwin-backend/commit/2bf9a5f303faf40ac53bb6e6c6d64aaf2788d19b))
* ci coverage ([#369](https://github.com/kubeet-labs/ambitwin-backend/issues/369)) ([def2741](https://github.com/kubeet-labs/ambitwin-backend/commit/def2741f952ea3db8d6fd09689e518e9fb01a679))
* ci image push ([#338](https://github.com/kubeet-labs/ambitwin-backend/issues/338)) ([e2338dc](https://github.com/kubeet-labs/ambitwin-backend/commit/e2338dcd453677af34c8602b639ecce687446e06))
* **ci:** build tenancy and claims-gateway again, filter CI by depends_on ([#501](https://github.com/kubeet-labs/ambitwin-backend/issues/501)) ([e486c55](https://github.com/kubeet-labs/ambitwin-backend/commit/e486c55050b8c1fdeda8f2ca4a79d46efa519410))
* **ci:** bump agent uv.lock in the release PR ([#628](https://github.com/kubeet-labs/ambitwin-backend/issues/628)) ([44a72b9](https://github.com/kubeet-labs/ambitwin-backend/commit/44a72b9a1eef1d542cdf394c1fecfcb9499fed20))
* **ci:** pin Python 3.14 in one file, hold minor bumps ([#483](https://github.com/kubeet-labs/ambitwin-backend/issues/483)) ([527f833](https://github.com/kubeet-labs/ambitwin-backend/commit/527f8332c3d6ed106a4c92ef0fdbba9b066c98be))
* **ci:** re-run contract tests when a shared fixture changes ([#412](https://github.com/kubeet-labs/ambitwin-backend/issues/412)) ([3468681](https://github.com/kubeet-labs/ambitwin-backend/commit/34686816ec9d2a801284ea0e4e3989a9af64fb03))
* **ci:** repair image publishing and the Trivy gate ([#502](https://github.com/kubeet-labs/ambitwin-backend/issues/502)) ([36977d2](https://github.com/kubeet-labs/ambitwin-backend/commit/36977d27af8c4f260316683c7b047334af30ad76))
* **ci:** supply rust-base to registry builds and stop skipping the PR docker leg ([#421](https://github.com/kubeet-labs/ambitwin-backend/issues/421)) ([2ded584](https://github.com/kubeet-labs/ambitwin-backend/commit/2ded584127073c2902b2d63b082f9fd0d6b2a257))
* **ci:** tear down integration stacks when tests fail ([#466](https://github.com/kubeet-labs/ambitwin-backend/issues/466)) ([83f4264](https://github.com/kubeet-labs/ambitwin-backend/commit/83f42645547ba901109d11077e8c17025cb28878))
* claims check ([#487](https://github.com/kubeet-labs/ambitwin-backend/issues/487)) ([cfde65d](https://github.com/kubeet-labs/ambitwin-backend/commit/cfde65dfbcdc2597544c1ba6be45c5491475c527))
* commit registration offsets only after the work is done ([#478](https://github.com/kubeet-labs/ambitwin-backend/issues/478)) ([2328cce](https://github.com/kubeet-labs/ambitwin-backend/commit/2328cce6ede26c65de83b6a827e8e205a5d5375e))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **dashboard:** check access to building preferences ([#543](https://github.com/kubeet-labs/ambitwin-backend/issues/543)) ([5f1cba1](https://github.com/kubeet-labs/ambitwin-backend/commit/5f1cba1977d56e0536a2c92a1b044b11ff6f5246))
* db calls reduced from N to 1 ([#382](https://github.com/kubeet-labs/ambitwin-backend/issues/382)) ([45cd1e1](https://github.com/kubeet-labs/ambitwin-backend/commit/45cd1e1011306a1afe67f0f18f6319c6f6e5e813))
* **deps:** bump serde_json for RUSTSEC-2026-0649 ([#573](https://github.com/kubeet-labs/ambitwin-backend/issues/573)) ([fe66395](https://github.com/kubeet-labs/ambitwin-backend/commit/fe66395edd76e1fe6db8b7494806755ff43dff85))
* **deps:** bump url past RUSTSEC-2026-0592 ([#529](https://github.com/kubeet-labs/ambitwin-backend/issues/529)) ([6fb02dd](https://github.com/kubeet-labs/ambitwin-backend/commit/6fb02dd349a977671b152e25d49d0c20d271a1b4))
* **deps:** update auth-middleware ([#356](https://github.com/kubeet-labs/ambitwin-backend/issues/356)) ([2b5938c](https://github.com/kubeet-labs/ambitwin-backend/commit/2b5938c8470cbf287b3ed6cf01eb782806e6d568))
* **deps:** update auth-middleware ([#499](https://github.com/kubeet-labs/ambitwin-backend/issues/499)) ([6bec1b2](https://github.com/kubeet-labs/ambitwin-backend/commit/6bec1b2dcf66015b581b253a810cfe7c7430b637))
* **deps:** update chat ([#533](https://github.com/kubeet-labs/ambitwin-backend/issues/533)) ([f69e566](https://github.com/kubeet-labs/ambitwin-backend/commit/f69e566ea1e8bfbd600a07e901e4184c86f64add))
* **deps:** update dashboard ([#534](https://github.com/kubeet-labs/ambitwin-backend/issues/534)) ([82e8219](https://github.com/kubeet-labs/ambitwin-backend/commit/82e82193b4fa09865e690b653dec017679176143))
* **deps:** update digital-twin ([#388](https://github.com/kubeet-labs/ambitwin-backend/issues/388)) ([c045156](https://github.com/kubeet-labs/ambitwin-backend/commit/c04515612db7410b18de0addf332ef1cd42ffecc))
* **deps:** update digital-twin ([#556](https://github.com/kubeet-labs/ambitwin-backend/issues/556)) ([7847c17](https://github.com/kubeet-labs/ambitwin-backend/commit/7847c1785fdcf180266dc31c4ec40887a0ddb76b))
* **deps:** update module github.com/go-chi/chi/v5 to v5.3.2 ([#392](https://github.com/kubeet-labs/ambitwin-backend/issues/392)) ([38b921d](https://github.com/kubeet-labs/ambitwin-backend/commit/38b921d170ed24e67f8d7e302f54e85d004d921e))
* **deps:** update module github.com/micahparks/keyfunc/v3 to v3.8.2 ([#393](https://github.com/kubeet-labs/ambitwin-backend/issues/393)) ([99b5b9e](https://github.com/kubeet-labs/ambitwin-backend/commit/99b5b9ebefcd7595fcda41330f5d1dc21973a22b))
* **deps:** update module github.com/micahparks/keyfunc/v3 to v3.8.2 ([#394](https://github.com/kubeet-labs/ambitwin-backend/issues/394)) ([44d65ca](https://github.com/kubeet-labs/ambitwin-backend/commit/44d65ca94c7c0a1829c4c0ed01199423079d6de2))
* **deps:** update module github.com/micahparks/keyfunc/v3 to v3.9.2 ([#523](https://github.com/kubeet-labs/ambitwin-backend/issues/523)) ([67090ec](https://github.com/kubeet-labs/ambitwin-backend/commit/67090ec3bc787c233fd41745eee62473d8d54759))
* **deps:** update module github.com/micahparks/keyfunc/v3 to v3.9.2 ([#524](https://github.com/kubeet-labs/ambitwin-backend/issues/524)) ([a65dc54](https://github.com/kubeet-labs/ambitwin-backend/commit/a65dc54d499edf3e9d8a8ad4c3b40b8d24b6f3f2))
* **deps:** update notification ([#535](https://github.com/kubeet-labs/ambitwin-backend/issues/535)) ([475b2a5](https://github.com/kubeet-labs/ambitwin-backend/commit/475b2a5373836eda25c873738b59c3c456860cb6))
* **deps:** update socket ([#581](https://github.com/kubeet-labs/ambitwin-backend/issues/581)) ([0e95fe4](https://github.com/kubeet-labs/ambitwin-backend/commit/0e95fe436f43a65819b516694ec3282ddbf8de80))
* **deps:** update telemetry ([#536](https://github.com/kubeet-labs/ambitwin-backend/issues/536)) ([3ce0038](https://github.com/kubeet-labs/ambitwin-backend/commit/3ce00380bf4184cb33a6e273ec70ddc630773058))
* **frontend:** bump vite past dev server RCE advisory ([#612](https://github.com/kubeet-labs/ambitwin-backend/issues/612)) ([b3d677d](https://github.com/kubeet-labs/ambitwin-backend/commit/b3d677d2b000bda4a1b2fc68b109b07fbee677a8))
* **frontend:** end the session when a call returns 401 ([#514](https://github.com/kubeet-labs/ambitwin-backend/issues/514)) ([d411ca4](https://github.com/kubeet-labs/ambitwin-backend/commit/d411ca42de0d93f120fd4370676642060a331f7d))
* **frontend:** patch ws, dompurify, happy-dom advisories ([#567](https://github.com/kubeet-labs/ambitwin-backend/issues/567)) ([5b90b7f](https://github.com/kubeet-labs/ambitwin-backend/commit/5b90b7f54d71b48179bba7251c32cdbb4bc61a0b))
* **frontend:** update packages with known security issues ([#477](https://github.com/kubeet-labs/ambitwin-backend/issues/477)) ([3993c36](https://github.com/kubeet-labs/ambitwin-backend/commit/3993c363e32c130696c1b1852ad689097eb3c503))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* **k8s:** rate limit on istio ([#572](https://github.com/kubeet-labs/ambitwin-backend/issues/572)) ([89390e3](https://github.com/kubeet-labs/ambitwin-backend/commit/89390e380b1c66e0ec35858c8217bbe7314ddc90))
* key rate limits on the edge's address, drop idle clients ([#472](https://github.com/kubeet-labs/ambitwin-backend/issues/472)) ([b894459](https://github.com/kubeet-labs/ambitwin-backend/commit/b8944590b5c60a5599a7713382dc6e6f3aa47a69))
* make the telemetry and registry dev healthchecks pass ([#432](https://github.com/kubeet-labs/ambitwin-backend/issues/432)) ([970283b](https://github.com/kubeet-labs/ambitwin-backend/commit/970283bfd49fd555566c7b8124a16f241fcc2684))
* metrics catalog ([#422](https://github.com/kubeet-labs/ambitwin-backend/issues/422)) ([a5cab7e](https://github.com/kubeet-labs/ambitwin-backend/commit/a5cab7ec455a5919308b1d98b598be5ef1a2e0b5))
* **notification:** create alert topics before subscribing ([#473](https://github.com/kubeet-labs/ambitwin-backend/issues/473)) ([0b17849](https://github.com/kubeet-labs/ambitwin-backend/commit/0b17849747be6170e6690b62ae8db2c23e88183e))
* **notification:** never send an alert to every tenant ([#476](https://github.com/kubeet-labs/ambitwin-backend/issues/476)) ([fbfab31](https://github.com/kubeet-labs/ambitwin-backend/commit/fbfab31bcf68858ce8191f8ed9eb1a81a74aaea0))
* **notification:** time out Web Push and limit endpoints ([#469](https://github.com/kubeet-labs/ambitwin-backend/issues/469)) ([608404b](https://github.com/kubeet-labs/ambitwin-backend/commit/608404b1612fe536274216c9df47c307e4f5d160))
* outbound calls and fallbacks ([#368](https://github.com/kubeet-labs/ambitwin-backend/issues/368)) ([c555331](https://github.com/kubeet-labs/ambitwin-backend/commit/c555331db6bd340eaa81cb2766ea36b0e394a8e8))
* release configuration ([#365](https://github.com/kubeet-labs/ambitwin-backend/issues/365)) ([3748a09](https://github.com/kubeet-labs/ambitwin-backend/commit/3748a0944f2c83301a5d8beff45137286cc13c84))
* sensor to simulator entanglement ([#431](https://github.com/kubeet-labs/ambitwin-backend/issues/431)) ([a59814c](https://github.com/kubeet-labs/ambitwin-backend/commit/a59814c92195d0528259d123909aaf9e47e33209))
* **simulators:** keep aq readings on a daily cycle ([#468](https://github.com/kubeet-labs/ambitwin-backend/issues/468)) ([310fb45](https://github.com/kubeet-labs/ambitwin-backend/commit/310fb455668ab2d4b88df1396b7f8b3d401477ab))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))
* **telemetry:** never silently drop alerts after a bad start ([#470](https://github.com/kubeet-labs/ambitwin-backend/issues/470)) ([219b81a](https://github.com/kubeet-labs/ambitwin-backend/commit/219b81a21ba4a81ba480c0339c6b437ede325a57))
* **telemetry:** stop timescale jobs in test postgres ([#585](https://github.com/kubeet-labs/ambitwin-backend/issues/585)) ([4679060](https://github.com/kubeet-labs/ambitwin-backend/commit/46790606cbd45f347034ce5f1f437b2004544307))
* **telemetry:** store a retried batch once ([#474](https://github.com/kubeet-labs/ambitwin-backend/issues/474)) ([fa01361](https://github.com/kubeet-labs/ambitwin-backend/commit/fa01361f1ca2d88942b44ed1ab6abeb108708cce))
* tenancy outranked members ([#488](https://github.com/kubeet-labs/ambitwin-backend/issues/488)) ([114e036](https://github.com/kubeet-labs/ambitwin-backend/commit/114e036ad952925472e8d764679a2c3fc9c790b2))
* **tenancy:** drop the unused account.deleted reaper ([#484](https://github.com/kubeet-labs/ambitwin-backend/issues/484)) ([7463496](https://github.com/kubeet-labs/ambitwin-backend/commit/746349684e1d1ad80b089d20efe083f8bd467b62))


### Performance Improvements

* **ci:** faster and smaller CI pipeline ([#586](https://github.com/kubeet-labs/ambitwin-backend/issues/586)) ([675f74c](https://github.com/kubeet-labs/ambitwin-backend/commit/675f74cdabb79210c48ca570f9eec4e869c55432))

## [0.3.1-alpha](https://github.com/NickGhignatti/crowd-vision/compare/v0.3.0-alpha...v0.3.1-alpha) (2026-08-03)


### Features

* building upload notification ([#335](https://github.com/NickGhignatti/crowd-vision/issues/335)) ([f8027ad](https://github.com/NickGhignatti/crowd-vision/commit/f8027ad3a83a774f921335a4979ca3b2a5f9dcfb))

## [0.3.0-alpha](https://github.com/NickGhignatti/crowd-vision/compare/v0.2.0-alpha...v0.3.0-alpha) (2026-08-02)


### Features

* **digital-twin:** add supports for SLOs and SLIs ([#327](https://github.com/NickGhignatti/crowd-vision/issues/327)) ([d67c21e](https://github.com/NickGhignatti/crowd-vision/commit/d67c21ea400b977a9679561b597c84a1a33abb6c))

## [0.2.0-alpha](https://github.com/NickGhignatti/crowd-vision/compare/v0.1.0-alpha...v0.2.0-alpha) (2026-07-29)


### ⚠ BREAKING CHANGES

* Infrastructure with moonrepo, per-service compose, just, and mise ([#182](https://github.com/NickGhignatti/crowd-vision/issues/182))
* redesign all the RBAC system and the administration panel
* add structure of llm service

### Features

* add 3D digital twin model editor ([#296](https://github.com/NickGhignatti/crowd-vision/issues/296)) ([bb47daa](https://github.com/NickGhignatti/crowd-vision/commit/bb47daa9664e12aa6b3955fd4a3c435a03013de9))
* add chat service ([643dd40](https://github.com/NickGhignatti/crowd-vision/commit/643dd408c560a93e865bc03b03b1d87cd6ede250))
* add client view ([bf78c32](https://github.com/NickGhignatti/crowd-vision/commit/bf78c326bc4a62b6057dee77076d401b36c7dd49))
* add configuration for llm ([7e2ef0a](https://github.com/NickGhignatti/crowd-vision/commit/7e2ef0a5cf2d4ea9f7b6c023075da814f53dc8e8))
* add document ingestion pipeline ([18d8674](https://github.com/NickGhignatti/crowd-vision/commit/18d86745531d3e1d13a040b82a8a690ab77150ed))
* add entry point ([34c8bb8](https://github.com/NickGhignatti/crowd-vision/commit/34c8bb894245ce26e52e4d76f72406e878438356))
* add hybrid retrieval ([7a9bf01](https://github.com/NickGhignatti/crowd-vision/commit/7a9bf0146e5ed93c680f013d7c80117cad07d804))
* add langfuse dashboard ([0dde8fb](https://github.com/NickGhignatti/crowd-vision/commit/0dde8fb4d76bee0a2c35f546e1451b971594e3dc))
* add postgres schema and migrations (db dumping) ([6ef7603](https://github.com/NickGhignatti/crowd-vision/commit/6ef7603711ad5ba3f5ca8ea4b3b45e1e17c3d5a2))
* add room status visualization based on sensor data ([c1a419f](https://github.com/NickGhignatti/crowd-vision/commit/c1a419fa1a8ad64a7676e9aa86d15b7a654329bb))
* Add sensor business logic to application ([#141](https://github.com/NickGhignatti/crowd-vision/issues/141)) ([6525eab](https://github.com/NickGhignatti/crowd-vision/commit/6525eab6a7cbae81069173fd57ae29f94fb3b7e4))
* add structure of llm service ([2b21fde](https://github.com/NickGhignatti/crowd-vision/commit/2b21fdeb82094d429f1cba7cd40e0882a13a6345))
* add temperature detection and fix sensors id strictness ([#297](https://github.com/NickGhignatti/crowd-vision/issues/297)) ([5c10479](https://github.com/NickGhignatti/crowd-vision/commit/5c10479d023aaf59f987ffa677ea7f3819965a53))
* add tool calling and agent loop ([c8b5905](https://github.com/NickGhignatti/crowd-vision/commit/c8b5905bb7e4f6a872d2c69ef5ce85314d8a91e3))
* add unit and integration test ([9008e69](https://github.com/NickGhignatti/crowd-vision/commit/9008e69a781e9685d62e8f7e01704b155739167a))
* authentication microservice ([813c79e](https://github.com/NickGhignatti/crowd-vision/commit/813c79e3ac3a99da0bf98b4a0baa3174bb8fc4f3))
* authentication service now support token ([1aea157](https://github.com/NickGhignatti/crowd-vision/commit/1aea157cdffe2e0abac95da7c2f3e8f10b6b4e4d))
* **auth:** migrate identity/tenancy to Keycloak + Go control plane ([#293](https://github.com/NickGhignatti/crowd-vision/issues/293)) ([fb7808e](https://github.com/NickGhignatti/crowd-vision/commit/fb7808e7e19f73f9de6bd75557c68216dd0a8d90))
* auto rotate ([c2e70ae](https://github.com/NickGhignatti/crowd-vision/commit/c2e70ae36ea50b72c3c07216b9ac8dcf785f28ff))
* building controls ([4c1753d](https://github.com/NickGhignatti/crowd-vision/commit/4c1753d0e9202458efc1a06524193e8ec5b7d9fd))
* code test coverage ([#276](https://github.com/NickGhignatti/crowd-vision/issues/276)) ([442c539](https://github.com/NickGhignatti/crowd-vision/commit/442c5391b0ce4152831b38060dad4e67215688ca))
* dependencies CI to check package-lock.json ([59b7ee5](https://github.com/NickGhignatti/crowd-vision/commit/59b7ee5a993bd715103374ad6c7ff478bb7f8a49))
* digital twin service basic features ([2ed14b9](https://github.com/NickGhignatti/crowd-vision/commit/2ed14b9b6ce426349a18c2aaaae6c4683d858c45))
* domains and fix missing translations ([17b15b2](https://github.com/NickGhignatti/crowd-vision/commit/17b15b2789c1cc4083748be4fcad9cd0337bb3ef))
* error handler ([1fc3a6a](https://github.com/NickGhignatti/crowd-vision/commit/1fc3a6ac6fd8bd984e1390da6090846cb541f023))
* errors openapi spec ([738637f](https://github.com/NickGhignatti/crowd-vision/commit/738637f9b701b94853ad225a5d472b2070678935))
* evaluation with LLMasaJudge ([ba026d7](https://github.com/NickGhignatti/crowd-vision/commit/ba026d7a0b5ee0428f0c26b0c6cd1209e91db3c3))
* fine-grained packages push ([#267](https://github.com/NickGhignatti/crowd-vision/issues/267)) ([f3eddd3](https://github.com/NickGhignatti/crowd-vision/commit/f3eddd31cdaba4172cae59402a9f80b7a81410e2))
* ID + name for both Room and Building struct ([786367f](https://github.com/NickGhignatti/crowd-vision/commit/786367f081eff91d5a5a85226418094155bafbdc))
* improve llm capabilities + report improvements ([#286](https://github.com/NickGhignatti/crowd-vision/issues/286)) ([e002d29](https://github.com/NickGhignatti/crowd-vision/commit/e002d29db51725e051a3dfda72120401088d4d5f))
* in-app push notification ([db31554](https://github.com/NickGhignatti/crowd-vision/commit/db315540b6800a6948812e5fc01d8b133fc38c90))
* Infrastructure with moonrepo, per-service compose, just, and mise ([#182](https://github.com/NickGhignatti/crowd-vision/issues/182)) ([04f4e64](https://github.com/NickGhignatti/crowd-vision/commit/04f4e64f57572233bd2726892a509aac45efbb7e))
* interfaces for DRY + unified language check for roles ([022f157](https://github.com/NickGhignatti/crowd-vision/commit/022f157c2edcdad9e74fc4e80aaa3a2e07783123))
* linting ([838bdae](https://github.com/NickGhignatti/crowd-vision/commit/838bdae058af16863717b6b19592b3b9de703ac5))
* llm works yay ([01f66c0](https://github.com/NickGhignatti/crowd-vision/commit/01f66c00a276387ce3585971a2ed6bb91542a612))
* metrics for auth service and twin service ([#173](https://github.com/NickGhignatti/crowd-vision/issues/173)) ([33624e9](https://github.com/NickGhignatti/crowd-vision/commit/33624e9f0e7c7e4f134cf8edfe7011f0d3b17635))
* model selection dropdown in dashboard ([0000374](https://github.com/NickGhignatti/crowd-vision/commit/00003741a8c357ed831eb3b32af6419e62b40029))
* multiple digital twins for domain support ([a2c7270](https://github.com/NickGhignatti/crowd-vision/commit/a2c72708aef0da21d89d4ce571cd254789854c05))
* openapi documentation endpoint ([54cd9e4](https://github.com/NickGhignatti/crowd-vision/commit/54cd9e40f78d6f3f4b3654af675face1fa41d46e))
* pass from gemini to openAI-compatible workflow ([38ecdf3](https://github.com/NickGhignatti/crowd-vision/commit/38ecdf3607aaf195572c22b126f005ff55a81182))
* preferences saving ([#257](https://github.com/NickGhignatti/crowd-vision/issues/257)) ([243db96](https://github.com/NickGhignatti/crowd-vision/commit/243db96f66ac4de29ad5ec793a7b902ad1ea4fc1))
* QR code shown in the admin view ([7576b19](https://github.com/NickGhignatti/crowd-vision/commit/7576b195a6207575f43f6e5e39d27f1b3063d71e))
* redesign all the RBAC system and the administration panel ([c41c201](https://github.com/NickGhignatti/crowd-vision/commit/c41c201c9d145190731e610b432f116622995420))
* room edit functionality ([d2ced88](https://github.com/NickGhignatti/crowd-vision/commit/d2ced8854f991e2b13f002c2e94bea0f763dd07c))
* room exploitation ([cde1e89](https://github.com/NickGhignatti/crowd-vision/commit/cde1e89dd394d3c7e692f9bcdbda229eccde350b))
* room selection from lateral menu ([d8d0100](https://github.com/NickGhignatti/crowd-vision/commit/d8d01003689445291e3832339e9417cbf7c2bef4))
* scaffold python service ([3088c5b](https://github.com/NickGhignatti/crowd-vision/commit/3088c5b388b64d76e222916924ed6184099608cb))
* script which automatize the project run ([64e6076](https://github.com/NickGhignatti/crowd-vision/commit/64e607644bcfff77e6f6ccecc4e6c33f5b0c60e2))
* search room from lateral menu ([a683cc9](https://github.com/NickGhignatti/crowd-vision/commit/a683cc9cadb9d45acb1751c954519ea1c9c6efde))
* selection by 3d object ([13e98c7](https://github.com/NickGhignatti/crowd-vision/commit/13e98c7a85e3110f55a8b9bb3342736d981e448e))
* setup agent service structure and add it to the architecture ([c8c81a1](https://github.com/NickGhignatti/crowd-vision/commit/c8c81a1c185d982327d8e1e7f8e968014480d226))
* stores for authentication ([9e045b5](https://github.com/NickGhignatti/crowd-vision/commit/9e045b5cde6e47e9b666a7b61a159d170514611d))
* stores to avoid repetitive API calls ([42dc84c](https://github.com/NickGhignatti/crowd-vision/commit/42dc84c7233b9be72018b9423716852274eb31c6))
* web api push notifications ([c2a21b3](https://github.com/NickGhignatti/crowd-vision/commit/c2a21b31ceb4ed8393dc77c4987fca733decbc36))
* workflow to delete old packages ([#178](https://github.com/NickGhignatti/crowd-vision/issues/178)) ([540abb4](https://github.com/NickGhignatti/crowd-vision/commit/540abb401391401f3c8032fcbe957f42cb7934fe))


### Bug Fixes

* add .DS_Store in gitignore for macos dev ([e490d10](https://github.com/NickGhignatti/crowd-vision/commit/e490d10d565aeadac3d3769bb3d358ed4125ad77))
* add build working on unix like systems ([fe396ac](https://github.com/NickGhignatti/crowd-vision/commit/fe396ac490dcb1d36ecaa4edc9effc33d0c3295c))
* add logic for notification ([bfc6524](https://github.com/NickGhignatti/crowd-vision/commit/bfc652450f8beb4daa383be431782cdc2d3394cb))
* add macstyle build ([4a101de](https://github.com/NickGhignatti/crowd-vision/commit/4a101def43db55c010c0eddde0d6dda319a4813d))
* add model evaluations and add some better documentation around the code ([ebf900d](https://github.com/NickGhignatti/crowd-vision/commit/ebf900da521f05568c6f38d0a82d00dd200d57a0))
* apply CI workflow review feedback ([fbf3dd8](https://github.com/NickGhignatti/crowd-vision/commit/fbf3dd8d066a4df05b5153436d1af6d32d7c50d5))
* apply security and correctness fixes from PR review comments ([32dbfdd](https://github.com/NickGhignatti/crowd-vision/commit/32dbfdd00b185909eeba8d91dcd254820c85fca8))
* audit fix ([b11d11e](https://github.com/NickGhignatti/crowd-vision/commit/b11d11e4dac3c8842e0162f15ebacdd7256dee40))
* auth pipeline working dir ([820dc9e](https://github.com/NickGhignatti/crowd-vision/commit/820dc9e8fd0e6838139691613c8412167244226b))
* change compatibility issue ([22b3187](https://github.com/NickGhignatti/crowd-vision/commit/22b31878d5fb9d44e8c85ae3bb80212d0bed87e5))
* change formatting of provide verifier ([e970cde](https://github.com/NickGhignatti/crowd-vision/commit/e970cde8356250dcd031107feacd5538bb64d910))
* ci ([#177](https://github.com/NickGhignatti/crowd-vision/issues/177)) ([36e7fec](https://github.com/NickGhignatti/crowd-vision/commit/36e7fec4709e3446b0b69312518137b61ea21279))
* CI docs ([6a0f998](https://github.com/NickGhignatti/crowd-vision/commit/6a0f998484ddaf8c4a1a9362757338bb3039cbe1))
* CI pipeline rootDir and path not found ([75cd0de](https://github.com/NickGhignatti/crowd-vision/commit/75cd0dee5a8eb2d163593369477cb2e0a2be8e97))
* CI pipelines ([5b99c44](https://github.com/NickGhignatti/crowd-vision/commit/5b99c44e98a05d439e10a0f268efd6356fd8ef5f))
* ci semantic release work on PRs ([2e94f02](https://github.com/NickGhignatti/crowd-vision/commit/2e94f023c0d8ee1d491f5b9c482ea3e700753498))
* ci semantic release work on PRs ([d31889f](https://github.com/NickGhignatti/crowd-vision/commit/d31889fb26f1e687355a5d6ecdd9c6ca45759817))
* dependencies ([174092e](https://github.com/NickGhignatti/crowd-vision/commit/174092e7d1c50245fbc59a2d9002f9420ed7162b))
* divide agents from non agents ([82a63a4](https://github.com/NickGhignatti/crowd-vision/commit/82a63a42010c1c598086eeb802f382a42d1aa3ce))
* documentation CI ([#190](https://github.com/NickGhignatti/crowd-vision/issues/190)) ([ed678db](https://github.com/NickGhignatti/crowd-vision/commit/ed678db0b87a4b726f56850927cbfa161673a8dc))
* dubdomain public visibility ([#292](https://github.com/NickGhignatti/crowd-vision/issues/292)) ([93b758e](https://github.com/NickGhignatti/crowd-vision/commit/93b758e09c070b3a7b926a9a694b84819eeac9b9))
* fine-grained control over docker compose ([8be52ce](https://github.com/NickGhignatti/crowd-vision/commit/8be52ce0064d94348e5f56467f33fefc33c3b682))
* fix agent dependencies ([6cdef2f](https://github.com/NickGhignatti/crowd-vision/commit/6cdef2ff6603dbece0f4e40ec6c82334de019bb5))
* fix dev env ([0d1f27f](https://github.com/NickGhignatti/crowd-vision/commit/0d1f27fc277e7a99b2af57bdb8fa4bc1b0f98479))
* fuck the trailing spaces ([f4beb48](https://github.com/NickGhignatti/crowd-vision/commit/f4beb4893a04d19e5aca42835e9f3a7567739cc6))
* gate /ask model override behind role + allowlist ([3e093a4](https://github.com/NickGhignatti/crowd-vision/commit/3e093a42d333d6de7b1aacb5818aa2f88098bb68))
* gh-image-push-ci ([#196](https://github.com/NickGhignatti/crowd-vision/issues/196)) ([853bfab](https://github.com/NickGhignatti/crowd-vision/commit/853bfabf287296a20ef1e2a380bcb3526e209e7b))
* improve stores usage ([0acb035](https://github.com/NickGhignatti/crowd-vision/commit/0acb035e1d94bb8ce3d10fd80e8e554a98cbccce))
* include agent service in the CI ([955f47d](https://github.com/NickGhignatti/crowd-vision/commit/955f47df4369d9a60c45351499eb1aa4be992ee4))
* linting problems in test, now just with a TODO for next stuff ([62642ee](https://github.com/NickGhignatti/crowd-vision/commit/62642eeeec9cddae1ba6202d575be49516987b38))
* made components more granular + fix i18n ([#175](https://github.com/NickGhignatti/crowd-vision/issues/175)) ([512787a](https://github.com/NickGhignatti/crowd-vision/commit/512787a118f941392893beee97950225fa7a3491))
* model selection ([62c75b0](https://github.com/NickGhignatti/crowd-vision/commit/62c75b03feedf04be7d7cbeb1edab46cd02500c0))
* moon installation registry ([#192](https://github.com/NickGhignatti/crowd-vision/issues/192)) ([52a5f17](https://github.com/NickGhignatti/crowd-vision/commit/52a5f17fc55e3969c8cbef948397caadb971ec19))
* no more hardcoded pricing points ([f127cdd](https://github.com/NickGhignatti/crowd-vision/commit/f127cdd61a502703cf3c386fb658d31fad9b2acc))
* **notification:** correct alert timestamp, high/low temperature direction, dead code & schema/interface mismatch ([#290](https://github.com/NickGhignatti/crowd-vision/issues/290)) ([ddaf8ab](https://github.com/NickGhignatti/crowd-vision/commit/ddaf8ab5f4685efff468adeb5e1aaf42b6deb804))
* now agent logs are no more super invasive ([25c8eff](https://github.com/NickGhignatti/crowd-vision/commit/25c8eff73fb2de57a717f7a56755761860f4b455))
* old tooling system + consolidate dev tooling on mise + moon ([#262](https://github.com/NickGhignatti/crowd-vision/issues/262)) ([5c007c6](https://github.com/NickGhignatti/crowd-vision/commit/5c007c606cbe2588ef3d3cd1438ac7f3d4170627))
* omit devDependencies for audit check in the CI ([#143](https://github.com/NickGhignatti/crowd-vision/issues/143)) ([48945cc](https://github.com/NickGhignatti/crowd-vision/commit/48945ccc53cc6b7edcc255fce7618f2e227fe58d))
* prevent duplicate domain memberships in grantTOTPRoles using $pull then $push ([9f2e177](https://github.com/NickGhignatti/crowd-vision/commit/9f2e177e436d5f1a7d704868ec4987e64cdcf0ac))
* QR store + doc typo ([#172](https://github.com/NickGhignatti/crowd-vision/issues/172)) ([cf72d65](https://github.com/NickGhignatti/crowd-vision/commit/cf72d650eff77b72da1e396b403ce942d6083a26))
* release + docs workflow ([#189](https://github.com/NickGhignatti/crowd-vision/issues/189)) ([977266a](https://github.com/NickGhignatti/crowd-vision/commit/977266af2cea42fbbb1f1de2a9ee21de2d53641e))
* remove debug console.log from fetchAllDomains ([2d81c10](https://github.com/NickGhignatti/crowd-vision/commit/2d81c10ad934e42ae0bd12424062f0c16cb47e3a))
* remove fetch for using the useApi composable ([c1a4568](https://github.com/NickGhignatti/crowd-vision/commit/c1a45685830128a080e058314636b5ef82c998c7))
* renovate ([#288](https://github.com/NickGhignatti/crowd-vision/issues/288)) ([0a6091b](https://github.com/NickGhignatti/crowd-vision/commit/0a6091be351ba8697e0ec620f9a652caf6c28c83))
* replace broken ts-node/esm loader with tsx +  modularize Justfile into submodules ([#281](https://github.com/NickGhignatti/crowd-vision/issues/281)) ([fcfa92a](https://github.com/NickGhignatti/crowd-vision/commit/fcfa92a1830c960d233a253ce34517b78a8a0cd7))
* **security:** authenticate twin/sensor/notification services + close membership & preferences IDORs ([#285](https://github.com/NickGhignatti/crowd-vision/issues/285)) ([cb58f5c](https://github.com/NickGhignatti/crowd-vision/commit/cb58f5c60b79791817acd6f3604b45b7b015653a))
* standard API calling point ([ed66e96](https://github.com/NickGhignatti/crowd-vision/commit/ed66e96285cd4ae1cb45117ea8554e6502925238))
* stores promises ([5be9399](https://github.com/NickGhignatti/crowd-vision/commit/5be9399368ab151920e443d7c8a5518db1e0834c))
* table row len standardized with empty rows ([8e22581](https://github.com/NickGhignatti/crowd-vision/commit/8e2258148868c485f75c78c1c3269630f599475a))
* test with the new way of managing errors ([a76436b](https://github.com/NickGhignatti/crowd-vision/commit/a76436bdd9c710b10036da12b4550e9b25e91fb2))
* tests and app structure, __init__ files are important ([6cb8295](https://github.com/NickGhignatti/crowd-vision/commit/6cb8295efc200018daf2aedbeddde1275c08ccc2))
* threshold evaluation and threshold upload configuration ([#194](https://github.com/NickGhignatti/crowd-vision/issues/194)) ([3b6d8a8](https://github.com/NickGhignatti/crowd-vision/commit/3b6d8a8eba9c661e574ed5877b0517cc12c2744a))
* typos ([c2d97c9](https://github.com/NickGhignatti/crowd-vision/commit/c2d97c9ff947d4c3a48fb817f9f62491f7c4f071))
* typos and refactor code ([91c1658](https://github.com/NickGhignatti/crowd-vision/commit/91c1658a0545365bf55879f798323d7058dff09a))
* update pyjwt ([32d89fe](https://github.com/NickGhignatti/crowd-vision/commit/32d89feee55fe52fdd828a80845cef94755613ff))
* updated documentation ([68a09ef](https://github.com/NickGhignatti/crowd-vision/commit/68a09ef15d79d018ccbdfcabe6a7eebaae78e9db))
* upgrade all dependencies to latest + remediate CodeQL findings ([#280](https://github.com/NickGhignatti/crowd-vision/issues/280)) ([c39deb8](https://github.com/NickGhignatti/crowd-vision/commit/c39deb8b378580e6570bc7d97b9998b4ea49a3f7))
* upload button shown previous auth & rank ([f8b2976](https://github.com/NickGhignatti/crowd-vision/commit/f8b29762d89d575c41acd86d0173d0ae5248554c))
* xfail support so known gaps don't fail the run ([cebccd0](https://github.com/NickGhignatti/crowd-vision/commit/cebccd0ef15e0ddaf8749beeb502f4967b726d81))


### Performance Improvements

* CI optimization ([#259](https://github.com/NickGhignatti/crowd-vision/issues/259)) ([a58e5ac](https://github.com/NickGhignatti/crowd-vision/commit/a58e5ac62ad5415741fd0d3297e34ff19b108deb))
* **client:** batch room rendering with InstancedMesh + WebGPU renderer ([#295](https://github.com/NickGhignatti/crowd-vision/issues/295)) ([52aff6c](https://github.com/NickGhignatti/crowd-vision/commit/52aff6cbe5d6579ea9e1d2efd8f490550f234644))
* speed up local dev stack ([#260](https://github.com/NickGhignatti/crowd-vision/issues/260)) ([18fbaf9](https://github.com/NickGhignatti/crowd-vision/commit/18fbaf984d1491117802fd3996d31aa684f2c66b))
* telemetry hot-path, real-time delivery & frontend render overhaul ([#278](https://github.com/NickGhignatti/crowd-vision/issues/278)) ([36da77f](https://github.com/NickGhignatti/crowd-vision/commit/36da77fc55fc746b1f1791cb712d77f654a7003b))

## Changelog
