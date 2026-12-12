# Changelog

## [0.2.16](https://github.com/Unsupervisedcom/panopticon-next/compare/v0.2.15...v0.2.16) (2026-12-12)


### Features

* default to Opus 5.5 and Astra 6.2 with safe runtime startup ([fe212e1](https://github.com/Unsupervisedcom/panopticon-next/commit/fe212e1f04f8e2c27877b52520b8babfd2bc2dcc))


### Bug Fixes

* **spawner:** resolve repository hooks from the configured directory ([#31](https://github.com/Unsupervisedcom/panopticon-next/issues/31)) ([1e205cd](https://github.com/Unsupervisedcom/panopticon-next/commit/1e205cd2bc43adc6af69c510e2a9b6a7f5134b8f))
* **workflows:** distinguish merge waits from repair recovery ([#30](https://github.com/Unsupervisedcom/panopticon-next/issues/30)) ([10619df](https://github.com/Unsupervisedcom/panopticon-next/commit/10619df853e75a505948a21b00ab2e0f532f341d))


### Documentation

* align runtime architecture and document 2119 workflows ([#32](https://github.com/Unsupervisedcom/panopticon-next/issues/32)) ([4f5b13d](https://github.com/Unsupervisedcom/panopticon-next/commit/4f5b13d34e03da76905b64bf4674b21a73e23c37))

## [0.2.15](https://github.com/Unsupervisedcom/panopticon-next/compare/v0.2.14...v0.2.15) (2026-09-16)


### Bug Fixes

* reject blank repository names and sources ([#23](https://github.com/Unsupervisedcom/panopticon-next/issues/23)) ([2ca298e](https://github.com/Unsupervisedcom/panopticon-next/commit/2ca298e636beef72c8cf58581a9c2fbd0311d0a7))

## [0.2.14](https://github.com/Unsupervisedcom/panopticon-next/compare/v0.2.13...v0.2.14) (2026-09-15)


### Bug Fixes

* preserve task work across clone and source recovery ([#21](https://github.com/Unsupervisedcom/panopticon-next/issues/21)) ([ad3f9a6](https://github.com/Unsupervisedcom/panopticon-next/commit/ad3f9a6b8454158411ffcc3a8b32df19e7d91b4e))

## [0.2.13](https://github.com/Unsupervisedcom/panopticon-next/compare/v0.2.12...v0.2.13) (2026-09-14)


### Bug Fixes

* **runtime:** recover cleanly from Linux task startup failures ([#19](https://github.com/Unsupervisedcom/panopticon-next/issues/19)) ([11320f4](https://github.com/Unsupervisedcom/panopticon-next/commit/11320f4fd8802f12afddeada7a61c5779a52cf8e))

## [0.2.12](https://github.com/Unsupervisedcom/panopticon-next/compare/v0.2.11...v0.2.12) (2026-09-14)


### Bug Fixes

* **install:** configure agents before launching repository tasks ([#17](https://github.com/Unsupervisedcom/panopticon-next/issues/17)) ([5941608](https://github.com/Unsupervisedcom/panopticon-next/commit/5941608cd2d2a43cb6c1fae4bb34d0d7e0e06808))

## [0.2.11](https://github.com/Unsupervisedcom/panopticon-next/compare/v0.2.10...v0.2.11) (2026-09-10)


### Features

* add temporary-home smoke launchers ([#14](https://github.com/Unsupervisedcom/panopticon-next/issues/14)) ([d2ab665](https://github.com/Unsupervisedcom/panopticon-next/commit/d2ab66548b9f323e0b341d2cb8f23478e0a0b7be))


### Bug Fixes

* persist setup-repo Codex credentials ([#13](https://github.com/Unsupervisedcom/panopticon-next/issues/13)) ([4458e27](https://github.com/Unsupervisedcom/panopticon-next/commit/4458e27bde0c14289c50d5729c258697402ccd12))

## [0.2.10](https://github.com/Unsupervisedcom/panopticon-next/compare/v0.2.9...v0.2.10) (2026-09-09)


### Bug Fixes

* group doctor harness checks ([#10](https://github.com/Unsupervisedcom/panopticon-next/issues/10)) ([5896b3b](https://github.com/Unsupervisedcom/panopticon-next/commit/5896b3b7e9ace468c903f0cd0813023c5d6e6a0f))

## [0.2.9](https://github.com/Unsupervisedcom/panopticon-next/compare/v0.2.8...v0.2.9) (2026-09-06)


### Bug Fixes

* automate reviewed Python and container releases ([#6](https://github.com/Unsupervisedcom/panopticon-next/issues/6)) ([e93341d](https://github.com/Unsupervisedcom/panopticon-next/commit/e93341ddd9dd69a3a006bc9f74b68a64c5841ccb))
* make release candidates pass CI ([#9](https://github.com/Unsupervisedcom/panopticon-next/issues/9)) ([b023489](https://github.com/Unsupervisedcom/panopticon-next/commit/b0234896372ea23a3c0a12bd6f83b0e78e5e658e))
