:robot: I have created a release *beep* *boop*
---


<details><summary>0.3.2-alpha</summary>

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
</details>

<details><summary>frontend: 0.2.0</summary>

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
</details>

<details><summary>chat: 0.2.0</summary>

## [0.2.0](https://github.com/kubeet-labs/ambitwin-backend/compare/chat-v0.1.0...chat-v0.2.0) (2026-12-19)


### Features

* **chat:** pin the REST conversation shapes in a shared fixture ([#413](https://github.com/kubeet-labs/ambitwin-backend/issues/413)) ([d2b3460](https://github.com/kubeet-labs/ambitwin-backend/commit/d2b3460a40971de9ff8ca897108a51a1c96c7fa9))
* device UI dashboard tracking ([#465](https://github.com/kubeet-labs/ambitwin-backend/issues/465)) ([acdf9d3](https://github.com/kubeet-labs/ambitwin-backend/commit/acdf9d39cdcb1fadc99aa99d35c27e5279ca8203))
* frontend restyling + sensors ([#429](https://github.com/kubeet-labs/ambitwin-backend/issues/429)) ([69330ce](https://github.com/kubeet-labs/ambitwin-backend/commit/69330cebc6ed857c5ec570ead7ba217d2c2c0352))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* live WiFi device positions in the dashboard ([#494](https://github.com/kubeet-labs/ambitwin-backend/issues/494)) ([ef0f775](https://github.com/kubeet-labs/ambitwin-backend/commit/ef0f7754cd7951c5df19d9656ed669d2a9ef6918))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* **ci:** tear down integration stacks when tests fail ([#466](https://github.com/kubeet-labs/ambitwin-backend/issues/466)) ([83f4264](https://github.com/kubeet-labs/ambitwin-backend/commit/83f42645547ba901109d11077e8c17025cb28878))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **deps:** bump serde_json for RUSTSEC-2026-0649 ([#573](https://github.com/kubeet-labs/ambitwin-backend/issues/573)) ([fe66395](https://github.com/kubeet-labs/ambitwin-backend/commit/fe66395edd76e1fe6db8b7494806755ff43dff85))
* **deps:** bump url past RUSTSEC-2026-0592 ([#529](https://github.com/kubeet-labs/ambitwin-backend/issues/529)) ([6fb02dd](https://github.com/kubeet-labs/ambitwin-backend/commit/6fb02dd349a977671b152e25d49d0c20d271a1b4))
* **deps:** update chat ([#533](https://github.com/kubeet-labs/ambitwin-backend/issues/533)) ([f69e566](https://github.com/kubeet-labs/ambitwin-backend/commit/f69e566ea1e8bfbd600a07e901e4184c86f64add))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* **k8s:** rate limit on istio ([#572](https://github.com/kubeet-labs/ambitwin-backend/issues/572)) ([89390e3](https://github.com/kubeet-labs/ambitwin-backend/commit/89390e380b1c66e0ec35858c8217bbe7314ddc90))
* key rate limits on the edge's address, drop idle clients ([#472](https://github.com/kubeet-labs/ambitwin-backend/issues/472)) ([b894459](https://github.com/kubeet-labs/ambitwin-backend/commit/b8944590b5c60a5599a7713382dc6e6f3aa47a69))
* metrics catalog ([#422](https://github.com/kubeet-labs/ambitwin-backend/issues/422)) ([a5cab7e](https://github.com/kubeet-labs/ambitwin-backend/commit/a5cab7ec455a5919308b1d98b598be5ef1a2e0b5))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))


### Performance Improvements

* **ci:** faster and smaller CI pipeline ([#586](https://github.com/kubeet-labs/ambitwin-backend/issues/586)) ([675f74c](https://github.com/kubeet-labs/ambitwin-backend/commit/675f74cdabb79210c48ca570f9eec4e869c55432))
</details>

<details><summary>notification: 0.2.0</summary>

## [0.2.0](https://github.com/kubeet-labs/ambitwin-backend/compare/notification-v0.1.0...notification-v0.2.0) (2026-12-19)


### Features

* device UI dashboard tracking ([#465](https://github.com/kubeet-labs/ambitwin-backend/issues/465)) ([acdf9d3](https://github.com/kubeet-labs/ambitwin-backend/commit/acdf9d39cdcb1fadc99aa99d35c27e5279ca8203))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* live WiFi device positions in the dashboard ([#494](https://github.com/kubeet-labs/ambitwin-backend/issues/494)) ([ef0f775](https://github.com/kubeet-labs/ambitwin-backend/commit/ef0f7754cd7951c5df19d9656ed669d2a9ef6918))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* alert preferences ([#415](https://github.com/kubeet-labs/ambitwin-backend/issues/415)) ([f0bcec9](https://github.com/kubeet-labs/ambitwin-backend/commit/f0bcec9d69079613b63b8f94732bc7626a2e60c1))
* **ci:** tear down integration stacks when tests fail ([#466](https://github.com/kubeet-labs/ambitwin-backend/issues/466)) ([83f4264](https://github.com/kubeet-labs/ambitwin-backend/commit/83f42645547ba901109d11077e8c17025cb28878))
* claims check ([#487](https://github.com/kubeet-labs/ambitwin-backend/issues/487)) ([cfde65d](https://github.com/kubeet-labs/ambitwin-backend/commit/cfde65dfbcdc2597544c1ba6be45c5491475c527))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **deps:** bump serde_json for RUSTSEC-2026-0649 ([#573](https://github.com/kubeet-labs/ambitwin-backend/issues/573)) ([fe66395](https://github.com/kubeet-labs/ambitwin-backend/commit/fe66395edd76e1fe6db8b7494806755ff43dff85))
* **deps:** bump url past RUSTSEC-2026-0592 ([#529](https://github.com/kubeet-labs/ambitwin-backend/issues/529)) ([6fb02dd](https://github.com/kubeet-labs/ambitwin-backend/commit/6fb02dd349a977671b152e25d49d0c20d271a1b4))
* **deps:** update notification ([#535](https://github.com/kubeet-labs/ambitwin-backend/issues/535)) ([475b2a5](https://github.com/kubeet-labs/ambitwin-backend/commit/475b2a5373836eda25c873738b59c3c456860cb6))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* **k8s:** rate limit on istio ([#572](https://github.com/kubeet-labs/ambitwin-backend/issues/572)) ([89390e3](https://github.com/kubeet-labs/ambitwin-backend/commit/89390e380b1c66e0ec35858c8217bbe7314ddc90))
* key rate limits on the edge's address, drop idle clients ([#472](https://github.com/kubeet-labs/ambitwin-backend/issues/472)) ([b894459](https://github.com/kubeet-labs/ambitwin-backend/commit/b8944590b5c60a5599a7713382dc6e6f3aa47a69))
* metrics catalog ([#422](https://github.com/kubeet-labs/ambitwin-backend/issues/422)) ([a5cab7e](https://github.com/kubeet-labs/ambitwin-backend/commit/a5cab7ec455a5919308b1d98b598be5ef1a2e0b5))
* **notification:** create alert topics before subscribing ([#473](https://github.com/kubeet-labs/ambitwin-backend/issues/473)) ([0b17849](https://github.com/kubeet-labs/ambitwin-backend/commit/0b17849747be6170e6690b62ae8db2c23e88183e))
* **notification:** never send an alert to every tenant ([#476](https://github.com/kubeet-labs/ambitwin-backend/issues/476)) ([fbfab31](https://github.com/kubeet-labs/ambitwin-backend/commit/fbfab31bcf68858ce8191f8ed9eb1a81a74aaea0))
* **notification:** time out Web Push and limit endpoints ([#469](https://github.com/kubeet-labs/ambitwin-backend/issues/469)) ([608404b](https://github.com/kubeet-labs/ambitwin-backend/commit/608404b1612fe536274216c9df47c307e4f5d160))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))


### Performance Improvements

* **ci:** faster and smaller CI pipeline ([#586](https://github.com/kubeet-labs/ambitwin-backend/issues/586)) ([675f74c](https://github.com/kubeet-labs/ambitwin-backend/commit/675f74cdabb79210c48ca570f9eec4e869c55432))
</details>

<details><summary>telemetry: 0.2.0</summary>

## [0.2.0](https://github.com/kubeet-labs/ambitwin-backend/compare/telemetry-v0.1.0...telemetry-v0.2.0) (2026-12-19)


### Features

* **dashboard:** let editors choose a building's cards ([#542](https://github.com/kubeet-labs/ambitwin-backend/issues/542)) ([e35402e](https://github.com/kubeet-labs/ambitwin-backend/commit/e35402ea42927c15524d4a6d9c81f07100dfae0a))
* device UI dashboard tracking ([#465](https://github.com/kubeet-labs/ambitwin-backend/issues/465)) ([acdf9d3](https://github.com/kubeet-labs/ambitwin-backend/commit/acdf9d39cdcb1fadc99aa99d35c27e5279ca8203))
* floor plans building creation ([#390](https://github.com/kubeet-labs/ambitwin-backend/issues/390)) ([7166581](https://github.com/kubeet-labs/ambitwin-backend/commit/716658189acfc78975d7e8f6243edc9311b7f0c7))
* frontend restyling + sensors ([#429](https://github.com/kubeet-labs/ambitwin-backend/issues/429)) ([69330ce](https://github.com/kubeet-labs/ambitwin-backend/commit/69330cebc6ed857c5ec570ead7ba217d2c2c0352))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* live WiFi device positions in the dashboard ([#494](https://github.com/kubeet-labs/ambitwin-backend/issues/494)) ([ef0f775](https://github.com/kubeet-labs/ambitwin-backend/commit/ef0f7754cd7951c5df19d9656ed669d2a9ef6918))
* router simulator ([#440](https://github.com/kubeet-labs/ambitwin-backend/issues/440)) ([877bfe0](https://github.com/kubeet-labs/ambitwin-backend/commit/877bfe04a6581d29048ab02c812f2ae4fd375e7b))
* **telemetry:** one value per reading, min/max limits ([#526](https://github.com/kubeet-labs/ambitwin-backend/issues/526)) ([a0f9dec](https://github.com/kubeet-labs/ambitwin-backend/commit/a0f9dec9331c21be1da090f800e46a59afeacc23))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* alert preferences ([#415](https://github.com/kubeet-labs/ambitwin-backend/issues/415)) ([f0bcec9](https://github.com/kubeet-labs/ambitwin-backend/commit/f0bcec9d69079613b63b8f94732bc7626a2e60c1))
* **ci:** tear down integration stacks when tests fail ([#466](https://github.com/kubeet-labs/ambitwin-backend/issues/466)) ([83f4264](https://github.com/kubeet-labs/ambitwin-backend/commit/83f42645547ba901109d11077e8c17025cb28878))
* commit registration offsets only after the work is done ([#478](https://github.com/kubeet-labs/ambitwin-backend/issues/478)) ([2328cce](https://github.com/kubeet-labs/ambitwin-backend/commit/2328cce6ede26c65de83b6a827e8e205a5d5375e))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **deps:** bump serde_json for RUSTSEC-2026-0649 ([#573](https://github.com/kubeet-labs/ambitwin-backend/issues/573)) ([fe66395](https://github.com/kubeet-labs/ambitwin-backend/commit/fe66395edd76e1fe6db8b7494806755ff43dff85))
* **deps:** bump url past RUSTSEC-2026-0592 ([#529](https://github.com/kubeet-labs/ambitwin-backend/issues/529)) ([6fb02dd](https://github.com/kubeet-labs/ambitwin-backend/commit/6fb02dd349a977671b152e25d49d0c20d271a1b4))
* **deps:** update telemetry ([#536](https://github.com/kubeet-labs/ambitwin-backend/issues/536)) ([3ce0038](https://github.com/kubeet-labs/ambitwin-backend/commit/3ce00380bf4184cb33a6e273ec70ddc630773058))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* key rate limits on the edge's address, drop idle clients ([#472](https://github.com/kubeet-labs/ambitwin-backend/issues/472)) ([b894459](https://github.com/kubeet-labs/ambitwin-backend/commit/b8944590b5c60a5599a7713382dc6e6f3aa47a69))
* make the telemetry and registry dev healthchecks pass ([#432](https://github.com/kubeet-labs/ambitwin-backend/issues/432)) ([970283b](https://github.com/kubeet-labs/ambitwin-backend/commit/970283bfd49fd555566c7b8124a16f241fcc2684))
* metrics catalog ([#422](https://github.com/kubeet-labs/ambitwin-backend/issues/422)) ([a5cab7e](https://github.com/kubeet-labs/ambitwin-backend/commit/a5cab7ec455a5919308b1d98b598be5ef1a2e0b5))
* sensor to simulator entanglement ([#431](https://github.com/kubeet-labs/ambitwin-backend/issues/431)) ([a59814c](https://github.com/kubeet-labs/ambitwin-backend/commit/a59814c92195d0528259d123909aaf9e47e33209))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))
* **telemetry:** never silently drop alerts after a bad start ([#470](https://github.com/kubeet-labs/ambitwin-backend/issues/470)) ([219b81a](https://github.com/kubeet-labs/ambitwin-backend/commit/219b81a21ba4a81ba480c0339c6b437ede325a57))
* **telemetry:** stop timescale jobs in test postgres ([#585](https://github.com/kubeet-labs/ambitwin-backend/issues/585)) ([4679060](https://github.com/kubeet-labs/ambitwin-backend/commit/46790606cbd45f347034ce5f1f437b2004544307))
* **telemetry:** store a retried batch once ([#474](https://github.com/kubeet-labs/ambitwin-backend/issues/474)) ([fa01361](https://github.com/kubeet-labs/ambitwin-backend/commit/fa01361f1ca2d88942b44ed1ab6abeb108708cce))


### Performance Improvements

* **ci:** faster and smaller CI pipeline ([#586](https://github.com/kubeet-labs/ambitwin-backend/issues/586)) ([675f74c](https://github.com/kubeet-labs/ambitwin-backend/commit/675f74cdabb79210c48ca570f9eec4e869c55432))
</details>

<details><summary>socket: 0.2.0</summary>

## [0.2.0](https://github.com/kubeet-labs/ambitwin-backend/compare/socket-v0.1.0...socket-v0.2.0) (2026-12-19)


### Features

* device UI dashboard tracking ([#465](https://github.com/kubeet-labs/ambitwin-backend/issues/465)) ([acdf9d3](https://github.com/kubeet-labs/ambitwin-backend/commit/acdf9d39cdcb1fadc99aa99d35c27e5279ca8203))
* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* live WiFi device positions in the dashboard ([#494](https://github.com/kubeet-labs/ambitwin-backend/issues/494)) ([ef0f775](https://github.com/kubeet-labs/ambitwin-backend/commit/ef0f7754cd7951c5df19d9656ed669d2a9ef6918))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* **ci:** tear down integration stacks when tests fail ([#466](https://github.com/kubeet-labs/ambitwin-backend/issues/466)) ([83f4264](https://github.com/kubeet-labs/ambitwin-backend/commit/83f42645547ba901109d11077e8c17025cb28878))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **deps:** bump serde_json for RUSTSEC-2026-0649 ([#573](https://github.com/kubeet-labs/ambitwin-backend/issues/573)) ([fe66395](https://github.com/kubeet-labs/ambitwin-backend/commit/fe66395edd76e1fe6db8b7494806755ff43dff85))
* **deps:** bump url past RUSTSEC-2026-0592 ([#529](https://github.com/kubeet-labs/ambitwin-backend/issues/529)) ([6fb02dd](https://github.com/kubeet-labs/ambitwin-backend/commit/6fb02dd349a977671b152e25d49d0c20d271a1b4))
* **deps:** update socket ([#581](https://github.com/kubeet-labs/ambitwin-backend/issues/581)) ([0e95fe4](https://github.com/kubeet-labs/ambitwin-backend/commit/0e95fe436f43a65819b516694ec3282ddbf8de80))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* metrics catalog ([#422](https://github.com/kubeet-labs/ambitwin-backend/issues/422)) ([a5cab7e](https://github.com/kubeet-labs/ambitwin-backend/commit/a5cab7ec455a5919308b1d98b598be5ef1a2e0b5))
* **notification:** never send an alert to every tenant ([#476](https://github.com/kubeet-labs/ambitwin-backend/issues/476)) ([fbfab31](https://github.com/kubeet-labs/ambitwin-backend/commit/fbfab31bcf68858ce8191f8ed9eb1a81a74aaea0))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))


### Performance Improvements

* **ci:** faster and smaller CI pipeline ([#586](https://github.com/kubeet-labs/ambitwin-backend/issues/586)) ([675f74c](https://github.com/kubeet-labs/ambitwin-backend/commit/675f74cdabb79210c48ca570f9eec4e869c55432))
</details>

<details><summary>agent: 0.2.0</summary>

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
</details>

<details><summary>claims-gateway: 0.2.0</summary>

## [0.2.0](https://github.com/kubeet-labs/ambitwin-backend/compare/claims-gateway-v0.1.0...claims-gateway-v0.2.0) (2026-12-19)


### Features

* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* **ci:** build tenancy and claims-gateway again, filter CI by depends_on ([#501](https://github.com/kubeet-labs/ambitwin-backend/issues/501)) ([e486c55](https://github.com/kubeet-labs/ambitwin-backend/commit/e486c55050b8c1fdeda8f2ca4a79d46efa519410))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **deps:** update module github.com/go-chi/chi/v5 to v5.3.2 ([#392](https://github.com/kubeet-labs/ambitwin-backend/issues/392)) ([38b921d](https://github.com/kubeet-labs/ambitwin-backend/commit/38b921d170ed24e67f8d7e302f54e85d004d921e))
* **deps:** update module github.com/micahparks/keyfunc/v3 to v3.8.2 ([#393](https://github.com/kubeet-labs/ambitwin-backend/issues/393)) ([99b5b9e](https://github.com/kubeet-labs/ambitwin-backend/commit/99b5b9ebefcd7595fcda41330f5d1dc21973a22b))
* **deps:** update module github.com/micahparks/keyfunc/v3 to v3.9.2 ([#523](https://github.com/kubeet-labs/ambitwin-backend/issues/523)) ([67090ec](https://github.com/kubeet-labs/ambitwin-backend/commit/67090ec3bc787c233fd41745eee62473d8d54759))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
</details>

<details><summary>provisioner: 0.2.0</summary>

## [0.2.0](https://github.com/kubeet-labs/ambitwin-backend/compare/provisioner-v0.1.0...provisioner-v0.2.0) (2026-12-19)


### Features

* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* make the telemetry and registry dev healthchecks pass ([#432](https://github.com/kubeet-labs/ambitwin-backend/issues/432)) ([970283b](https://github.com/kubeet-labs/ambitwin-backend/commit/970283bfd49fd555566c7b8124a16f241fcc2684))
</details>

<details><summary>registry: 0.2.0</summary>

## [0.2.0](https://github.com/kubeet-labs/ambitwin-backend/compare/registry-v0.1.0...registry-v0.2.0) (2026-12-19)


### Features

* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **deps:** update module github.com/go-chi/chi/v5 to v5.3.2 ([#392](https://github.com/kubeet-labs/ambitwin-backend/issues/392)) ([38b921d](https://github.com/kubeet-labs/ambitwin-backend/commit/38b921d170ed24e67f8d7e302f54e85d004d921e))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* make the telemetry and registry dev healthchecks pass ([#432](https://github.com/kubeet-labs/ambitwin-backend/issues/432)) ([970283b](https://github.com/kubeet-labs/ambitwin-backend/commit/970283bfd49fd555566c7b8124a16f241fcc2684))
</details>

<details><summary>tenancy: 0.2.0</summary>

## [0.2.0](https://github.com/kubeet-labs/ambitwin-backend/compare/tenancy-v0.1.0...tenancy-v0.2.0) (2026-12-19)


### Features

* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* **ci:** build tenancy and claims-gateway again, filter CI by depends_on ([#501](https://github.com/kubeet-labs/ambitwin-backend/issues/501)) ([e486c55](https://github.com/kubeet-labs/ambitwin-backend/commit/e486c55050b8c1fdeda8f2ca4a79d46efa519410))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **deps:** update module github.com/go-chi/chi/v5 to v5.3.2 ([#392](https://github.com/kubeet-labs/ambitwin-backend/issues/392)) ([38b921d](https://github.com/kubeet-labs/ambitwin-backend/commit/38b921d170ed24e67f8d7e302f54e85d004d921e))
* **deps:** update module github.com/micahparks/keyfunc/v3 to v3.9.2 ([#524](https://github.com/kubeet-labs/ambitwin-backend/issues/524)) ([a65dc54](https://github.com/kubeet-labs/ambitwin-backend/commit/a65dc54d499edf3e9d8a8ad4c3b40b8d24b6f3f2))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))
* tenancy outranked members ([#488](https://github.com/kubeet-labs/ambitwin-backend/issues/488)) ([114e036](https://github.com/kubeet-labs/ambitwin-backend/commit/114e036ad952925472e8d764679a2c3fc9c790b2))
* **tenancy:** drop the unused account.deleted reaper ([#484](https://github.com/kubeet-labs/ambitwin-backend/issues/484)) ([7463496](https://github.com/kubeet-labs/ambitwin-backend/commit/746349684e1d1ad80b089d20efe083f8bd467b62))
</details>

<details><summary>auth-contracts: 0.2.0</summary>

## [0.2.0](https://github.com/kubeet-labs/ambitwin-backend/compare/auth-contracts-v0.1.0...auth-contracts-v0.2.0) (2026-12-19)


### Features

* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
</details>

<details><summary>auth-middleware: 0.2.0</summary>

## [0.2.0](https://github.com/kubeet-labs/ambitwin-backend/compare/auth-middleware-v0.1.0...auth-middleware-v0.2.0) (2026-12-19)


### Features

* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* **deps:** update auth-middleware ([#499](https://github.com/kubeet-labs/ambitwin-backend/issues/499)) ([6bec1b2](https://github.com/kubeet-labs/ambitwin-backend/commit/6bec1b2dcf66015b581b253a810cfe7c7430b637))
* **deps:** update module github.com/micahparks/keyfunc/v3 to v3.8.2 ([#394](https://github.com/kubeet-labs/ambitwin-backend/issues/394)) ([44d65ca](https://github.com/kubeet-labs/ambitwin-backend/commit/44d65ca94c7c0a1829c4c0ed01199423079d6de2))
* **deps:** update module github.com/micahparks/keyfunc/v3 to v3.9.2 ([#524](https://github.com/kubeet-labs/ambitwin-backend/issues/524)) ([a65dc54](https://github.com/kubeet-labs/ambitwin-backend/commit/a65dc54d499edf3e9d8a8ad4c3b40b8d24b6f3f2))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
</details>

<details><summary>auth-policy: 0.2.0</summary>

## [0.2.0](https://github.com/kubeet-labs/ambitwin-backend/compare/auth-policy-v0.1.0...auth-policy-v0.2.0) (2026-12-19)


### Features

* **infra:** dev suite infrastructure improvement  ([#420](https://github.com/kubeet-labs/ambitwin-backend/issues/420)) ([428b0e0](https://github.com/kubeet-labs/ambitwin-backend/commit/428b0e0d3acc1d69f4df3c4a54b2221062756a90))
* remove building edit feature ([#384](https://github.com/kubeet-labs/ambitwin-backend/issues/384)) ([2433d71](https://github.com/kubeet-labs/ambitwin-backend/commit/2433d7114c9dee8c4b6a21d626bb6abbd729a926))
* wireless device counting ([#402](https://github.com/kubeet-labs/ambitwin-backend/issues/402)) ([235d836](https://github.com/kubeet-labs/ambitwin-backend/commit/235d83648419575129507fe13e4b2e61b76ff92b))


### Bug Fixes

* claims check ([#487](https://github.com/kubeet-labs/ambitwin-backend/issues/487)) ([cfde65d](https://github.com/kubeet-labs/ambitwin-backend/commit/cfde65dfbcdc2597544c1ba6be45c5491475c527))
* commons and project structure ([#383](https://github.com/kubeet-labs/ambitwin-backend/issues/383)) ([05b9fc1](https://github.com/kubeet-labs/ambitwin-backend/commit/05b9fc1ae0e51f0f05438aff17e73756a84ff7fb))
* harden internal auth in the shared libs ([#568](https://github.com/kubeet-labs/ambitwin-backend/issues/568)) ([d55850f](https://github.com/kubeet-labs/ambitwin-backend/commit/d55850fdb4ffed216fe65b06bb7df79874369f11))
* standardize schemas across the repo ([#408](https://github.com/kubeet-labs/ambitwin-backend/issues/408)) ([112a7cf](https://github.com/kubeet-labs/ambitwin-backend/commit/112a7cfbe7710fb300c01e3059ae4f81a5a8fd9f))
</details>

<details><summary>digital-twin: 0.5.0</summary>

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
</details>

<details><summary>dashboard: 0.2.0</summary>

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
</details>

---
This PR was generated with [Release Please](https://github.com/googleapis/release-please). See [documentation](https://github.com/googleapis/release-please#release-please).