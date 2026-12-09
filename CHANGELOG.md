# Changelog

## [2.5.1](https://github.com/SirTerrific/frametv-art-gallery/compare/v2.5.0...v2.5.1) (2026-12-07)


### Bug Fixes

* apply the second audit round ([#45](https://github.com/SirTerrific/frametv-art-gallery/issues/45)) ([fba16a6](https://github.com/SirTerrific/frametv-art-gallery/commit/fba16a65d7d3983ecf517b120abce732aa95039b))
* keep TV records in sync for provider sends and crops ([#47](https://github.com/SirTerrific/frametv-art-gallery/issues/47)) ([adac527](https://github.com/SirTerrific/frametv-art-gallery/commit/adac5275f95fed4287f9e1a422411e0feb1661f3))

## [2.5.0](https://github.com/SirTerrific/frametv-art-gallery/compare/v2.4.0...v2.5.0) (2026-12-03)


### Features

* import a whole Reframed collection or artist page ([#44](https://github.com/SirTerrific/frametv-art-gallery/issues/44)) ([83aa1c1](https://github.com/SirTerrific/frametv-art-gallery/commit/83aa1c15f685ea76768b947bd7a82850d3ff5dda))


### Bug Fixes

* apply the audit findings (key exposure, CORS, provider reload, dead routes) ([#41](https://github.com/SirTerrific/frametv-art-gallery/issues/41)) ([d4726e4](https://github.com/SirTerrific/frametv-art-gallery/commit/d4726e48929f78e39cd5338ef2b6a01836d40c9e))

## [2.4.0](https://github.com/SirTerrific/frametv-art-gallery/compare/v2.3.2...v2.4.0) (2026-10-19)


### Features

* **ui:** TV status light, connection test, matte preview and clearer send errors ([f4d0df3](https://github.com/SirTerrific/frametv-art-gallery/commit/f4d0df314b125fb5cc72bd425b9b4885b01d87d2))


### Bug Fixes

* **ui:** restore the cropper stylesheet, and tidy navigation and overlays ([fbdcee8](https://github.com/SirTerrific/frametv-art-gallery/commit/fbdcee8dd338f36f895806adfe215b58c88516c7))

## [2.3.2](https://github.com/SirTerrific/frametv-art-gallery/compare/v2.3.1...v2.3.2) (2026-09-21)


### Bug Fixes

* stop a fresh database from silencing every log the app writes ([206991d](https://github.com/SirTerrific/frametv-art-gallery/commit/206991dba9c04e91affd491b2bf78ab92fed0af5))

## [2.3.1](https://github.com/SirTerrific/frametv-art-gallery/compare/v2.3.0...v2.3.1) (2026-09-21)


### Bug Fixes

* let an album be deleted when one of its images was sent to a TV ([5b6cb15](https://github.com/SirTerrific/frametv-art-gallery/commit/5b6cb153ed54c9fff47c4049a588d61456693ab2))
* read the traffic figure before closing the session that produced it ([0f7905f](https://github.com/SirTerrific/frametv-art-gallery/commit/0f7905f11ba54700ce3b2efea01b47d36687b209))
* stop /api/tv/send from fetching arbitrary URLs, and answer a bad MAC with 400 ([7ed5f40](https://github.com/SirTerrific/frametv-art-gallery/commit/7ed5f407c6a0ae3e06bdd4db5218ce2abb468557))

## [2.3.0](https://github.com/SirTerrific/frametv-art-gallery/compare/v2.2.0...v2.3.0) (2026-09-10)


### Features

* import an artwork from a Reframed gallery page ([97a5c86](https://github.com/SirTerrific/frametv-art-gallery/commit/97a5c8636d1d8f889a56f802bab714718bf01e5d))

## [2.2.0](https://github.com/SirTerrific/frametv-art-gallery/compare/v2.1.0...v2.2.0) (2026-09-01)


### Features

* ask the TV why, when its art channel says nothing ([c875fa5](https://github.com/SirTerrific/frametv-art-gallery/commit/c875fa5567bf9c39c732726d350ce0f20825040e))

## [2.1.0](https://github.com/SirTerrific/frametv-art-gallery/compare/v2.0.3...v2.1.0) (2026-09-01)


### Features

* say where a TV call gave up, and let the log be turned up ([b7782c9](https://github.com/SirTerrific/frametv-art-gallery/commit/b7782c9171f406285bd47bbd453a0110cad9ff44))

## [2.0.3](https://github.com/SirTerrific/frametv-art-gallery/compare/v2.0.2...v2.0.3) (2026-09-01)


### Bug Fixes

* ask the TV for its thumbnails a few at a time again ([eb091c0](https://github.com/SirTerrific/frametv-art-gallery/commit/eb091c0e2e84a30f35a8b3b580f8c1baf11831e1))
* stop claiming a date the TV never gave ([c01a248](https://github.com/SirTerrific/frametv-art-gallery/commit/c01a24803c074399b1d9fe5d45cd438f9a82ab84))

## [2.0.2](https://github.com/SirTerrific/frametv-art-gallery/compare/v2.0.1...v2.0.2) (2026-09-01)


### Bug Fixes

* bound the wait for a TV to accept the pairing prompt ([862c4f3](https://github.com/SirTerrific/frametv-art-gallery/commit/862c4f30bda9988175f97d6d692c2edc2a215209))

## [2.0.1](https://github.com/SirTerrific/frametv-art-gallery/compare/v2.0.0...v2.0.1) (2026-08-31)


### Bug Fixes

* point the fork at itself instead of at upstream ([ce865fa](https://github.com/SirTerrific/frametv-art-gallery/commit/ce865fae33a544468fd0064f7bfaa33a43b64f2e))

## [2.0.0](https://github.com/SirTerrific/frametv-art-gallery/compare/v2.0.0...v2.0.0) (2026-08-31)


### ⚠ BREAKING CHANGES

* Design UI refactor ([#98](https://github.com/SirTerrific/frametv-art-gallery/issues/98))

### Features

* add a light and dark mode toggle ([fccad0d](https://github.com/SirTerrific/frametv-art-gallery/commit/fccad0d9d216966ef5ef129ef7b488cf8c7c0d12))
* Add caching for TV images (speedup loading) ([22206e8](https://github.com/SirTerrific/frametv-art-gallery/commit/22206e80b40e564b2a23bdb866c70fe5b886a03e))
* Add Desktop Client 🥳 ([#105](https://github.com/SirTerrific/frametv-art-gallery/issues/105)) ([4638b21](https://github.com/SirTerrific/frametv-art-gallery/commit/4638b21be43ecd376dde343b197bfbdf7d8dc460))
* add one slot TV image mode ([#89](https://github.com/SirTerrific/frametv-art-gallery/issues/89)) ([301d5cc](https://github.com/SirTerrific/frametv-art-gallery/commit/301d5cce6b9b2d49ecdfc4a7d7e546ba92b2dc94))
* Add toast message to indicate upload status ([d18a8f0](https://github.com/SirTerrific/frametv-art-gallery/commit/d18a8f0e29cd74ce5317efb7eb6f653e19cba511))
* Add TV auto discovery ([#83](https://github.com/SirTerrific/frametv-art-gallery/issues/83)) ([36efdee](https://github.com/SirTerrific/frametv-art-gallery/commit/36efdee6a452dfad3a4928b74e06ffb3ce11ab15))
* Album selection, bulk actions ([#59](https://github.com/SirTerrific/frametv-art-gallery/issues/59)) and a dark mode ([#63](https://github.com/SirTerrific/frametv-art-gallery/issues/63)) ([e51dd36](https://github.com/SirTerrific/frametv-art-gallery/commit/e51dd36a2aa5a6e0441c43cdb5a4c6c9a89dca41))
* choose the matte style and color when sending art to a TV ([df31bc5](https://github.com/SirTerrific/frametv-art-gallery/commit/df31bc5c58ae7b14c9ab9e5c47dbb7eff3d3b850))
* Choose the matte style and color when sending art to a TV ([#87](https://github.com/SirTerrific/frametv-art-gallery/issues/87)) ([d7c03d3](https://github.com/SirTerrific/frametv-art-gallery/commit/d7c03d3fe1d0d6d13970f57c6e6abc79a9f79adb))
* delete selected images, and choose the album when dropping files ([ef5480c](https://github.com/SirTerrific/frametv-art-gallery/commit/ef5480c72388272d50d742a05600eb22cc7d3661))
* Delete several images from a TV at once ([#75](https://github.com/SirTerrific/frametv-art-gallery/issues/75)) ([110aed1](https://github.com/SirTerrific/frametv-art-gallery/commit/110aed13347856794eff6b082fcaba653df3ea67))
* Design refactoring/ rebranding ([2c5b778](https://github.com/SirTerrific/frametv-art-gallery/commit/2c5b778f94d608f5beaaef51024dc28f1b96a2fe))
* Design UI refactor ([#98](https://github.com/SirTerrific/frametv-art-gallery/issues/98)) ([ea96d37](https://github.com/SirTerrific/frametv-art-gallery/commit/ea96d373bdfd9a17330555f36e98ba558932d1bb))
* Download a backup of the gallery ([#81](https://github.com/SirTerrific/frametv-art-gallery/issues/81)) ([0adceaf](https://github.com/SirTerrific/frametv-art-gallery/commit/0adceaf5498bdb66fb6f86f46be8fdef1917d851))
* find TVs on the network instead of typing their address ([5ac71ef](https://github.com/SirTerrific/frametv-art-gallery/commit/5ac71efeadfdb7045e187a15cd2405683579843f))
* keep only the last image this app sent to a TV ([c058171](https://github.com/SirTerrific/frametv-art-gallery/commit/c058171ee366a459b28dc059eb6abee85ecb35ca))
* let PORT move the app when it runs on the host network ([0fd2fc7](https://github.com/SirTerrific/frametv-art-gallery/commit/0fd2fc7934c51ef47b3bf2dc0a3f38babc4913e0))
* Management of images on the TV ([def3e80](https://github.com/SirTerrific/frametv-art-gallery/commit/def3e80c612eee2f4270afadbc8fdcf56b88140d))
* offer the Frame TV panel size as a crop preset (4K) ([#82](https://github.com/SirTerrific/frametv-art-gallery/issues/82)) ([01017a4](https://github.com/SirTerrific/frametv-art-gallery/commit/01017a460e797b0a3ce779d5d2a4be6ee4d54df8))
* pick an album when uploading, and move images in bulk ([b3d4045](https://github.com/SirTerrific/frametv-art-gallery/commit/b3d4045c25c539c04e70de2c108c3bdb1ebcba5a))
* rotate through an album on a TV at a chosen interval ([#72](https://github.com/SirTerrific/frametv-art-gallery/issues/72)) ([7879b0d](https://github.com/SirTerrific/frametv-art-gallery/commit/7879b0dde168ea1c22660fded0d7dc1b04a20396))
* sample the TV content list, and offer a 4K crop preset ([4b89728](https://github.com/SirTerrific/frametv-art-gallery/commit/4b89728b68983872400c5fcd644e2b975d21ca4a))
* Search the gallery and choose its order ([#79](https://github.com/SirTerrific/frametv-art-gallery/issues/79)) ([d437fad](https://github.com/SirTerrific/frametv-art-gallery/commit/d437fad2db266f54ff4470c598d7985ec0bb0099))
* select several images on a TV and delete them in one go ([a18bf0d](https://github.com/SirTerrific/frametv-art-gallery/commit/a18bf0d41e47e553d313171b91053b4a4135c634))
* send a whole album to a TV ([e8e87cb](https://github.com/SirTerrific/frametv-art-gallery/commit/e8e87cb4d66587b0effce24d2313cb6fb635c10a))
* serve downscaled copies to the gallery grid ([#77](https://github.com/SirTerrific/frametv-art-gallery/issues/77)) ([f1f9aa6](https://github.com/SirTerrific/frametv-art-gallery/commit/f1f9aa602daec2d21c66c25858f65b695c2bcd1b))
* Tell the user when an artwork is already in the gallery and provide a „Check library“ functionality ([#80](https://github.com/SirTerrific/frametv-art-gallery/issues/80)) ([9d8ac64](https://github.com/SirTerrific/frametv-art-gallery/commit/9d8ac648971d6598ad2cffbf3731e433f1e8e9fe))
* thumbnails, wake-on-lan, slideshow, search, duplicates and backup ([f2f23dc](https://github.com/SirTerrific/frametv-art-gallery/commit/f2f23dca02218616de2261ce350f3bda1e1abd5f))
* wake a TV that is off, which upstream leaves unimplemented ([34431bf](https://github.com/SirTerrific/frametv-art-gallery/commit/34431bfdd441dc6297c9d23283d454e8c4fc6ec2))


### Bug Fixes

* adjust page headlines ([62e3b6d](https://github.com/SirTerrific/frametv-art-gallery/commit/62e3b6da8c8ce8697ddc3785f997e5eb7c871c1f))
* build an image that has a frontend in it, and that builds at all ([b312343](https://github.com/SirTerrific/frametv-art-gallery/commit/b31234377782837bfe748c5a1638210601ff30aa))
* build errors ([223a855](https://github.com/SirTerrific/frametv-art-gallery/commit/223a855a212db5d087c415a74090e660666a9964))
* clear a TV's abandoned connections before talking to it again ([e6c0151](https://github.com/SirTerrific/frametv-art-gallery/commit/e6c01512cc7b8e1d694d336a2cc6ba501d74142c))
* close a connection the TV left half-open, instead of leaking the art channel ([cef5653](https://github.com/SirTerrific/frametv-art-gallery/commit/cef5653b755422051740ff21f941bd8d20921dca))
* cut a call that never comes back, without waiting out the deadline ([0037ba9](https://github.com/SirTerrific/frametv-art-gallery/commit/0037ba934bdc31fc8b864bb1ab992d0946c75e3e))
* Cut a call that never comes back, without waiting out the deadline ([#92](https://github.com/SirTerrific/frametv-art-gallery/issues/92)) ([ed77fb9](https://github.com/SirTerrific/frametv-art-gallery/commit/ed77fb97dde497d4023f1b377315be224c995093))
* cut a silent TV loose on the clock, not only at the end of a batch ([6217087](https://github.com/SirTerrific/frametv-art-gallery/commit/62170877e65d11a707cce4dee851505e5dad00f6))
* declare the dependencies the Immich provider imports ([bb73d2e](https://github.com/SirTerrific/frametv-art-gallery/commit/bb73d2e5ac58907f37ef3078f8741d9b7d2b3596))
* delete the backup archive once it has been sent ([9a24c3c](https://github.com/SirTerrific/frametv-art-gallery/commit/9a24c3c0bb680fb0e4c9430f69e0deb0a1f40a04))
* Dependencies for immich ([fd3e63f](https://github.com/SirTerrific/frametv-art-gallery/commit/fd3e63f31917fcdae24f6344d209fe1e39c15f44))
* fetch TV images with one batch request from the TV ([2d1a59b](https://github.com/SirTerrific/frametv-art-gallery/commit/2d1a59bbf28c8532e4bfc58f1056fd099c885080))
* fetch TV thumbnails in batches so a gallery stops coming back blank ([b94b8c9](https://github.com/SirTerrific/frametv-art-gallery/commit/b94b8c9de1d221b085540f7863afeb28a70280bc))
* file a TV thumbnail under the content id the gallery looks up ([b94785a](https://github.com/SirTerrific/frametv-art-gallery/commit/b94785a855bcfe846f9445578782898f49034d5f))
* fix text templates ([fd4fe25](https://github.com/SirTerrific/frametv-art-gallery/commit/fd4fe256539538fabb401cd2dc4076c322823ee8))
* forget images the TV no longer holds ([f267b48](https://github.com/SirTerrific/frametv-art-gallery/commit/f267b48312caa1d8d81e8babe447df72375ed249))
* Improve tv gallery stability ([409eed1](https://github.com/SirTerrific/frametv-art-gallery/commit/409eed1b072195a858c53e967930b8a9022fb8c3))
* judge a stall by what the socket delivers, not by calls coming back ([95ae598](https://github.com/SirTerrific/frametv-art-gallery/commit/95ae598808df3df6e7644cb54c8f4016174271a2))
* Keep one unresponsive TV from freezing the app ([#62](https://github.com/SirTerrific/frametv-art-gallery/issues/62)) ([0bbc6f9](https://github.com/SirTerrific/frametv-art-gallery/commit/0bbc6f93c7e9a7fc08c7c9e84efd4da02242d148))
* keep the token a Frame TV hands back, so it stops asking to pair again ([#94](https://github.com/SirTerrific/frametv-art-gallery/issues/94)) ([7f2f88f](https://github.com/SirTerrific/frametv-art-gallery/commit/7f2f88fc6c12a75d1cc8b63984d72492ef583420))
* keep the token the TV hands back, so it stops asking to allow the app ([0579ed5](https://github.com/SirTerrific/frametv-art-gallery/commit/0579ed5075f32dbcec58926e71abd9ce7bbcee79))
* let a deliberate action wait its turn when the TV is busy ([17a51ec](https://github.com/SirTerrific/frametv-art-gallery/commit/17a51ec46dd439fbc57fd0938cb17d1429c58d72))
* Let a deliberate action wait its turn when the TV is busy ([#73](https://github.com/SirTerrific/frametv-art-gallery/issues/73)) ([21f8e75](https://github.com/SirTerrific/frametv-art-gallery/commit/21f8e7543a1e9795c8694056a620598b55e56745))
* let a page reload read the gallery without waiting on the TV ([c87bacc](https://github.com/SirTerrific/frametv-art-gallery/commit/c87bacce4b442d6d3c555a2e8eea0cc2c6fe5b90))
* let the image build run outside a release ([886d258](https://github.com/SirTerrific/frametv-art-gallery/commit/886d2581ebd27adf291b6066b981484e34b9f140))
* Let the user set the "PORT" env variable to adjust the port in the host mode (required for auto disovery in v1.4.0) ([3f57567](https://github.com/SirTerrific/frametv-art-gallery/commit/3f5756773b16be223dcf9b0399fd74914d499a95))
* Loading TV thumbnails ([#103](https://github.com/SirTerrific/frametv-art-gallery/issues/103)) ([512736e](https://github.com/SirTerrific/frametv-art-gallery/commit/512736ee14aa16eb720d9eefc4dd6371d3ea4a9a))
* make every label readable in dark mode ([c242c3f](https://github.com/SirTerrific/frametv-art-gallery/commit/c242c3f54c1ba93911f9fbe38b3e8621b9d65cb7))
* never let the slideshow pull a TV into art mode ([0f7600d](https://github.com/SirTerrific/frametv-art-gallery/commit/0f7600d5ac099e4d1d46395b6f8790cbfac40b72))
* only send a matte when one was actually chosen ([76a4db0](https://github.com/SirTerrific/frametv-art-gallery/commit/76a4db0a5f6d7f0a129be3889e0821308047036f))
* reach a connection that is still being established, so an abandoned call lets the TV go ([#91](https://github.com/SirTerrific/frametv-art-gallery/issues/91)) ([f1a753c](https://github.com/SirTerrific/frametv-art-gallery/commit/f1a753c1a43081c57c37641666b3b99cec2e9737))
* reduce backend requests ([5897fc7](https://github.com/SirTerrific/frametv-art-gallery/commit/5897fc7b34eed5a30185f173cdfba0d5bc3bfc67))
* release changelog formatting ([9270af5](https://github.com/SirTerrific/frametv-art-gallery/commit/9270af5086653430018278a148a9ffaa04fb4a5d))
* release changelog messages ([0fd6509](https://github.com/SirTerrific/frametv-art-gallery/commit/0fd6509fb95be5cf71fa49a6eed8773ce21a85d0))
* remove security header that caused problems (infinite loading) ([bcbd347](https://github.com/SirTerrific/frametv-art-gallery/commit/bcbd347ebc0be08b3a07202bbc5c36250cb3c5d9))
* retry a refused thumbnail batch one image at a time ([ae4a20d](https://github.com/SirTerrific/frametv-art-gallery/commit/ae4a20d41e11e686bb2411a2dad21c6d57dd56a3))
* say why the app will not start after going back to an older image ([78bfd3c](https://github.com/SirTerrific/frametv-art-gallery/commit/78bfd3ceffc5513b3fb9be48287339efa1aa70bc))
* show a thumbnail for the art the batch endpoint skips ([929bda6](https://github.com/SirTerrific/frametv-art-gallery/commit/929bda6113c53a61f8f514cce39772c105c065d4))
* show the real name and date of the images on a TV ([03f696c](https://github.com/SirTerrific/frametv-art-gallery/commit/03f696c102c86f81fbc216bd12b032c23efaa0b8))
* show the real name and date of the images on a TV ([#74](https://github.com/SirTerrific/frametv-art-gallery/issues/74)) ([3db6ce6](https://github.com/SirTerrific/frametv-art-gallery/commit/3db6ce6b5b90c346e4e17fd08e1667d3023dc01c))
* skip entries remembered as previewless, and tell a stall from a fast refusal ([d72095b](https://github.com/SirTerrific/frametv-art-gallery/commit/d72095b695c2665eab81b849e7663c0acd727139))
* stamp a newly created database so migrations do not replay over it ([7d4e952](https://github.com/SirTerrific/frametv-art-gallery/commit/7d4e952b42a806c9044f567b63ee8a9e16f52542))
* stamp a newly created database so migrations do not replay over it ([#64](https://github.com/SirTerrific/frametv-art-gallery/issues/64)) ([45c3545](https://github.com/SirTerrific/frametv-art-gallery/commit/45c3545ff63bf9be2253da35effa14bcace264e6))
* stop a silent TV from holding the gallery for two minutes ([e51c1ed](https://github.com/SirTerrific/frametv-art-gallery/commit/e51c1ed117b28f9a30de444cced1a26949369081))
* stop an unresponsive TV from taking the whole app down ([8bec083](https://github.com/SirTerrific/frametv-art-gallery/commit/8bec083f8d929ec8f8175b946ff22ff767fea690))
* stop asking a TV for a preview it has already said it does not have ([f793a67](https://github.com/SirTerrific/frametv-art-gallery/commit/f793a6772214d68ef31595f483cd85599a2c86a5))
* stop the circuit breaker from shouting, and from blocking deliberate actions ([76e9466](https://github.com/SirTerrific/frametv-art-gallery/commit/76e946641cd782babd46618000e9407519fc2ef6))
* talk to a TV one connection at a time ([4ba7e93](https://github.com/SirTerrific/frametv-art-gallery/commit/4ba7e9341073a5e656d42e1d3f3c5fae63de6dc9))
* walk a gallery of thumbnails in batches, and learn from one visit to the next ([#93](https://github.com/SirTerrific/frametv-art-gallery/issues/93)) ([217483e](https://github.com/SirTerrific/frametv-art-gallery/commit/217483e16d51ea50b298c972f7cacec6f8c0de83))
* write off an image the TV stalls on mid-transfer, instead of paying the stall again ([0e14bea](https://github.com/SirTerrific/frametv-art-gallery/commit/0e14bea95c1fe3fd403db0c120c782217c39d489))


### Continuous Integration

* keep release-please, and let it reach the image build again ([6684b13](https://github.com/SirTerrific/frametv-art-gallery/commit/6684b1310ab8e19cc446f35a6fff60eece3ffc88))

## [1.7.1](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.7.0...v1.7.1) (2026-08-24)


### Bug Fixes

* declare the dependencies the Immich provider imports ([bb73d2e](https://github.com/SirTerrific/frametv-art-gallery/commit/bb73d2e5ac58907f37ef3078f8741d9b7d2b3596))

## [1.7.0](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.6.12...v1.7.0) (2026-08-24)


### Features

* find TVs on the network instead of typing their address ([5ac71ef](https://github.com/SirTerrific/frametv-art-gallery/commit/5ac71efeadfdb7045e187a15cd2405683579843f))
* keep only the last image this app sent to a TV ([c058171](https://github.com/SirTerrific/frametv-art-gallery/commit/c058171ee366a459b28dc059eb6abee85ecb35ca))
* let PORT move the app when it runs on the host network ([0fd2fc7](https://github.com/SirTerrific/frametv-art-gallery/commit/0fd2fc7934c51ef47b3bf2dc0a3f38babc4913e0))

## [1.6.12](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.6.11...v1.6.12) (2026-08-23)


### Bug Fixes

* skip entries remembered as previewless, and tell a stall from a fast refusal ([d72095b](https://github.com/SirTerrific/frametv-art-gallery/commit/d72095b695c2665eab81b849e7663c0acd727139))

## [1.6.11](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.6.10...v1.6.11) (2026-08-23)


### Bug Fixes

* write off an image the TV stalls on mid-transfer, instead of paying the stall again ([0e14bea](https://github.com/SirTerrific/frametv-art-gallery/commit/0e14bea95c1fe3fd403db0c120c782217c39d489))

## [1.6.10](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.6.9...v1.6.10) (2026-08-23)


### Bug Fixes

* judge a stall by what the socket delivers, not by calls coming back ([95ae598](https://github.com/SirTerrific/frametv-art-gallery/commit/95ae598808df3df6e7644cb54c8f4016174271a2))

## [1.6.9](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.6.8...v1.6.9) (2026-08-22)


### Bug Fixes

* cut a call that never comes back, without waiting out the deadline ([0037ba9](https://github.com/SirTerrific/frametv-art-gallery/commit/0037ba934bdc31fc8b864bb1ab992d0946c75e3e))

## [1.6.8](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.6.7...v1.6.8) (2026-08-22)


### Bug Fixes

* clear a TV's abandoned connections before talking to it again ([e6c0151](https://github.com/SirTerrific/frametv-art-gallery/commit/e6c01512cc7b8e1d694d336a2cc6ba501d74142c))

## [1.6.7](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.6.6...v1.6.7) (2026-08-22)


### Bug Fixes

* close a connection the TV left half-open, instead of leaking the art channel ([cef5653](https://github.com/SirTerrific/frametv-art-gallery/commit/cef5653b755422051740ff21f941bd8d20921dca))

## [1.6.6](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.6.5...v1.6.6) (2026-08-22)


### Bug Fixes

* cut a silent TV loose on the clock, not only at the end of a batch ([6217087](https://github.com/SirTerrific/frametv-art-gallery/commit/62170877e65d11a707cce4dee851505e5dad00f6))

## [1.6.5](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.6.4...v1.6.5) (2026-08-22)


### Bug Fixes

* let a page reload read the gallery without waiting on the TV ([c87bacc](https://github.com/SirTerrific/frametv-art-gallery/commit/c87bacce4b442d6d3c555a2e8eea0cc2c6fe5b90))

## [1.6.4](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.6.3...v1.6.4) (2026-08-22)


### Bug Fixes

* stop a silent TV from holding the gallery for two minutes ([e51c1ed](https://github.com/SirTerrific/frametv-art-gallery/commit/e51c1ed117b28f9a30de444cced1a26949369081))

## [1.6.3](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.6.2...v1.6.3) (2026-08-22)


### Bug Fixes

* keep the token the TV hands back, so it stops asking to allow the app ([0579ed5](https://github.com/SirTerrific/frametv-art-gallery/commit/0579ed5075f32dbcec58926e71abd9ce7bbcee79))

## [1.6.2](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.6.1...v1.6.2) (2026-08-22)


### Bug Fixes

* say why the app will not start after going back to an older image ([78bfd3c](https://github.com/SirTerrific/frametv-art-gallery/commit/78bfd3ceffc5513b3fb9be48287339efa1aa70bc))

## [1.6.1](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.6.0...v1.6.1) (2026-08-22)


### Bug Fixes

* only send a matte when one was actually chosen ([76a4db0](https://github.com/SirTerrific/frametv-art-gallery/commit/76a4db0a5f6d7f0a129be3889e0821308047036f))

## [1.6.0](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.5.7...v1.6.0) (2026-08-22)


### Features

* choose the matte style and color when sending art to a TV ([df31bc5](https://github.com/SirTerrific/frametv-art-gallery/commit/df31bc5c58ae7b14c9ab9e5c47dbb7eff3d3b850))

## [1.5.7](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.5.6...v1.5.7) (2026-08-11)


### Bug Fixes

* retry a refused thumbnail batch one image at a time ([ae4a20d](https://github.com/SirTerrific/frametv-art-gallery/commit/ae4a20d41e11e686bb2411a2dad21c6d57dd56a3))

## [1.5.6](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.5.5...v1.5.6) (2026-08-11)


### Bug Fixes

* stop asking a TV for a preview it has already said it does not have ([f793a67](https://github.com/SirTerrific/frametv-art-gallery/commit/f793a6772214d68ef31595f483cd85599a2c86a5))

## [1.5.5](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.5.4...v1.5.5) (2026-08-11)


### Bug Fixes

* show a thumbnail for the art the batch endpoint skips ([929bda6](https://github.com/SirTerrific/frametv-art-gallery/commit/929bda6113c53a61f8f514cce39772c105c065d4))

## [1.5.4](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.5.3...v1.5.4) (2026-08-11)


### Bug Fixes

* file a TV thumbnail under the content id the gallery looks up ([b94785a](https://github.com/SirTerrific/frametv-art-gallery/commit/b94785a855bcfe846f9445578782898f49034d5f))

## [1.5.3](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.5.2...v1.5.3) (2026-08-11)


### Bug Fixes

* fetch TV thumbnails in batches so a gallery stops coming back blank ([b94b8c9](https://github.com/SirTerrific/frametv-art-gallery/commit/b94b8c9de1d221b085540f7863afeb28a70280bc))

## [1.5.2](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.5.1...v1.5.2) (2026-08-11)


### Bug Fixes

* let a deliberate action wait its turn when the TV is busy ([17a51ec](https://github.com/SirTerrific/frametv-art-gallery/commit/17a51ec46dd439fbc57fd0938cb17d1429c58d72))

Also picks up the upstream dependency updates merged from mrtncode/frametv-art-gallery.
The two fixes upstream squashed into its own history (#62, #64) already shipped here in
v1.5.0 and v1.5.1, so they are not repeated.

## [1.5.1](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.5.0...v1.5.1) (2026-08-11)


### Bug Fixes

* forget images the TV no longer holds ([f267b48](https://github.com/SirTerrific/frametv-art-gallery/commit/f267b48312caa1d8d81e8babe447df72375ed249))

## [1.5.0](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.4.0...v1.5.0) (2026-08-11)


### Features

* sample the TV content list, and offer a 4K crop preset ([4b89728](https://github.com/SirTerrific/frametv-art-gallery/commit/4b89728b68983872400c5fcd644e2b975d21ca4a))
* select several images on a TV and delete them in one go ([a18bf0d](https://github.com/SirTerrific/frametv-art-gallery/commit/a18bf0d41e47e553d313171b91053b4a4135c634))


### Bug Fixes

* never let the slideshow pull a TV into art mode ([0f7600d](https://github.com/SirTerrific/frametv-art-gallery/commit/0f7600d5ac099e4d1d46395b6f8790cbfac40b72))
* show the real name and date of the images on a TV ([03f696c](https://github.com/SirTerrific/frametv-art-gallery/commit/03f696c102c86f81fbc216bd12b032c23efaa0b8))

## [1.4.0](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.3.0...v1.4.0) (2026-08-10)


### Features

* thumbnails, wake-on-lan, slideshow, search, duplicates and backup ([f2f23dc](https://github.com/SirTerrific/frametv-art-gallery/commit/f2f23dca02218616de2261ce350f3bda1e1abd5f))


### Bug Fixes

* stamp a newly created database so migrations do not replay over it ([7d4e952](https://github.com/SirTerrific/frametv-art-gallery/commit/7d4e952b42a806c9044f567b63ee8a9e16f52542))

## [1.3.0](https://github.com/SirTerrific/frametv-art-gallery/compare/v1.2.0...v1.3.0) (2026-08-10)


### Features

* add a light and dark mode toggle ([fccad0d](https://github.com/SirTerrific/frametv-art-gallery/commit/fccad0d9d216966ef5ef129ef7b488cf8c7c0d12))
* Add caching for TV images (speedup loading) ([22206e8](https://github.com/SirTerrific/frametv-art-gallery/commit/22206e80b40e564b2a23bdb866c70fe5b886a03e))
* Add toast message to indicate upload status ([d18a8f0](https://github.com/SirTerrific/frametv-art-gallery/commit/d18a8f0e29cd74ce5317efb7eb6f653e19cba511))
* delete selected images, and choose the album when dropping files ([ef5480c](https://github.com/SirTerrific/frametv-art-gallery/commit/ef5480c72388272d50d742a05600eb22cc7d3661))
* Management of images on the TV ([def3e80](https://github.com/SirTerrific/frametv-art-gallery/commit/def3e80c612eee2f4270afadbc8fdcf56b88140d))
* pick an album when uploading, and move images in bulk ([b3d4045](https://github.com/SirTerrific/frametv-art-gallery/commit/b3d4045c25c539c04e70de2c108c3bdb1ebcba5a))
* send a whole album to a TV ([e8e87cb](https://github.com/SirTerrific/frametv-art-gallery/commit/e8e87cb4d66587b0effce24d2313cb6fb635c10a))


### Bug Fixes

* adjust page headlines ([62e3b6d](https://github.com/SirTerrific/frametv-art-gallery/commit/62e3b6da8c8ce8697ddc3785f997e5eb7c871c1f))
* build errors ([223a855](https://github.com/SirTerrific/frametv-art-gallery/commit/223a855a212db5d087c415a74090e660666a9964))
* fetch TV images with one batch request from the TV ([2d1a59b](https://github.com/SirTerrific/frametv-art-gallery/commit/2d1a59bbf28c8532e4bfc58f1056fd099c885080))
* fix text templates ([fd4fe25](https://github.com/SirTerrific/frametv-art-gallery/commit/fd4fe256539538fabb401cd2dc4076c322823ee8))
* make every label readable in dark mode ([c242c3f](https://github.com/SirTerrific/frametv-art-gallery/commit/c242c3f54c1ba93911f9fbe38b3e8621b9d65cb7))
* reduce backend requests ([5897fc7](https://github.com/SirTerrific/frametv-art-gallery/commit/5897fc7b34eed5a30185f173cdfba0d5bc3bfc67))
* remove security header that caused problems (infinite loading) ([bcbd347](https://github.com/SirTerrific/frametv-art-gallery/commit/bcbd347ebc0be08b3a07202bbc5c36250cb3c5d9))
* stop an unresponsive TV from taking the whole app down ([8bec083](https://github.com/SirTerrific/frametv-art-gallery/commit/8bec083f8d929ec8f8175b946ff22ff767fea690))
* stop the circuit breaker from shouting, and from blocking deliberate actions ([76e9466](https://github.com/SirTerrific/frametv-art-gallery/commit/76e946641cd782babd46618000e9407519fc2ef6))
* talk to a TV one connection at a time ([4ba7e93](https://github.com/SirTerrific/frametv-art-gallery/commit/4ba7e9341073a5e656d42e1d3f3c5fae63de6dc9))

## [1.2.0](https://github.com/mrtncode/frametv-art-gallery/compare/v1.1.5...v1.2.0) (2026-06-13)


### Features

* Add caching for TV images (speedup loading) ([22206e8](https://github.com/mrtncode/frametv-art-gallery/commit/22206e80b40e564b2a23bdb866c70fe5b886a03e))


### Bug Fixes

* fetch TV images with one batch request from the TV ([2d1a59b](https://github.com/mrtncode/frametv-art-gallery/commit/2d1a59bbf28c8532e4bfc58f1056fd099c885080))
* reduce backend requests ([5897fc7](https://github.com/mrtncode/frametv-art-gallery/commit/5897fc7b34eed5a30185f173cdfba0d5bc3bfc67))

## [1.1.5](https://github.com/mrtncode/frametv-art-gallery/compare/v1.1.4...v1.1.5) (2026-06-03)


### Bug Fixes

* build errors ([223a855](https://github.com/mrtncode/frametv-art-gallery/commit/223a855a212db5d087c415a74090e660666a9964))

## [1.1.4](https://github.com/mrtncode/frametv-art-gallery/compare/v1.1.3...v1.1.4) (2026-05-24)


### Bug Fixes

* adjust page headlines ([62e3b6d](https://github.com/mrtncode/frametv-art-gallery/commit/62e3b6da8c8ce8697ddc3785f997e5eb7c871c1f))
* fix text templates ([fd4fe25](https://github.com/mrtncode/frametv-art-gallery/commit/fd4fe256539538fabb401cd2dc4076c322823ee8))
